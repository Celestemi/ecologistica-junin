"""Verifica destinos locales de README y entregables Markdown."""

from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r'!?\[[^\]\n]*\]\((<[^>]+>|[^)\n]+)\)')


def broken_links():
    broken = []
    for path in [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md"))]:
        for match in LINK.finditer(path.read_text(encoding="utf-8")):
            raw = match.group(1).strip().strip("<>")
            if raw.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = unquote(urlsplit(raw).path)
            if not target or not (path.parent / target).exists():
                broken.append((str(path.relative_to(ROOT)), raw))
    return broken


if __name__ == "__main__":
    failures = broken_links()
    for source, target in failures:
        print(f"{source}: {target}")
    print(f"{len(failures)} enlaces locales inexistentes.")
    raise SystemExit(bool(failures))
