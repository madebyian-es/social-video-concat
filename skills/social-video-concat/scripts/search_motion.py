"""Find a gesture in the separately installed Animacedario by Máximo Gavete."""
import argparse
from pathlib import Path
import re
import sys
import unicodedata

SITE = "https://animacedario.com/"
HEADER = "| Cómo lo dirías | Término | Qué observar |"


def normal(text):
    return " ".join(re.findall(r"[a-z0-9]+", unicodedata.normalize("NFKD", text.casefold())
                               .encode("ascii", "ignore").decode()))


def entries(root):
    for path in sorted((root / "references").glob("*.md")):
        if path.is_symlink() or not path.is_file():
            continue
        table = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|"):
                table = False
            elif line.strip() == HEADER:
                table = True
            elif table and " · " in line:
                cells = [s.strip() for s in line.strip().strip("|").split("|")]
                if len(cells) == 3 and " · " in cells[1]:
                    cues, title, note = cells
                    en, es = title.split(" · ", 1)
                    yield en, es, note, path.name, [s.strip() for s in cues.split(",")]


def rank(query, phrase):
    phrase = normal(phrase)
    if query == phrase:
        return 3, 0
    if " " + query + " " in " " + phrase + " ":
        return 2, -len(phrase)
    words = set(query.split())
    if len(words) >= 2 and words <= set(phrase.split()):
        return 1, -len(phrase)
    return 0, 0


def lookup(query, rows):
    hits = []
    for en, es, note, module, cues in rows:
        score, match = max((rank(query, s), s) for s in [en, es] + cues)
        if score[0]:
            slug = re.sub("[^a-z0-9]+", "-", en.lower()).strip("-")
            hits.append((score, en, es, note, module, match, slug))
    return sorted(hits, key=lambda hit: hit[0], reverse=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="+", help="Spanish phrase or technical term")
    parser.add_argument("--skill-dir", type=Path, help="Path to the animacedario skill")
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()
    query = normal(" ".join(args.query))
    if not query or args.limit < 1:
        parser.error("Use a nonempty phrase and a positive limit.")
    roots = [args.skill_dir.expanduser()] if args.skill_dir else [
        Path(__file__).resolve().parents[2] / "animacedario",
        Path.home() / ".agents/skills/animacedario",
        Path.home() / ".claude/skills/animacedario",
    ]
    print("Animacedario · Máximo Gavete · " + SITE)
    root = next((p for p in roots if (p / "SKILL.md").is_file()
                 and (p / "references").is_dir()), None)
    if not root:
        print("No local dictionary found. Use --skill-dir, the website or " + SITE + "skill/")
        return 2
    try:
        rows = list(entries(root))
    except (OSError, UnicodeError):
        print("Cannot read the local dictionary. Use the website.", file=sys.stderr)
        return 2
    if not rows:
        print("Unsupported dictionary format. Consult the official skill or website.")
        return 2
    hits = lookup(query, rows)
    if not hits:
        print("No match. Try a shorter phrase or the web dictionary.")
        return 1
    for _, en, es, note, module, match, slug in hits[:args.limit]:
        print(f"\n{en} · {es}  [{module}]\n«{match}»  {note}\n{SITE}#{slug}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
