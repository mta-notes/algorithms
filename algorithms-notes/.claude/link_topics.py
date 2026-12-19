# Converts textual references to other topics ("בנושא 4", "מנושא 9, בפרק 2.2", "בנושא 1, בחלק 2")
# into Obsidian links. A reference to a whole topic keeps its text ("בנושא 4"); one to a chapter or a part
# keeps only the number, because those are unique in the book: "מנושא 9, בפרק 2.2" becomes [[...|מפרק 2.2]]. Dry run by default; pass --apply to rewrite the part files.
# Every topic is a folder "L - <name>" (L = a Hebrew letter, א=topic 1) and every part is a file "GG - <part name>.md" in it (GG = the part's
# number in the whole book), so a link is [[<topic folder>/<part file>#<heading>|text]]; a reference to a
# whole topic links to its first part. Chapter and part numbers are book-wide, so "בנושא 4, בפרק 12.2"
# finds chapter 12.2 in topic 4.
# References to topics that do not exist yet are left as plain text and listed under MISSING NOTES.
# Usage: python3 -I .claude/link_topics.py [--apply]
import re, glob, sys, os

apply = "--apply" in sys.argv
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

def part_files(folder):
    files = [f for f in glob.glob(os.path.join(folder, "*.md")) if re.match(r"^\d+ - ", os.path.basename(f))]
    return sorted(files, key=lambda f: int(os.path.basename(f).split(" ")[0]))

LETTERS = "אבגדהוזחטיכלמנסעפצקרשת"
notes = {}  # topic number ("4": the letter's place in the alphabet) -> topic folder ("ד - מיון טופולוגי")
for d in glob.glob("*"):
    m = re.match(r"^(\d+|[א-ת]) - ", d)
    if m and os.path.isdir(d):
        notes[str(int(m.group(1)) if m.group(1).isdigit() else LETTERS.index(m.group(1)) + 1)] = d

def norm(t):
    return re.sub(r"\s+", " ", t.replace(":", ""))

def headings_of(folder):
    # chapter number -> (part file, heading), part number -> (part file, heading), first part file
    chapters, parts = {}, {}
    files = part_files(folder)
    for f in files:
        rel = folder + "/" + os.path.basename(f)[:-3]
        fence = False
        for line in open(f, encoding="utf-8"):
            s = re.sub(r"^(>\s?)+", "", line).strip()
            if s.startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            m = re.match(r"^## (\d+\.\d+) (.*)$", line.rstrip("\n"))
            if m:
                chapters[m.group(1)] = (rel, norm(m.group(1) + " " + m.group(2).strip()))
            m = re.match(r"^# חלק (\d+): (.*)$", line.rstrip("\n"))
            if m:
                parts[m.group(1)] = (rel, norm("חלק " + m.group(1) + ": " + m.group(2).strip()))
    first = folder + "/" + os.path.basename(files[0])[:-3] if files else None
    return chapters, parts, first

H = {n: headings_of(f) for n, f in notes.items()}

REF = re.compile(
    r"(?P<pre>[במל]?)נושא (?P<n>\d+[אב]?)(?!\d)"
    r"(?P<tail>, (?:(?P<cp>[במל]?)פרק(?:ים)? (?P<c1>\d+\.\d+)(?: ו־(?P<c2>\d+\.\d+))?"
    r"|(?P<pp>[במל]?)חלק (?P<p>\d+)))?"
)

problems, missing = [], {}
total = 0

def link(path, heading, text):
    return f"[[{path}#{heading}|{text}]]" if heading else f"[[{path}|{text}]]"

def convert(line, cur, where):
    global total
    if line.lstrip().startswith("<") or line.startswith("#"):
        return line
    def sub(m):
        global total
        n = m.group("n")
        if n not in notes:
            missing.setdefault(n, []).append((where, m.group(0)))
            return m.group(0)
        if n == cur:
            problems.append(f"{where} self reference {m.group(0)}")
            return m.group(0)
        chapters, parts, first = H[n]
        total += 1
        if m.group("tail") is None:
            return link(first, None, m.group(0))
        if m.group("c1"):
            c1, c2 = m.group("c1"), m.group("c2")
            if c1 not in chapters or (c2 and c2 not in chapters):
                problems.append(f"{where} chapter not found {m.group(0)}")
                return m.group(0)
            head = ("מ" if m.group("pre") == "מ" else m.group("cp")) + ("פרקים " if c2 else "פרק ") + c1
            out = link(*chapters[c1], head)
            if c2:
                out += " ו־" + link(*chapters[c2], c2)
            return out
        p = m.group("p")
        if p not in parts:
            problems.append(f"{where} part not found {m.group(0)}")
            return m.group(0)
        return link(*parts[p], ("מ" if m.group("pre") == "מ" else m.group("pp")) + "חלק " + p)
    # only touch text outside existing [[...]] links, so the script is safe to run again
    pieces = re.split(r"(\[\[[^\]]*\]\])", line)
    new = "".join(x if x.startswith("[[") else REF.sub(sub, x) for x in pieces)
    if new != line and line.lstrip().startswith("|"):
        problems.append(f"{where} link inside table row")
    return new

for n, folder in sorted(notes.items(), key=lambda kv: int(re.match(r"\d+", kv[0]).group())):
    changed = 0
    for f in part_files(folder):
        lines = open(f, encoding="utf-8").read().split("\n")
        fence = False
        out = []
        file_changed = 0
        for i, line in enumerate(lines, 1):
            s = re.sub(r"^(>\s?)+", "", line).strip()
            if s.startswith("```"):
                fence = not fence
                out.append(line)
                continue
            if fence:
                out.append(line)
                continue
            where = f"{n}/{os.path.basename(f)[:-3]}:{i}"
            new = convert(line, n, where)
            if new != line:
                file_changed += 1
                if not apply:
                    print(f"{where}\n  - {line.strip()[:160]}\n  + {new.strip()[:260]}")
            out.append(new)
        if apply and file_changed:
            open(f, "w", encoding="utf-8").write("\n".join(out))
        changed += file_changed
    print(f"## {n}: {changed} lines changed")

print("TOTAL links", total)
print("PROBLEMS", *problems, sep="\n")
print("MISSING NOTES")
for k, v in missing.items():
    print(k, [a for a, b in v])
