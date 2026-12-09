#!/usr/bin/env python3
"""Offline packaging checks; no dependencies, subprocesses, or network calls."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ROUTES = {
    "reality-first": (
        "PLAN.md", "VERIFY.md", "CHANGE.md", "CONFIDENTIALITY.md",
        "DATA.md", "OPERATE.md", "PRODUCT.md", "CONTINUITY.md",
    ),
    "secure-engineering": (
        "LIFECYCLE.md", "WEB-AND-CLIENT.md", "PLATFORM-AND-RELEASE.md",
        "DATA-MESSAGING-AND-RESILIENCE.md", "SPECIALIZED-RUNTIMES.md", "COVERAGE.md",
    ),
}


def check_markdown(path, root):
    """Check this repo's inline file links and fences (not a full Markdown parser)."""
    errors = []
    text = path.read_text(encoding="utf-8")
    fence = None
    prose = []
    for line in text.splitlines():
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
        if match:
            marker, tail = match.groups()
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not tail.strip():
                fence = None
        elif fence is None:
            prose.append(line)
    if fence:
        errors.append("unclosed fenced block")
    for target in re.findall(r"\]\(([^\s)]+)\)", "\n".join(prose)):
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue  # External URLs and fragment-only anchors are not checked.
        destination = (path.parent / unquote(parsed.path)).resolve()
        if not destination.is_relative_to(root.resolve()):
            errors.append(f"link escapes repository: {target}")
        elif not destination.exists():
            errors.append(f"missing local link: {target}")
    return errors


def validate(root):
    errors = []
    required = ["README.md", "AGENTS.md", "LICENSE", "NOTICE", "CONTRIBUTING.md",
                "SECURITY.md", "examples/AGENTS.md", "reality-first/LICENSE",
                "secure-engineering/LICENSE"]
    for name in required:
        if not (root / name).is_file():
            errors.append(f"missing required file: {name}")
    docs = list(root.glob("*.md"))
    for folder in (*ROUTES, "examples"):
        docs.extend((root / folder).rglob("*.md"))
    for path in sorted(docs):
        if path.is_symlink():
            errors.append(f"unexpected symlink: {path.relative_to(root)}")
            continue
        for message in check_markdown(path, root):
            errors.append(f"{path.relative_to(root)}: {message}")
    for name, routes in ROUTES.items():
        path = root / name / "SKILL.md"
        if not path.is_file():
            errors.append(f"missing skill: {name}")
            continue
        text = path.read_text(encoding="utf-8")
        metadata = re.match(r"\A---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n", text)
        if not metadata or metadata[1] != name or not metadata[2].strip():
            errors.append(f"invalid skill metadata: {name}")
        for route in routes:
            if not (path.parent / route).is_file() or f"]({route})" not in text:
                errors.append(f"missing guide or routing link: {name}/{route}")
    apache = root / "reality-first/LICENSE"
    if apache.exists() and (root / "LICENSE").exists():
        if apache.read_bytes() != (root / "LICENSE").read_bytes():
            errors.append("standalone reality-first license differs from root license")
    return errors, len(docs)


def main():
    errors, count = validate(ROOT)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"PASS: {count} Markdown files; metadata, routing, local links, fences, packaging.")
    print("External URLs, anchor fragments, semantic safety, and model behavior not checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
