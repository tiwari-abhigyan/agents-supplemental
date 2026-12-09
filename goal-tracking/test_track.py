"""Offline synthetic integration tests; no network or external commands."""
import contextlib
import io
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest

import track


class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.cwd = Path.cwd()
        self.original_home = track.HOME
        track.HOME = self.root
        os.chdir(self.root)
        self.call('init')

    def tearDown(self):
        os.chdir(self.cwd)
        track.HOME = self.original_home
        self.temp.cleanup()

    def call(self, *args):
        return track.run(track.parser().parse_args(args))

    def add(self, kind='goal', ident='g', parent=None):
        args = ['add', kind, "Outcome ' ; SELECT", '--id', ident, '--acceptance', 'Observed check', '--actor', 'test', '--note', 'Synthetic fixture']
        if parent:
            args += ['--parent', parent]
        return self.call(*args)

    def update(self, ident='g', rev=1, *args):
        return self.call('update', ident, '--rev', str(rev), '--actor', 'test', '--note', 'Synthetic change', *args)

    def test_discovery_nested_and_identity(self):
        original = self.call('where')
        nested = self.root / 'src/deep'; nested.mkdir(parents=True)
        os.chdir(nested)
        self.assertEqual(original, self.call('where'))
        pointer = self.root / 'tracker.json'
        cfg = json.loads(pointer.read_text()); cfg['id'] = 'wrong'
        pointer.write_text(json.dumps(cfg))
        with self.assertRaisesRegex(ValueError, 'identity'):
            self.call('where')
        self.assertEqual(original['id'], self.call('--db', original['db'], 'where')['id'])

    def test_missing_db_does_not_create(self):
        path = self.root / 'absent.sqlite3'
        with self.assertRaises(sqlite3.Error):
            self.call('--db', str(path), 'where')
        self.assertFalse(path.exists())

    def test_cwd_pointer_is_ignored_and_broken_local_pointer_fails(self):
        first = self.call('where')['id']
        nested = self.root / 'other'; nested.mkdir(); os.chdir(nested)
        (nested / 'tracker.json').write_text('{}')
        self.assertEqual(first, self.call('where')['id'])
        (self.root / 'tracker.json').write_text('{}')
        with self.assertRaisesRegex(ValueError, 'pointer'):
            self.call('where')

    def test_store_and_backup_cannot_escape_folder(self):
        for args in [('--db', '../outside.sqlite3', 'where'), ('backup', '../outside.sqlite3')]:
            with self.assertRaisesRegex(ValueError, 'inside'):
                self.call(*args)
        pointer = self.root / 'tracker.json'
        config = json.loads(pointer.read_text()); config['db'] = '../outside.sqlite3'
        pointer.write_text(json.dumps(config))
        with self.assertRaisesRegex(ValueError, 'inside'):
            self.call('where')
        (self.root / 'escape').symlink_to(self.root.parent, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'inside'):
            self.call('backup', 'escape/outside.sqlite3')

    def test_init_refuses_overwrite(self):
        self.add()
        with self.assertRaises(ValueError):
            self.call('init')
        self.assertEqual('g', self.call('show', 'g')['id'])

    def test_hierarchy_and_duplicates(self):
        self.add()
        with self.assertRaises(sqlite3.IntegrityError):
            self.add()
        with self.assertRaises(ValueError):
            self.add('task', 't', 'g')
        with self.assertRaises(ValueError):
            self.add('goal', 'bad', 'g')
        self.add('project', 'p', 'g'); self.add('task', 't', 'p'); self.add('unit', 'u', 't')
        self.assertEqual(4, len(self.call('list')))
        self.assertEqual(1, len(self.call('history', 'g')))

    def test_state_revision_evidence_and_history(self):
        self.add()
        with self.assertRaisesRegex(ValueError, 'blocker'):
            self.update('g', 1, '--status', 'blocked')
        with self.assertRaisesRegex(ValueError, 'evidence'):
            self.update('g', 1, '--status', 'done')
        self.update('g', 1, '--status', 'active')
        with self.assertRaisesRegex(ValueError, 'conflict'):
            self.update('g', 1, '--status', 'cancelled')
        done = self.update('g', 2, '--status', 'done', '--evidence', 'fixture: passed')
        self.assertTrue(done['completed_at'].endswith('Z'))
        self.assertTrue(done['started_at'])
        reopened = self.update('g', 3, '--status', 'todo')
        self.assertIsNone(reopened['completed_at']); self.assertEqual('', reopened['evidence'])
        events = self.call('history', 'g', '--limit', '2')
        self.assertEqual(2, len(events))
        self.assertEqual('fixture: passed', json.loads(events[1]['snapshot'])['evidence'])
        self.assertEqual(2, len(self.call('history', 'g', '--before', str(events[-1]['seq']))))

    def test_parent_closure_and_reopen(self):
        self.add(); self.add('project', 'p', 'g')
        with self.assertRaisesRegex(ValueError, 'children'):
            self.update('g', 1, '--status', 'done', '--evidence', 'fixture')
        self.update('p', 1, '--status', 'cancelled')
        self.update('g', 1, '--status', 'done', '--evidence', 'fixture')
        with self.assertRaisesRegex(ValueError, 'ancestors'):
            self.update('p', 2, '--status', 'active')
        with self.assertRaisesRegex(ValueError, 'ancestors'):
            self.add('project', 'p2', 'g')
        self.update('g', 2, '--status', 'active')
        self.update('p', 2, '--status', 'active')

    def test_dates_filters_and_input_limits(self):
        self.add()
        row = self.update('g', 1, '--due', '2026-06-01T12:00:00+02:00')
        self.assertEqual('2026-06-01T10:00:00.000000Z', row['due_at'])
        self.assertEqual(1, len(self.call('list', '--since', row['created_at'])))
        self.assertEqual([], self.call('list', '--until', row['created_at']))
        self.assertIsNone(self.update('g', 2, '--clear-due')['due_at'])
        self.assertEqual(1, len(self.call('list', '--query', "' ; SELECT")))
        for args in [('list', '--limit', '101'), ('list', '--since', '2026-01-01'), ('list', '--query', 'x'*2001)]:
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                self.call(*args)

    def test_brief_budget(self):
        for i in range(30):
            self.add(ident=str(i))
            self.update(str(i), 1, '--next-step', 'x'*2000)
        brief = self.call('brief')
        self.assertLessEqual(len(brief), 4000)
        self.assertIn('goal/todo=30', brief)
        self.assertIn('Bounded view', brief)

    def test_backup_and_append_only_events(self):
        self.add()
        path = Path(self.call('where')['db'])
        with contextlib.closing(sqlite3.connect(path)) as db, db:
            for sql in ('DELETE FROM events', "UPDATE events SET note='x'"):
                with self.assertRaises(sqlite3.IntegrityError):
                    db.execute(sql)
        target = self.root / 'backup.sqlite3'
        self.call('backup', str(target))
        self.assertEqual('g', self.call('--db', str(target), 'show', 'g')['id'])
        with contextlib.closing(sqlite3.connect(target)) as db, db:
            self.assertEqual('ok', db.execute('PRAGMA integrity_check').fetchone()[0])
        with self.assertRaises(FileExistsError):
            self.call('backup', str(target))

    def test_concurrent_revision_check(self):
        from concurrent.futures import ThreadPoolExecutor
        self.add()
        path = self.call('where')['db']

        def change():
            try:
                self.call('--db', path, 'update', 'g', '--rev', '1', '--status', 'active',
                          '--actor', 'worker', '--note', 'Concurrent fixture')
                return 'committed'
            except ValueError as exc:
                self.assertIn('conflict', str(exc))
                return 'conflict'

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda _: change(), range(2)))
        self.assertCountEqual(['committed', 'conflict'], results)
        self.assertEqual(2, len(self.call('history', 'g')))

    def test_wrong_schema_is_refused(self):
        path = self.root / 'foreign.sqlite3'
        with contextlib.closing(sqlite3.connect(path)) as db, db:
            db.execute('CREATE TABLE foreign_data(value TEXT)')
        with self.assertRaises(sqlite3.Error):
            self.call('--db', str(path), 'where')

    def test_event_failure_rolls_back_state(self):
        self.add()
        with contextlib.closing(sqlite3.connect(self.call('where')['db'])) as db, db:
            db.execute("CREATE TRIGGER fail_event BEFORE INSERT ON events BEGIN SELECT RAISE(ABORT,'fixture failure'); END")
        with self.assertRaises(sqlite3.IntegrityError):
            self.update('g', 1, '--status', 'active')
        self.assertEqual(1, self.call('show', 'g')['revision'])
        self.assertEqual('todo', self.call('show', 'g')['status'])


if __name__ == '__main__':
    unittest.main()
