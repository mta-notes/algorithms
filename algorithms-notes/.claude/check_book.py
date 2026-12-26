# Checks the book. Every topic is a folder "L - <name>" (L = the topic's Hebrew letter: א, ב, ג...), and
# every part of it is a file "GG - <part name>.md" in that folder, where GG is the part's number in the
# whole book (two digits, continuous across topics). A part file opens with its properties (publish, url)
# and then the heading "# חלק G: <part name>"; its chapters are G.1, G.2, ...
# The url is "<topic-slug>/<GG>-<page-slug>": the topic slug has no number, and GG is the part's number.
# Usage: python3 -I .claude/check_book.py ["<part file>" | "<topic folder>"]
#   no argument: the whole book (also checks the numbering and the urls across files);
#   a folder: every part file in it; a file: just that part.
import glob
import os
import re
import subprocess
import sys

BOOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The folder of the diagram notes (one run of an algorithm, as a SketchBit block with steps, in each note). It is
# not a topic: its name has no "L - " prefix. It must not open with "ת " either: Git skips those folders.
DIAGRAMS = "ריצות"


def part_files(folder):
    files = [f for f in glob.glob(os.path.join(folder, "*.md")) if re.match(r"^\d+ - ", os.path.basename(f))]
    others = [f for f in glob.glob(os.path.join(folder, "*.md")) if f not in files]
    return sorted(files, key=lambda f: int(os.path.basename(f).split(" ")[0])) + sorted(others)


LETTERS = "אבגדהוזחטיכלמנסעפצקרשת"
TOPIC_PREFIX = r"^(\d+|[א-ת]) - "


def topic_number(name):
    """The number of a topic folder: its letter's place in the alphabet (א=1), or the digits of an old NN prefix."""
    prefix = os.path.basename(name).split(" ")[0]
    return int(prefix) if prefix.isdigit() else LETTERS.index(prefix) + 1


def topic_folders():
    folders = [d for d in glob.glob(os.path.join(BOOK, "*")) if os.path.isdir(d)
               and re.match(TOPIC_PREFIX, os.path.basename(d))]
    return sorted(folders, key=topic_number)


def properties(path):
    """The YAML properties at the top of a part file, as {key: value}, or None when there are none."""
    lines = open(path, encoding="utf-8").read().split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        return None
    end = lines.index("---", 1)
    props = {}
    for line in lines[1:end]:
        m = re.match(r"^([\w-]+):\s*(.*?)\s*$", line)
        if m:
            props[m.group(1)] = m.group(2)
    return props


def natural(s):
    # The site orders its pages by url, comparing numbers by value ("2" < "10")
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]


def diagram_problems():
    """The diagram notes: each holds only SketchBit blocks, and each is embedded in a part of the book."""
    problems = []
    folder = os.path.join(BOOK, DIAGRAMS)
    if not os.path.isdir(folder):
        return problems
    embedded = {}  # the note's name -> the part files that embed it
    for d in topic_folders():
        for f in part_files(d):
            for line in open(f, encoding="utf-8").read().split("\n"):
                m = re.fullmatch(r"(?:>\s?)*\s*!\[\[" + re.escape(DIAGRAMS) + r"/([^\]|#]+)(?:\|[^\]]*)?\]\]\s*", line)
                if m:
                    embedded.setdefault(m.group(1).strip(), []).append(os.path.relpath(f, BOOK))
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".md"):
            continue
        rel = f"{DIAGRAMS}/{name}"
        fence = False
        for line in open(os.path.join(folder, name), encoding="utf-8").read().split("\n"):
            if line.strip().startswith("```"):
                fence = not fence
            elif not fence and line.strip():
                problems.append(f"{rel}: a diagram note holds only ```sketchbit blocks, but it has: {line[:50]}")
                break
        if fence:
            problems.append(f"{rel}: unclosed code fence")
        if name[:-3] not in embedded:
            problems.append(f"{rel}: this diagram note is not embedded in any part")
        elif len(embedded[name[:-3]]) > 1:
            problems.append(f"{rel}: embedded more than once ({', '.join(embedded[name[:-3]])})")
    return problems


def book_problems():
    """Checks that need the whole book: continuous part numbers, and urls that are unique and in reading order."""
    problems = []
    expected = 1
    urls = []
    for d in topic_folders():
        name = os.path.basename(d)
        if not re.match(r"^[א-ת] - \S", name):
            problems.append(f'topic folder name must look like "L - <name>" (a Hebrew letter): {name}')
        for f in part_files(d):
            rel = os.path.relpath(f, BOOK)
            m = re.match(r"^(\d+) - ", os.path.basename(f))
            if not m:
                continue
            if int(m.group(1)) != expected:
                problems.append(f"{rel}: part number {int(m.group(1))}, expected {expected} "
                                f"(parts are numbered continuously across the book)")
            expected = int(m.group(1)) + 1
            props = properties(f) or {}
            if props.get("url"):
                urls.append((props["url"], rel, int(m.group(1))))
    problems += diagram_problems()
    seen = {}
    for url, rel, _ in urls:
        if url in seen:
            problems.append(f"{rel}: url {url} is already used by {seen[url]}")
        seen[url] = rel
    # The site orders its pages by the page name (the part after the slash), so the numbers must rise
    for (a, ra, _), (b, rb, _) in zip(urls, urls[1:]):
        if natural(a.split("/")[-1]) >= natural(b.split("/")[-1]):
            problems.append(f"{rb}: url {b} does not come after {a} ({ra}); the site orders pages by the part number in the url")
    return problems


if len(sys.argv) < 2 or os.path.isdir(sys.argv[1]):
    # A folder or the whole book: check each part file on its own
    folders = [sys.argv[1]] if len(sys.argv) >= 2 else topic_folders()
    files = [f for d in folders for f in part_files(d)]
    bad = 0
    for f in files:
        out = subprocess.run([sys.executable, "-I", os.path.abspath(__file__), f],
                             capture_output=True, text=True).stdout
        if "NO PROBLEMS FOUND" not in out:
            bad += 1
            print(f"=== {os.path.relpath(f, BOOK)}\n{out.split(chr(10), 1)[1].rstrip()}")
    if len(sys.argv) < 2:
        whole = book_problems()
        if whole:
            bad += 1
            print("=== the whole book\n" + "\n".join(whole))
    print(f"checked {len(files)} part files: " + (f"{bad} with problems" if bad else "NO PROBLEMS FOUND"))
    sys.exit()

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
lines = text.split("\n")
problems = []


def report(msg, i=None):
    problems.append(f"line {i + 1}: {msg}" if i is not None else msg)


# Properties at the top of the file: "publish: true|false" and "url: <topic>/<page>" (the page's
# address on the site). They are not text, so the other checks skip them.
start = 0
if lines[0] == "---":
    if "---" not in lines[1:]:
        report("properties block (---) is not closed", 0)
    else:
        start = lines.index("---", 1) + 1
        props = properties(path)
        if props.get("publish") not in ("true", "false"):
            report("property publish must be true or false", 0)
        url = props.get("url", "")
        if not re.match(r"^[a-z]+(-[a-z]+)*/\d{2}-[a-z0-9]+(-[a-z0-9]+)*$", url):
            report("property url must look like <topic-slug>/<GG>-<page-slug>: a topic slug of lowercase English "
                   "words without a number, and GG = the part's number in the book, two digits", 0)
        else:
            own_part = re.match(r"^(\d+) - ", os.path.basename(path))
            if own_part and int(url.split("/")[1][:2]) != int(own_part.group(1)):
                report(f"the number in the url ({url}) must be the part's number ({int(own_part.group(1)):02d})", 0)
else:
    report("the file must open with its properties: publish and url", 0)

# Mark lines inside fenced code blocks (``` ... ```), including fences quoted with "> "
in_code = [i < start for i in range(len(lines))]
fence_open = False
for i, line in enumerate(lines):
    if i < start:
        continue
    stripped = re.sub(r"^(>\s?)+", "", line).strip()
    if stripped.startswith("```"):
        in_code[i] = True
        fence_open = not fence_open
        continue
    in_code[i] = fence_open
if fence_open:
    report("unclosed code fence")

# Headings
headings = []
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    m = re.match(r"^(#{1,6}) (.*)$", line)
    if m:
        headings.append((i, len(m.group(1)), m.group(2).strip()))
        if len(m.group(1)) == 3:
            report("### heading is not allowed", i)

# The file is one part: its name is "GG - <part name>.md" and its first line after the properties is
# "# חלק G: <part name>" (a ":" in the part name is left out of the file name). It has no title page
# and no table of contents.
file_m = re.match(r"^(\d{2,}) - (.+)\.md$", os.path.basename(path))
if not file_m:
    report('part file name must look like "GG - <part name>.md" (two digits)')
first = re.match(r"^# חלק (\d+): (.+)$", lines[start]) if start < len(lines) else None
if not first:
    report('the first line after the properties must be the part heading "# חלק G: <part name>"', start)
elif file_m and (int(first.group(1)) != int(file_m.group(1))
                 or re.sub(r"\s+", " ", first.group(2).replace(":", "")).strip() != file_m.group(2)):
    report(f"file name does not match the part heading: {lines[start]}", start)
if sum(1 for _, level, _ in headings if level == 1) > 1:
    report("more than one # heading: every part is a file of its own")

# Part / chapter numbering
# Chapters that are deliberately left without a number (and are skipped by the numbering sequence).
UNNUMBERED_CHAPTERS = ("מה אפשר לפתור בעזרת DFS",)
part_no = int(file_m.group(1)) - 1 if file_m else 0
chap_no = 0
for i, level, title in headings:
    if level == 1 and title == "תוכן עניינים":
        report("no table of contents: the book has none", i)
    elif level == 1:
        m = re.match(r"^חלק (\d+): \S", title)
        if not m:
            report(f'part heading must look like "חלק N: <name>": {title}', i)
            continue
        n = int(m.group(1))
        if n != part_no + 1:
            report(f"part numbering jumps to {n}", i)
        part_no, chap_no = n, 0
        # no text between part heading and first chapter
        j = i + 1
        while j < len(lines) and lines[j].strip() == "":
            j += 1
        if j < len(lines) and not lines[j].startswith("## "):
            report("text between part heading and first chapter", i)
    elif level == 2:
        m = re.match(r"^(\d+)\.(\d+) ", title)
        if not m and title in UNNUMBERED_CHAPTERS:
            continue
        if not m:
            report(f"chapter heading without number: {title}", i)
            continue
        p, c = int(m.group(1)), int(m.group(2))
        # an optional N.0 chapter may open a part (e.g. the part's structure and basic concepts)
        opening_zero = p == part_no and c == 0 and chap_no == 0
        if not opening_zero and (p != part_no or c != chap_no + 1):
            report(f"chapter numbering off: {p}.{c} (expected {part_no}.{chap_no + 1})", i)
        chap_no = c
    elif level == 4:
        report(f"#### heading is not allowed: examples have no heading: {title}", i)

# Internal links
heading_texts = set(t for _, _, t in headings)
link_targets = set(t.replace(":", "") for t in heading_texts)
link_targets = set(re.sub(r"\s+", " ", t) for t in link_targets)
# No block ids: the site importer resolves only headings, so [[#^some-id|...]] fails the build
BLOCK_ID_LINK = "link to a block id: the site importer cannot resolve it and the build fails; write plain text or link the chapter heading"
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    for m in re.finditer(r"\[\[#([^\]|]+)(\|[^\]]*)?\]\]", line):
        target = m.group(1)
        if target.startswith("^"):
            report(f"{BLOCK_ID_LINK}: {target}", i)
        elif target not in link_targets:
            report(f"broken link: {target}", i)

# Links to other part files (of this topic or another one):
# [[<topic folder>/<part file>#<heading>|text]] or [[<topic folder>/<part file>|text]], always with the folder
book_dir = BOOK
existing_notes = {}  # topic number ("4", the letter's place in the alphabet) -> topic folder name ("ד - מיון טופולוגי")
for d in topic_folders():
    existing_notes[str(topic_number(d))] = os.path.basename(d)
existing_parts = set()  # "<topic folder>/<part file>" without .md
for d in topic_folders():
    for f in part_files(d):
        existing_parts.add(os.path.basename(d) + "/" + os.path.basename(f)[:-3])


def note_link_targets(note_name):
    targets = set()
    fence = False
    for l in open(os.path.join(book_dir, note_name + ".md"), encoding="utf-8"):
        s = re.sub(r"^(>\s?)+", "", l).strip()
        if s.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        m = re.match(r"^#{1,6} (.*)$", l.rstrip("\n"))
        if m:
            targets.add(re.sub(r"\s+", " ", m.group(1).strip().replace(":", "")))
    return targets


target_cache = {}
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    for m in re.finditer(r"(?<!!)\[\[([^#\]|][^#\]|]*)(?:#([^\]|]+))?(\|[^\]]*)?\]\]", line):
        note, heading = m.group(1), m.group(2)
        if note not in existing_parts:
            report(f"link to a part file that does not exist (write the full '<topic folder>/<part file>'): {note}", i)
            continue
        if heading and heading.startswith("^"):
            report(f"{BLOCK_ID_LINK}: {note}#{heading}", i)
        elif heading:
            if note not in target_cache:
                target_cache[note] = note_link_targets(note)
            if heading not in target_cache[note]:
                report(f"broken link to a heading in another note: {note}#{heading}", i)

# Embedded diagram notes: a run of an algorithm is a SketchBit block with steps, kept in a note of its own in the
# diagrams folder and embedded in the part with ![[<diagrams folder>/<note>]], alone on its line. The site importer
# puts the note's blocks in place of the line, as Obsidian does.
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    for m in re.finditer(r"!\[\[([^\]|#]+)(\|[^\]]*)?\]\]", line):
        target = m.group(1).strip()
        if re.search(r"\.[A-Za-z0-9]{2,5}$", target):
            continue  # an image
        if not re.fullmatch(r"(>\s?)*\s*!\[\[[^\]]*\]\]\s*", line):
            report(f"an embedded note must be alone on its line: {line[:70]}", i)
        if not re.fullmatch(re.escape(DIAGRAMS) + r"/[^/]+", target):
            report(f"an embedded note must be '{DIAGRAMS}/<note name>': {target}", i)
        elif not os.path.isfile(os.path.join(BOOK, target + ".md")):
            report(f"embedded diagram note does not exist: {target}", i)

# Every textual reference to another note ("בנושא 4", "מנושא 9א") must be a link,
# unless the target note does not exist yet. A reference to the note itself is not allowed either.
own_folder = os.path.basename(os.path.dirname(os.path.abspath(path)))
own_number = str(topic_number(own_folder)) if re.match(TOPIC_PREFIX, own_folder) else None
for i, line in enumerate(lines):
    if in_code[i] or line.lstrip().startswith("<") or line.startswith("#"):
        continue
    bare = re.sub(r"\[\[[^\]]*\]\]", "", line)  # drop everything that is already a link
    bare = re.sub(r"==.*?==", "", bare)
    for m in re.finditer(r"נושא (\d+)(?!\d)", bare):
        n = m.group(1)
        if n in existing_notes and n != own_number:
            report(f"reference to note {n} is not an Obsidian link: {line[:70]}", i)
        elif n == own_number:
            report(f"textual reference to the note itself ({n}); write 'בנושא הזה' instead: {line[:70]}", i)

# The words of a link must agree with where it goes. The book names its units like this: a topic is a folder
# ("בנושא 4"), a part is a whole file and its number is the book-wide G ("בחלק 12", the link goes to the heading
# "# חלק 12"), a chapter is a "## G.N" heading ("בפרק 12.3", the link goes to that heading). A text that says
# "part" must not go to a chapter, and a text that says "chapter" must not go to a part. Chapter and part numbers
# are unique in the whole book, so a reference to either says only its number ("בפרק 9.2", "בחלק 27"), never the
# topic ("בנושא 3, בפרק 9.2"); only a reference to a whole topic says "בנושא N".
def has_word(word, s):
    """The word with the optional one-letter prefixes Hebrew puts in front of it (ב, מ, ה, ו, כ, ש, ל)."""
    return re.search(r"(?<![א-ת])[בלמהוכש]{0,2}" + word + r"(?![א-ת])", s) is not None


LINK_WITH_TEXT = re.compile(r"(?<!!)\[\[([^#\]|]*)(?:#([^\]|]+))?\|([^\]]*)\]\]")
own_note = own_folder + "/" + os.path.basename(path)[:-3]
own_part_m = re.match(r"^(\d+) - ", os.path.basename(path))
own_part_no = int(own_part_m.group(1)) if own_part_m else None
chapter_lines = [i for i, level, _ in headings if level == 2]  # the chapters of this file, in order
chapter_titles = [re.sub(r"\s+", " ", t.replace(":", "")) for _, level, t in headings if level == 2]
first_part_of_topic = {}  # topic folder -> the number of its first part
for p in existing_parts:
    folder, stem = p.split("/")
    n = int(stem.split(" ")[0])
    first_part_of_topic[folder] = min(n, first_part_of_topic.get(folder, n))

for i, line in enumerate(lines):
    if in_code[i]:
        continue
    for m in LINK_WITH_TEXT.finditer(line):
        note, heading, alias = m.group(1) or own_note, m.group(2), m.group(3)
        if note not in existing_parts or (heading and heading.startswith("^")):
            continue  # already reported above
        heading = re.sub(r"\s+", " ", heading.strip()) if heading else None
        t_part = int(note.split("/")[1].split(" ")[0])
        t_topic = topic_number(note.split("/")[0])
        chap = re.match(r"^(\d+)\.(\d+) ", heading) if heading else None
        part_head = re.match(r"^חלק (\d+) ", heading) if heading else None
        says_part, says_chapter = has_word(r"חלק(?:ים)?", alias), has_word(r"פרק(?:ים)?", alias)
        where = f"[[...{('#' + heading) if heading else ''}|{alias}]]"
        for n in re.findall(r"נושא (\d+)", alias):
            if int(n) != t_topic:
                report(f"the text says topic {n} but the link goes to topic {t_topic}: {where}", i)
        if re.search(r"נושא \d+", alias) and (chap or part_head):
            report("a reference to a chapter or a part does not name its topic, because their numbers are unique "
                   f"in the whole book: write just 'בפרק G.N' or 'בחלק G': {where}", i)
        for g, c in re.findall(r"פרק(?:ים)? (\d+)\.(\d+)", alias):
            if not chap:
                report(f"the text names chapter {g}.{c} but the link does not go to a chapter heading: {where}", i)
            elif (int(g), int(c)) != (int(chap.group(1)), int(chap.group(2))):
                report(f"the text names chapter {g}.{c} but the link goes to chapter {chap.group(1)}.{chap.group(2)}: {where}", i)
        if says_part and chap:
            report(f"the text says 'part' but the link goes to chapter {chap.group(1)}.{chap.group(2)}: say 'בפרק "
                   f"{chap.group(1)}.{chap.group(2)}', or link the part heading '#חלק G <name>': {where}", i)
        if says_chapter and not chap:
            report(f"the text says 'chapter' but the link does not go to a chapter heading: {where}", i)
        if says_part and not chap:
            if not part_head:
                report(f"a link to a whole part must go to its heading '#חלק {t_part} <name>': {where}", i)
            for n in re.findall(r"חלק (\d+)(?![\d.])", alias):
                if int(n) != t_part:
                    report(f"the text says part {n} but the link goes to part {t_part}: {where}", i)
        if own_part_no is not None and not chap and re.search(r"חלק הקודם", alias) and t_part != own_part_no - 1:
            report(f"'the previous part' must be part {own_part_no - 1}, but the link goes to part {t_part}: {where}", i)
        if own_part_no is not None and not chap and re.search(r"חלק הבא", alias) and t_part != own_part_no + 1:
            report(f"'the next part' must be part {own_part_no + 1}, but the link goes to part {t_part}: {where}", i)
        if re.search(r"נושא \d+", alias) and not chap and not part_head:
            if t_part != first_part_of_topic.get(note.split("/")[0]):
                report(f"a link to a whole topic goes to the file of its first part, not part {t_part}: {where}", i)
        # "the previous chapter" / "the next chapter" is the neighbour of the chapter the link sits in
        for word, step in (("הקודם", -1), ("הבא", 1)):
            if re.search(r"פרק " + word, alias):
                here = max((k for k, j in enumerate(chapter_lines) if j <= i), default=None)
                if note != own_note or not chap or here is None:
                    report(f"'the {'previous' if step < 0 else 'next'} chapter' must be a chapter of this part "
                           f"(for another part say 'בחלק {word}'): {where}", i)
                elif not 0 <= here + step < len(chapter_titles) or chapter_titles[here + step] != heading:
                    report(f"'the {'previous' if step < 0 else 'next'} chapter' is not the chapter next to this one: {where}", i)

# Plain-text references: a chapter reference is a link, "סעיף" is not a name for a chapter, and the first chapter of a
# part has no "previous chapter" (the part before it is "the previous part"), nor the last one a "next chapter"
def bare_text(line):
    return re.sub(r"==.*?==", "", re.sub(r"\[\[[^\]]*\]\]", "", line))


for i, line in enumerate(lines):
    if in_code[i] or line.startswith("#") or line.lstrip().startswith("<"):
        continue
    bare = bare_text(line)
    if re.search(r"פרק(?:ים)? \d+\.\d+", bare):
        report(f"a chapter reference must be a link, [[#G.N <heading>|בפרק G.N]]: {line[:70]}", i)
    if re.search(r"סעיף \d+\.\d+", re.sub(r"==.*?==", "", line)):  # also inside the text of a link
        report(f"a chapter is called 'פרק', not 'סעיף': {line[:70]}", i)
if chapter_lines:
    end_first = chapter_lines[1] if len(chapter_lines) > 1 else len(lines)
    for i in range(chapter_lines[0], end_first):
        if not in_code[i] and not lines[i].startswith("#") and re.search(r"פרק(?:ים)? (?:הקודם|הקודמים)", bare_text(lines[i])):
            report("this is the first chapter of the part, so there is no previous chapter before it: "
                   f"say 'בחלק הקודם': {lines[i][:70]}", i)
    for i in range(chapter_lines[-1], len(lines)):
        if not in_code[i] and not lines[i].startswith("#") and re.search(r"פרק(?:ים)? (?:הבא|הבאים)", bare_text(lines[i])):
            report("this is the last chapter of the part, so there is no next chapter after it: "
                   f"say 'בחלק הבא': {lines[i][:70]}", i)

# $$ rules
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    body = re.sub(r"^(>\s?)+", "", line)
    if "$$" in body and body.strip() != "$$":
        report(f"$$ not on its own line: {line[:60]}", i)
    if body.strip() == "$$":
        prefix = re.match(r"^((?:>\s?)*)", line).group(1)
        # find if opening or closing by counting previous $$ lines
        pass

# blank line before/after display math blocks
dd_lines = [i for i, l in enumerate(lines) if not in_code[i] and re.sub(r"^(>\s?)+", "", l).strip() == "$$"]
if len(dd_lines) % 2:
    report("odd number of $$ lines")
for a, b in zip(dd_lines[0::2], dd_lines[1::2]):
    before = re.sub(r"^(>\s?)+", "", lines[a - 1]).strip() if a > 0 else ""
    after = re.sub(r"^(>\s?)+", "", lines[b + 1]).strip() if b + 1 < len(lines) else ""
    if before != "":
        report("no blank line before $$ block", a)
    if after != "":
        report("no blank line after $$ block", b)
    if b - a != 2:
        report(f"display formula spans {b - a - 1} lines", a)

# Collect math segments
math_segments = []
for a, b in zip(dd_lines[0::2], dd_lines[1::2]):
    for k in range(a + 1, b):
        math_segments.append((k, re.sub(r"^(>\s?)+", "", lines[k])))
dd_set = set()
for a, b in zip(dd_lines[0::2], dd_lines[1::2]):
    dd_set.update(range(a, b + 1))
for i, line in enumerate(lines):
    if in_code[i] or i in dd_set:
        continue
    no_code = re.sub(r"`[^`]*`", "", line)
    parts = no_code.split("$")
    if len(parts) % 2 == 0:
        report(f"odd number of $ signs: {line[:70]}", i)
    for seg in parts[1::2]:
        math_segments.append((i, seg))

forbidden = [r"\\\\", r"\\,", r"\\;", r"\\!", r"\\\{", r"\\\}", r"\\%", r"\*",
             r"aligned", r"\\begin\{align", r"\\begin\{array", r"multline"]
for i, seg in math_segments:
    for pat in forbidden:
        if re.search(pat, seg):
            report(f"forbidden pattern {pat} in math: {seg[:60]}", i)
    if re.search(r"[\u0590-\u05FF]", seg) and "\\text{" not in seg:
        report(f"Hebrew in math without \\text: {seg[:60]}", i)

# Pipes inside math in table rows
for i, line in enumerate(lines):
    if in_code[i] or not line.startswith("|"):
        continue
    for seg in re.sub(r"`[^`]*`", "", line).split("$")[1::2]:
        if "|" in seg:
            report("pipe inside math in a table", i)

# Callouts: every line of a callout block starts with >
i = 0
while i < len(lines):
    if not in_code[i] and re.match(r"^> \[!", lines[i]):
        j = i + 1
        while j < len(lines) and lines[j].strip() != "":
            if not lines[j].startswith(">"):
                report("callout line without >", j)
            j += 1
        i = j
    else:
        i += 1

# "ובעברית פשוטה:" after definitions / lemmas / claims / theorems
# Chapters (by title, without the number) whose definitions are explained by examples instead
PLAIN_HEBREW_EXEMPT_CHAPTERS = ("גרפים מיוחדים",)


def chapter_name(i):
    name = ""
    for h_i, level, h_title in headings:
        if h_i > i:
            break
        if level <= 2:
            name = re.sub(r"^\d+\.\d+ ", "", h_title)
    return name


i = 0
while i < len(lines):
    m = re.match(r"^> \[!(הגדרה|למה|טענה|משפט)\]", lines[i]) if not in_code[i] else None
    if m:
        j = i + 1
        while j < len(lines) and lines[j].startswith(">"):
            j += 1
        while j < len(lines) and lines[j].strip() == "":
            j += 1
        # a run of consecutive definitions/claims: only the last one needs the explanation
        if j < len(lines) and re.match(r"^> \[!(הגדרה|למה|טענה|משפט)\]", lines[j]):
            i = j
            continue
        if (j >= len(lines) or not lines[j].startswith("ובעברית פשוטה:")) \
                and chapter_name(i) not in PLAIN_HEBREW_EXEMPT_CHAPTERS:
            report(f"[!{m.group(1)}] not followed by 'ובעברית פשוטה:'", i)
        i = j
    else:
        i += 1

# Callout titles: algorithms start with "אלגוריתם", claims with "טענה:", theorems with "משפט:",
# helper claims (callout type [!למה]) with "טענת עזר", no counterexample callouts
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    m = re.match(r"^> \[!(אלגוריתם|טענה|משפט|למה|דוגמה נגדית)\] ?(.*)$", line)
    if not m:
        continue
    kind, title = m.groups()
    if kind == "אלגוריתם" and not title.startswith("אלגוריתם"):
        report(f"[!אלגוריתם] title must start with 'אלגוריתם': {title}", i)
    if kind == "טענה" and not re.match(r"^טענה: \S", title):
        report(f"[!טענה] title must start with 'טענה: ' and a short summary: {title}", i)
    if kind == "משפט" and not re.match(r"^משפט: \S", title):
        report(f"[!משפט] title must start with 'משפט: ' and a short summary: {title}", i)
    if kind == "למה" and not title.startswith("טענת עזר"):
        report(f"[!למה] title must start with 'טענת עזר': {title}", i)
    if kind == "דוגמה נגדית":
        report("no [!דוגמה נגדית] callouts: write it inside the paragraphs", i)

# Claims, theorems and helper claims: the first paragraph is the setup and opens with "יהי" / "תהי" / "יהיו",
# and the statement itself starts a new paragraph (a line with only ">" between them).
for i, line in enumerate(lines):
    if in_code[i] or not re.match(r"^> \[!(למה|טענה|משפט)\]", line):
        continue
    body = []
    j = i + 1
    while j < len(lines) and lines[j].startswith(">"):
        body.append(lines[j][1:].strip())
        j += 1
    if not body or not re.match(r"^(\*\*)?ו?(יהי|תהי|יהיו|תהיינה)(?![א-ת])", body[0]):
        report(f"claim/theorem must open with a setup line (יהי / תהי / יהיו): {line[:70]}", i)
    elif "" not in body or not any(body[body.index("") + 1:]):
        report(f"claim/theorem: put the statement in its own paragraph after the setup (a '>' line between): {line[:70]}", i)

# Wording: "אמ\"ם" (not "אם ורק אם" or an iff arrow), and "טענת עזר" (not "למה" in the sense of a lemma)
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    visible = re.sub(r"==.*?==", "", line)
    if re.search(r"אם[ ־-]ורק[ ־-]אם|\\iff|\\[Ll]ongleftrightarrow|\\Leftrightarrow|⇔|⟺", visible):
        report(f"write אמ\"ם instead of 'אם ורק אם' or an iff arrow: {line[:70]}", i)
    visible = re.sub(r"\[!למה\]", "", visible)
    if re.search(r"(?<![א-ת])[ושמ]{0,2}(?:הלמה|בלמה|הלמות)(?![א-ת])|(?<![א-ת])ו?[במל]?למת(?![א-ת])", visible):
        report(f"write 'טענת עזר' instead of 'למה' (lemma): {line[:70]}", i)

# [!סיבוכיות] callouts: the title is just "סיבוכיות" and the body is one flowing sentence about the bottom line,
# opening with the algorithm name ("זמן הריצה של אלגוריתם X הוא Y"): no bold, no $$ formulas, no "זמן ריצה:" label.
# The breakdown (colored parts and the T(n,m) sum) is written in the paragraphs above the callout.
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    m = re.match(r"^> \[!סיבוכיות\] ?(.*)$", line)
    if not m:
        continue
    if m.group(1).strip() != "סיבוכיות":
        report("[!סיבוכיות] title must be exactly 'סיבוכיות': " + m.group(1).strip(), i)
    j = i + 1
    while j < len(lines) and lines[j].startswith(">"):
        body = lines[j][1:].strip()
        if body.startswith("$$"):
            report("[!סיבוכיות] callout holds only the bottom line: move the breakdown and the T(n,m) formula to the paragraphs above it", j)
        if "**" in body:
            report("[!סיבוכיות] callout is a plain flowing sentence: no bold", j)
        j += 1

# [!שאלה] / [!תשובה] must not be inside > and must pair up
q = a = 0
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    if re.match(r"^>.*\[!(שאלה|תשובה)\]", line):
        report("question/answer marker inside a callout", i)
    if line.strip() == "[!שאלה]":
        q += 1
    if line.strip() == "[!תשובה]":
        a += 1
if q != a:
    report(f"{q} questions vs {a} answers")

# Hyphen between Hebrew letters, or Hebrew prefix + hyphen + math/number
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    no_code = re.sub(r"`[^`]*`", "", line)
    no_math = re.sub(r"\$[^$]*\$", "X", no_code)
    if re.search(r"[\u0590-\u05FF]-[\u0590-\u05FFX0-9]", no_math) or re.search(r"(^|\s)[בלמהוכש]-", no_math):
        report(f"regular hyphen instead of maqaf: {line[:70]}", i)

# Diagrams are SketchBit, never Mermaid
for i, line in enumerate(lines):
    if line.strip().lstrip("> ").startswith("```mermaid"):
        report("mermaid block: draw it with SketchBit instead", i)

# No references to the slides/reader in reader-facing text (allowed only inside ==...== check markers,
# and in a note of Niv's, which says whether something was only in the slides or only in the recording)
for i, line in enumerate(lines):
    if line.startswith("> **הערה של ניב:**"):
        continue
    visible = re.sub(r"==.*?==", "", line)
    if re.search(r"שקף|שקפים|השקפים|מצגת|מצגות|מקראה|המקראה", visible):
        report(f"reference to slides/reader outside ==...==: {line[:70]}", i)

# Terminology: a book note is a "נושא" (not "קובץ"), a "#" heading is a "חלק", a "##" heading is a "פרק"
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    visible = re.sub(r"==.*?==", "", line)
    if re.search(r"(?<![א-ת])[ובלמהכש]{0,3}קובץ (\d|הזה)", visible):
        report(f'use "נושא" instead of "קובץ" for a book note: {line[:70]}', i)

if "# אינדקס קישורים לשאלות ההרצאה" in lines:
    report("the question index section was removed from the book: delete it")

# Reminders go in a [!פלשבק] callout, not in a paragraph (or callout line) that opens with "תזכורת"
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    body = re.sub(r"^>\s?", "", line)
    if re.match(r"^(\*\*)?(\S+ \S+, )?תזכורת( קצרה)?\b", body) and not line.startswith("#"):
        report(f"reminder paragraph: put it in a [!פלשבק] callout without the word תזכורת: {line[:70]}", i)

# Examples have no heading and no visible number, so the text must not refer to "דוגמה N".
# Point at the chapter that holds the example instead, e.g. "הגרף [[#1.3 ...|מפרק 1.3]]".
for i, line in enumerate(lines):
    if in_code[i]:
        continue
    visible = re.sub(r"==.*?==", "", line)
    if re.search(r"דוגמ(?:ה|אות) \d", visible):
        report(f"numbered example reference (examples have no number): {line[:70]}", i)
if "<div style=" in text:
    report("title page block: the book has no title pages, delete it")

print(f"headings: {len(headings)}, math segments: {len(math_segments)}, questions: {q}")
print("\n".join(problems) if problems else "NO PROBLEMS FOUND")
