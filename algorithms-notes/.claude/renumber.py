# Renumbers the book after a topic or a part was added, removed or moved, so the numbering is continuous
# again. Dry run by default; pass --apply to rename and rewrite the files.
# Usage: python3 -I .claude/renumber.py [--apply]
#
# Topics are folders "L - <name>" (L = a Hebrew letter, א ב ג...), parts are files "GG - <part name>.md",
# and G is the part's number in the whole book. To insert something, give it a number between its neighbours
# ("12.5 - <name>.md" between parts 12 and 13, or a folder "06.5 - <name>" between topics 6 (ו) and 7 (ז)) and
# run this script. It sorts topics and parts by their numbers (a letter counts as its place in the alphabet,
# א=1), numbers them 1, 2, 3... and then, all at once:
#   - renames the folders (a letter each) and the part files (two digits);
#   - rewrites "# חלק G: <name>" and the chapter headings "## G.1", "## G.2"... (the number after the last dot
#     stays, so a new part may number its chapters "## 12.5.1" or "## 1.1", anything ending in ".<chapter>");
#   - rewrites every link in the book: the path, the heading after "#", and the numbers in the text the reader
#     sees ("בפרק 12.3", "בחלק 12", "בנושא 4") for the part or topic the link goes to;
#   - rewrites plain-text chapter references ("ראו פרק 35.2"): chapter numbers are book-wide, so a number
#     tells which part it means. Other plain-text numbers it is not sure about are listed for a manual check.
#   - rewrites the number in each part's url property ("topological-sort/12-the-algorithm"): it is always the
#     part's number. This changes the address of a part that moved, so the script lists the parts that are
#     already published and got a new address (links to them from outside the book break).
import os
import re
import sys

BOOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPLY = "--apply" in sys.argv
NUM = r"\d+(?:\.\d+)?"
LETTERS = "אבגדהוזחטיכלמנסעפצקרשת"
TOPIC = rf"(?:{NUM}|[א-ת])"  # the prefix of a topic folder: a letter, or a number for a topic not yet lettered


def number(s):
    return float(s)


topics = []  # dicts: old folder, old number (str), name
for d in os.listdir(BOOK):
    m = re.match(rf"^({TOPIC}) - (.+)$", d)
    if m and os.path.isdir(os.path.join(BOOK, d)):
        old_n = str(LETTERS.index(m.group(1)) + 1) if m.group(1) in LETTERS else m.group(1)
        topics.append({"old_folder": d, "old_n": old_n, "name": m.group(2)})
topics.sort(key=lambda t: (number(t["old_n"]), t["name"]))

parts = {}  # (old folder, old stem) -> dict
by_old_prefix = {}  # old chapter prefix ("12") -> part, for plain-text references
g = 0
for i, t in enumerate(topics, 1):
    t["n"] = i
    if i > len(LETTERS):
        sys.exit(f"more than {len(LETTERS)} topics: there is no letter for topic {i}")
    t["new_folder"] = f"{LETTERS[i - 1]} - {t['name']}"
    files = []
    for f in os.listdir(os.path.join(BOOK, t["old_folder"])):
        m = re.match(rf"^({NUM}) - (.+)\.md$", f)
        if m:
            files.append((number(m.group(1)), m.group(2), f))
    files.sort()
    for _, pname, f in files:
        g += 1
        text = open(os.path.join(BOOK, t["old_folder"], f), encoding="utf-8").read()
        head = re.search(rf"^# חלק ({NUM}): ", text, re.M)
        p = {
            "topic": t, "g": g, "old_folder": t["old_folder"], "old_file": f, "old_stem": f[:-3],
            "new_stem": f"{g:02d} - {pname}", "old_prefix": head.group(1) if head else None, "text": text,
            "moved_urls": [],
        }
        parts[(t["old_folder"], f[:-3])] = p
        if p["old_prefix"]:
            by_old_prefix.setdefault(p["old_prefix"], []).append(p)

notes = []


def rewrite_alias(alias, target, where):
    old, new = target["old_prefix"], str(target["g"])
    if old is not None:
        alias = re.sub(rf"(?<![\d.]){re.escape(old)}\.(\d+)(?![\d])", lambda m: f"{new}.{m.group(1)}", alias)
        alias = re.sub(rf"(חלק ){re.escape(old)}(?![\d.])", lambda m: m.group(1) + new, alias)
    # "בנושא 4" in the text of a link into topic 4 (a newly inserted "06.5" topic has no links to it yet)
    t = target["topic"]
    if number(t["old_n"]).is_integer():
        shown = str(int(number(t["old_n"])))
        alias = re.sub(rf"(נושא ){shown}(?![\d.])", lambda m: f"{m.group(1)}{t['n']}", alias)
    return alias


def rewrite_anchor(anchor, target):
    old, new = target["old_prefix"], str(target["g"])
    if anchor.startswith("^") or old is None:
        return anchor
    anchor = re.sub(rf"^{re.escape(old)}\.(\d+) ", lambda m: f"{new}.{m.group(1)} ", anchor)
    return re.sub(rf"^חלק {re.escape(old)} ", f"חלק {new} ", anchor)


def rewrite_link(inner, current, where):
    alias = sep = None
    if "|" in inner:
        head, alias = inner.split("|", 1)
        sep = "|"
        if head.endswith("\\"):
            head, sep = head[:-1], "\\|"
    else:
        head = inner
    path, _, anchor = head.partition("#")
    if path:
        folder, _, stem = path.partition("/")
        target = parts.get((folder.strip(), stem.strip()))
        if not target:
            notes.append(f"{where}: link to something that is not a part, left as is: [[{inner}]]")
            return None
        out = f"{target['topic']['new_folder']}/{target['new_stem']}"
    else:
        target, out = current, ""
    if anchor:
        out += "#" + rewrite_anchor(anchor, target)
    if alias is not None:
        out += sep + rewrite_alias(alias, target, where)
    return out


def plain(segment, where):
    # "פרק 35.2", "פרקים 35.2", "בפרק 35.2": chapter numbers are book-wide
    def chapter(m):
        targets = by_old_prefix.get(m.group(2), [])
        if len(targets) != 1:
            notes.append(f"{where}: plain-text chapter {m.group(2)}.{m.group(3)} matches {len(targets)} parts, left as is")
            return m.group(0)
        return f"{m.group(1)}{targets[0]['g']}.{m.group(3)}"

    segment = re.sub(r"(פרק(?:ים)? )(\d+)\.(\d+)(?![\d])", chapter, segment)
    for m in re.finditer(r"חלק (\d+)(?![\d.])", segment):
        targets = by_old_prefix.get(m.group(1), [])
        if targets and targets[0]["g"] != int(m.group(1)):
            notes.append(f"{where}: plain-text '{m.group(0)}' (a part of the book, or something else?) check by hand")
    return segment


def transform(p):
    lines = p["text"].split("\n")
    where0 = f"{p['old_folder']}/{p['old_file']}"
    g = p["g"]
    fence = False
    in_props = lines[0] == "---"
    for i, line in enumerate(lines):
        if in_props:
            if i > 0 and line == "---":
                in_props = False
            m = re.match(r"^url: ([^/\s]+)/(?:\d+-)?(\S+)$", line)
            if m:
                lines[i] = f"url: {m.group(1)}/{g:02d}-{m.group(2)}"
                if lines[i] != line and "publish: true" in lines[:i + 2] + lines[i:i + 3]:
                    p["moved_urls"].append(f"{line[5:]}  ->  {lines[i][5:]}")
            continue
        s = re.sub(r"^(>\s?)+", "", line).strip()
        if s.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        m = re.match(rf"^# חלק {NUM}: (.+)$", line)
        if m:
            lines[i] = f"# חלק {g}: {m.group(1)}"
            continue
        m = re.match(r"^## (?:\d+\.)+(\d+) (.*)$", line)
        if m:
            lines[i] = f"## {g}.{m.group(1)} {m.group(2)}"
            continue
        where = f"{where0}:{i + 1}"
        pieces = re.split(r"(!?\[\[[^\]]+\]\])", line)
        for j, piece in enumerate(pieces):
            if j % 2 == 0:
                pieces[j] = plain(piece, where)
            elif not piece.startswith("!"):
                new = rewrite_link(piece[2:-2], p, where)
                if new is not None:
                    pieces[j] = f"[[{new}]]"
        lines[i] = "".join(pieces)
    return "\n".join(lines)


results = {key: transform(p) for key, p in parts.items()}
changes = []
for t in topics:
    if t["new_folder"] != t["old_folder"]:
        changes.append(f"folder: {t['old_folder']}  ->  {t['new_folder']}")
for key, p in parts.items():
    if p["new_stem"] != p["old_stem"]:
        changes.append(f"part:   {p['old_folder']}/{p['old_stem']}  ->  {p['new_stem']}")
edited = [key for key, p in parts.items() if results[key] != p["text"]]
print("\n".join(changes) if changes else "folders and part files are already numbered in order")
print(f"{len(edited)} part files with text changes (headings, links, references)")
moved = [u for p in parts.values() for u in p["moved_urls"]]
if moved:
    print(f"\n{len(moved)} published parts get a new address on the site (links from outside the book break):")
    print("\n".join(moved))
if notes:
    print(f"\n{len(notes)} things to check by hand:")
    print("\n".join(notes))

if APPLY and (changes or edited):
    # Write the new text under the old names first, then rename through temporary names, so that
    # "13 - x" becoming "14 - x" never overwrites a file that is still waiting to be renamed.
    for key, p in parts.items():
        if results[key] != p["text"]:
            with open(os.path.join(BOOK, p["old_folder"], p["old_file"]), "w", encoding="utf-8") as fh:
                fh.write(results[key])
    for key, p in parts.items():
        os.rename(os.path.join(BOOK, p["old_folder"], p["old_file"]),
                  os.path.join(BOOK, p["old_folder"], f".renumber-{p['g']}.md"))
    for t in topics:
        os.rename(os.path.join(BOOK, t["old_folder"]), os.path.join(BOOK, f".renumber-topic-{t['n']}"))
    for t in topics:
        os.rename(os.path.join(BOOK, f".renumber-topic-{t['n']}"), os.path.join(BOOK, t["new_folder"]))
    for key, p in parts.items():
        folder = os.path.join(BOOK, p["topic"]["new_folder"])
        os.rename(os.path.join(folder, f".renumber-{p['g']}.md"), os.path.join(folder, p["new_stem"] + ".md"))
    print("\napplied: now run python3 -I .claude/check_book.py")
