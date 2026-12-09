#!/usr/bin/env python3
"""Local SQLite progress ledger. Python 3.9+, standard library only."""
import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sqlite3
import sys
import uuid

HOME = Path(__file__).resolve().parent
KINDS = ('goal', 'project', 'task', 'unit')
STATES = ('todo', 'active', 'blocked', 'done', 'cancelled')
SCHEMA = """
CREATE TABLE meta (id TEXT NOT NULL, version INTEGER NOT NULL CHECK(version=1));
CREATE TABLE items (
 id TEXT PRIMARY KEY, kind TEXT NOT NULL CHECK(kind IN ('goal','project','task','unit')),
 parent TEXT REFERENCES items(id), title TEXT NOT NULL, acceptance TEXT NOT NULL,
 status TEXT NOT NULL CHECK(status IN ('todo','active','blocked','done','cancelled')),
 next_step TEXT NOT NULL DEFAULT '', blocker TEXT NOT NULL DEFAULT '',
 evidence TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
 due_at TEXT, started_at TEXT, completed_at TEXT, revision INTEGER NOT NULL DEFAULT 1
);
CREATE INDEX items_parent ON items(parent);
CREATE INDEX items_updated ON items(updated_at);
CREATE TABLE events (
 seq INTEGER PRIMARY KEY, item TEXT NOT NULL REFERENCES items(id), at TEXT NOT NULL,
 actor TEXT NOT NULL, note TEXT NOT NULL, snapshot TEXT NOT NULL
);
CREATE INDEX events_item ON events(item,seq);
CREATE TRIGGER events_no_update BEFORE UPDATE ON events BEGIN
 SELECT RAISE(ABORT,'events are append-only'); END;
CREATE TRIGGER events_no_delete BEFORE DELETE ON events BEGIN
 SELECT RAISE(ABORT,'events are append-only'); END;
"""


def now():
    return datetime.now(timezone.utc).isoformat(timespec='microseconds').replace('+00:00', 'Z')


def date(value):
    try:
        d = datetime.fromisoformat(value.replace('Z', '+00:00'))
        if d.tzinfo is None:
            raise ValueError()
        return d.astimezone(timezone.utc).isoformat(timespec='microseconds').replace('+00:00', 'Z')
    except ValueError:
        raise argparse.ArgumentTypeError('use an ISO-8601 datetime with timezone')


def text(value):
    if not value.strip() or len(value) > 2000 or any(ord(c) < 32 for c in value):
        raise argparse.ArgumentTypeError('use 1–2000 characters without control characters')
    return value


def limit(value):
    n = int(value)
    if not 1 <= n <= 100:
        raise argparse.ArgumentTypeError('limit must be 1–100')
    return n


def local_path(value):
    path = (HOME / Path(value).expanduser()).resolve()
    if not path.is_relative_to(HOME.resolve()):
        raise ValueError('paths must stay inside the goal-tracking folder')
    return path


def locate(explicit=None):
    if explicit:
        return local_path(explicit), None, '--db'
    pointer = local_path('tracker.json')
    if not pointer.exists():
        raise ValueError('no tracker.json beside track.py; run init or pass --db')
    config = json.loads(pointer.read_text())
    if (not isinstance(config, dict) or config.get('version') != 1
            or not isinstance(config.get('id'), str) or not config['id']
            or not isinstance(config.get('db'), str) or not config['db']):
        raise ValueError('invalid tracker pointer; refusing fallback')
    return local_path(config['db']), config['id'], str(pointer)


def connect(path, expected=None):
    db = sqlite3.connect(path.as_uri() + '?mode=rw', uri=True, timeout=5)
    try:
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        meta = db.execute('SELECT * FROM meta').fetchall()
        if len(meta) != 1 or meta[0]['version'] != 1 or (expected and meta[0]['id'] != expected):
            raise ValueError('database identity/schema mismatch')
        return db
    except Exception:
        db.close()
        raise


def get(db, ident):
    row = db.execute('SELECT * FROM items WHERE id=?', (ident,)).fetchone()
    if not row:
        raise ValueError('unknown item ID')
    return dict(row)


def event(db, row, actor, note):
    db.execute('INSERT INTO events(item,at,actor,note,snapshot) VALUES(?,?,?,?,?)',
               (row['id'], row['updated_at'], actor, note, json.dumps(row)))


def open_ancestors(db, parent):
    while parent:
        row = get(db, parent)
        if row['status'] in ('done', 'cancelled'):
            raise ValueError('reopen terminal ancestors first')
        parent = row['parent']


def mutate(db, a):
    # Lock before reading/checking, so hierarchy and revision checks are atomic.
    db.execute('BEGIN IMMEDIATE')
    if a.command == 'add':
        if a.kind == 'goal':
            if a.parent:
                raise ValueError('goal must not have a parent')
        elif not a.parent or get(db, a.parent)['kind'] != KINDS[KINDS.index(a.kind)-1]:
            raise ValueError('required hierarchy: goal > project > task > unit')
        open_ancestors(db, a.parent)
        stamp = now()
        ident = a.id or str(uuid.uuid4())
        db.execute('''INSERT INTO items(id,kind,parent,title,acceptance,status,next_step,
                      created_at,updated_at,due_at) VALUES(?,?,?,?,?,'todo',?,?,?,?)''',
                   (ident, a.kind, a.parent, a.title, a.acceptance, a.next_step or '', stamp, stamp, a.due))
        row = get(db, ident)
    else:
        row = get(db, a.id)
        if row['revision'] != a.rev:
            raise ValueError('revision conflict; show item and reconcile before retry')
        old_status = row['status']
        for field in ('status', 'next_step', 'blocker', 'evidence', 'acceptance', 'title'):
            value = getattr(a, field, None)
            if value is not None:
                row[field] = value
        if a.due is not None:
            row['due_at'] = a.due
        if a.clear_due:
            row['due_at'] = None
        if row['status'] not in ('done', 'cancelled'):
            open_ancestors(db, row['parent'])
        if row['status'] == 'blocked' and not row['blocker']:
            raise ValueError('blocked requires --blocker')
        if row['status'] == 'done' and (old_status != 'done' or a.acceptance is not None):
            if not a.evidence:
                raise ValueError('done requires fresh --evidence reference and result')
        if row['status'] in ('done', 'cancelled'):
            pending = db.execute("SELECT 1 FROM items WHERE parent=? AND status NOT IN ('done','cancelled') LIMIT 1", (a.id,)).fetchone()
            if pending:
                raise ValueError('close or cancel children first; no implicit cascade')
        if row['status'] != 'blocked':
            row['blocker'] = ''
        row['updated_at'] = now()
        if row['status'] == 'active' and not row['started_at']:
            row['started_at'] = row['updated_at']
        if row['status'] != old_status:
            row['completed_at'] = row['updated_at'] if row['status'] == 'done' else None
            if row['status'] != 'done':
                row['evidence'] = ''  # old evidence stays in history, not current completion
        row['revision'] += 1
        fields = [k for k in row if k != 'id']
        db.execute('UPDATE items SET ' + ','.join(k+'=?' for k in fields) + ' WHERE id=?',
                   [row[k] for k in fields] + [a.id])
    event(db, row, a.actor, a.note)
    db.commit()
    return row


def init(a):
    folder = HOME
    pointer = local_path('tracker.json')
    path = local_path(a.db or 'progress.sqlite3')
    if pointer.exists() or path.exists():
        raise ValueError('init refuses existing pointer/database; use where or --db')
    ident = str(uuid.uuid4())
    # Exclusive creation: never overwrite an existing store.
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    with closing(sqlite3.connect(path)) as db, db:
        db.executescript(SCHEMA)
        db.execute('INSERT INTO meta VALUES(?,1)', (ident,))
    with pointer.open('x') as out:
        json.dump({'version': 1, 'db': os.path.relpath(path, folder), 'id': ident}, out)
        out.write('\n')
    return {'db': str(path), 'id': ident, 'pointer': str(pointer)}


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--db', help='SQLite file inside goal-tracking; overrides tracker.json')
    s = p.add_subparsers(dest='command', required=True)
    s.add_parser('init')
    s.add_parser('where')
    q = s.add_parser('add')
    q.add_argument('kind', choices=KINDS); q.add_argument('title', type=text)
    q.add_argument('--id', type=text, help='optional stable ID; duplicates fail safely')
    q.add_argument('--parent'); q.add_argument('--acceptance', required=True, type=text)
    q.add_argument('--next-step', type=text); q.add_argument('--due', type=date)
    q = s.add_parser('update')
    q.add_argument('id'); q.add_argument('--rev', required=True, type=int)
    q.add_argument('--status', choices=STATES)
    for key in ('title', 'acceptance', 'next-step', 'blocker', 'evidence'):
        q.add_argument('--'+key, type=text)
    g = q.add_mutually_exclusive_group(); g.add_argument('--due', type=date); g.add_argument('--clear-due', action='store_true')
    for name in ('add', 'update'):
        q = s.choices[name]
        q.add_argument('--actor', required=True, type=text)
        q.add_argument('--note', required=True, type=text)
    for name in ('show', 'history'):
        q = s.add_parser(name); q.add_argument('id')
        if name == 'history':
            q.add_argument('--before', type=int, help='event sequence cursor'); q.add_argument('--limit', type=limit, default=10)
    q = s.add_parser('list')
    q.add_argument('--kind', choices=KINDS); q.add_argument('--status', choices=STATES)
    q.add_argument('--parent'); q.add_argument('--since', type=date, help='updated at or after')
    q.add_argument('--until', type=date, help='updated before')
    q.add_argument('--query', type=text); q.add_argument('--limit', type=limit, default=20)
    q.add_argument('--offset', type=int, default=0)
    s.add_parser('brief')
    q = s.add_parser('backup'); q.add_argument('destination')
    return p


def run(a):
    if a.command == 'init':
        return init(a)
    path, expected, source = locate(a.db)
    db = connect(path, expected)
    try:
        identity = {'db': str(path), 'id': db.execute('SELECT id FROM meta').fetchone()[0], 'source': source}
        if a.command == 'where':
            return identity
        if a.command in ('add', 'update'):
            return mutate(db, a)
        if a.command == 'show':
            return get(db, a.id)
        if a.command == 'history':
            get(db, a.id)
            return [dict(r) for r in db.execute('SELECT * FROM events WHERE item=? AND seq<? ORDER BY seq DESC LIMIT ?',
                    (a.id, a.before if a.before is not None else 9223372036854775807, a.limit))]
        if a.command == 'list':
            if a.offset < 0:
                raise ValueError('offset must be nonnegative')
            where, params = [], []
            for field in ('kind', 'status', 'parent'):
                if getattr(a, field) is not None:
                    where.append(field+'=?'); params.append(getattr(a, field))
            for value, condition in ((a.since, 'updated_at>=?'), (a.until, 'updated_at<?'), (a.query, 'instr(lower(title),lower(?))>0')):
                if value is not None:
                    where.append(condition); params.append(value)
            sql = 'SELECT * FROM items' + (' WHERE '+' AND '.join(where) if where else '')
            return [dict(r) for r in db.execute(sql+' ORDER BY updated_at DESC,id LIMIT ? OFFSET ?', params+[a.limit,a.offset])]
        if a.command == 'brief':
            lines = [json.dumps(identity), 'Current work (not proof; use show/history for evidence):']
            counts = db.execute('SELECT kind,status,count(*) AS n FROM items GROUP BY kind,status').fetchall()
            lines.append('Counts: '+', '.join(f"{r['kind']}/{r['status']}={r['n']}" for r in counts))
            rows = db.execute("SELECT * FROM items WHERE status NOT IN ('done','cancelled') ORDER BY CASE status WHEN 'blocked' THEN 0 WHEN 'active' THEN 1 ELSE 2 END, due_at IS NULL,due_at,updated_at DESC LIMIT 20")
            for r in rows:
                line = f"{r['id']} r{r['revision']} {r['kind']}/{r['status']} {r['title'][:120]} | due={r['due_at']} | next={r['next_step'][:160]} | blocker={r['blocker'][:160]}"
                if sum(len(x)+1 for x in lines)+len(line) > 3700:
                    break
                lines.append(line)
            lines.append('Bounded view; use list --parent ID, show ID, or history ID for details.')
            return '\n'.join(lines)[:4000]
        if a.command == 'backup':
            target = local_path(a.destination)
            fd = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            os.close(fd)
            with closing(sqlite3.connect(target)) as dest:
                db.backup(dest)
            return {'backup': str(target)}
    finally:
        db.close()  # rolls back failed mutations


def main():
    os.umask(0o077)
    try:
        result = run(parser().parse_args())
        print(result if isinstance(result, str) else json.dumps(result, ensure_ascii=True))
        return 0
    except (ValueError, OSError, sqlite3.Error, KeyError, TypeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
