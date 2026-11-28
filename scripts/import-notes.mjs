// מייבא את הנושאים מהכספת של Obsidian לתיקייה content/ של האתר.
//
//   node scripts/import-notes.mjs [תיקיית הכספת]
//
// ברירת המחדל לכספת היא NOTES_DIR, ואם הוא לא מוגדר, המיקום ב-OneDrive. את Sketcode
// הסקריפט לוקח מ-SKETCODE_DIR, ואם הוא לא מוגדר, מ-~/Documents/GitHub/Sketcode.
// הסקריפט מוחק ובונה מחדש את התיקיות של הנושאים שב-TOPICS ואת content/images, ולא
// נוגע ב-content/index.md. מריצים אותו שוב אחרי כל שינוי בכספת.
//
// מה הוא עושה לכל נושא:
//   - כל קובץ חלק ("K - שם החלק.md") בתיקיית הנושא הופך לעמוד. כותרת החלק
//     ("# חלק K: שם") הופכת ל-title, ושם הנושא ל-group;
//   - מצייר כל בלוק ```sketcode ל-SVG בתוך העמוד, עם המנוע של Sketcode. כך האתר
//     והבנייה ב-GitHub לא צריכים את Sketcode בכלל, והריפו שלו נשאר פרטי;
//   - מתקן את הקישורים ([[#כותרת]], [[נושא N - .../K - ...#כותרת]]) כך שיצביעו לעמוד
//     הנכון באתר. קישור לנושא שעוד לא באתר נשאר טקסט, ויהפוך לקישור כשהנושא ייכנס;
//   - מעתיק את התמונות שהעמודים מציגים ל-content/images, ואת ההגדרות של Callout Studio.

import { copyFileSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs"
import { createRequire } from "node:module"
import { tmpdir } from "node:os"
import { basename, dirname, join, resolve } from "node:path"
import { fileURLToPath, pathToFileURL } from "node:url"

const here = resolve(dirname(fileURLToPath(import.meta.url)), "..")
const vault = resolve(
  process.argv[2] ??
    process.env.NOTES_DIR ??
    join(process.env.HOME, "Library/CloudStorage/OneDrive-Personal/Computer Science/Courses/אלגוריתמים/Algorithms book"),
)
const sketcodeDir = resolve(process.env.SKETCODE_DIR ?? join(process.env.HOME, "Documents/GitHub/Sketcode"))
const content = join(here, "content")

// הנושאים שבאתר, לפי הסדר. n: מספר הנושא בכספת ("נושא N - ..."). dir: התיקייה באתר.
// pages: כתובת לכל חלק, לפי מספר החלק בשם הקובץ (1, 2, 3...). כדי להוסיף נושא, מוסיפים
// כאן שורה ומריצים שוב. אם מספר הכתובות לא תואם למספר החלקים, הסקריפט אומר מה חסר.
const TOPICS = [
  { n: 1, dir: "01-algorithms", pages: ["01-problems-and-algorithms", "02-reduction", "03-design-methods"] },
  { n: 2, dir: "02-number-representation", pages: ["01-representing-numbers", "02-addition", "03-multiplication"] },
  {
    n: 3,
    dir: "03-graph-concepts",
    pages: ["01-basic-definitions", "02-paths-cycles-connectivity", "03-graph-representation", "04-exercises"],
  },
  {
    n: 4,
    dir: "04-topological-sort",
    pages: ["01-the-problem", "02-the-algorithm", "03-correctness", "04-efficiency", "05-exercises"],
  },
  {
    n: 5,
    dir: "05-euler-circuit",
    pages: [
      "01-problem-and-theorem",
      "02-finding-an-euler-circuit",
      "03-efficient-implementation",
      "04-euler-path",
      "05-hamiltonian-cycle",
      "06-exercises",
    ],
  },
]

const problems = []
const pending = new Set() // נושאים שיש אליהם קישורים, אבל הם עוד לא באתר
const images = new Map() // שם → נתיב בכספת

// ---------------------------------------------------------------- הנושאים בכספת

const folders = readdirSync(vault, { withFileTypes: true })
  .filter((entry) => entry.isDirectory())
  .map((entry) => entry.name.match(/^נושא (\d+) - (.+)$/))
  .filter(Boolean)
  .map((m) => ({ name: m[0], n: Number(m[1]), title: m[2].trim() }))

const isFence = (line) => line.match(/^((?:>\s?)*)\s*(`{3,}|~{3,})/)

const topics = TOPICS.map((topic) => {
  const folder = folders.find((f) => f.n === topic.n)
  if (!folder) throw new Error(`לא נמצאה בכספת תיקייה "נושא ${topic.n} - ..."`)
  const files = readdirSync(join(vault, folder.name))
    .map((name) => name.match(/^(\d+) - (.+)\.md$/))
    .filter(Boolean)
    .sort((a, b) => Number(a[1]) - Number(b[1]))
  if (files.length !== topic.pages.length) {
    const list = files.map((m) => `  ${m[0]}`).join("\n")
    throw new Error(
      `${folder.name}: ${files.length} חלקים, אבל ${topic.pages.length} כתובות ב-pages. עדכנו את TOPICS.\n${list}`,
    )
  }
  const chapters = files.map((m, i) => {
    const file = m[0]
    const lines = readFileSync(join(vault, folder.name, file), "utf8").replace(/\r\n/g, "\n").split("\n")
    const first = lines.findIndex((line) => line.trim() !== "")
    const heading = lines[first]?.match(/^# חלק (\d+):\s*(.+?)\s*$/)
    let title = m[2]
    if (heading) {
      title = heading[2]
      lines.splice(0, first + 1)
    } else {
      problems.push(`${folder.name}/${file}: השורה הראשונה היא לא "# חלק ${m[1]}: ..."`)
    }
    return {
      part: Number(m[1]),
      file: file.replace(/\.md$/, ""),
      heading: heading?.[0].slice(2),
      title,
      slug: `${topic.dir}/${topic.pages[i]}`,
      lines,
    }
  })
  return { ...topic, folder: folder.name, title: folder.title, chapters }
})

// ---------------------------------------------------------------- עוגנים

// Obsidian משמיט מקישור לכותרת סימנים כמו ":" ו-"?", אז משווים בלעדיהם.
const normal = (s) =>
  s
    .replace(/[:?!,"'׳״]/g, "")
    .replace(/\s+/g, " ")
    .trim()

for (const topic of topics) {
  for (const chapter of topic.chapters) {
    chapter.headings = new Map() // טקסט כותרת → הכותרת כמו שהיא
    let fence = null
    for (const line of chapter.lines) {
      const marker = isFence(line)
      if (marker) {
        if (!fence) fence = marker[2]
        else if (line.replace(/^(?:>\s?)*\s*/, "").startsWith(fence)) fence = null
        continue
      }
      const h = !fence && line.match(/^#{2,6}\s+(.+?)\s*$/)
      if (h) chapter.headings.set(normal(h[1]), h[1])
    }
  }
}

// ---------------------------------------------------------------- Sketcode

const sketcode = await loadSketcode()

// esbuild של Sketcode אורז את המנוע ואת הנוסחאות (MathJax) לקובץ אחד, כמו שהטסטים שלו עושים.
async function loadSketcode() {
  if (!existsSync(join(sketcodeDir, "packages/core/src/index.ts"))) {
    throw new Error(`אין Sketcode ב-${sketcodeDir}. הגדירו SKETCODE_DIR לתיקייה של הריפו.`)
  }
  const require = createRequire(join(sketcodeDir, "package.json"))
  let esbuild
  try {
    esbuild = require("esbuild")
  } catch {
    throw new Error(`אין node_modules ב-${sketcodeDir}. הריצו שם npm install.`)
  }
  const outfile = join(tmpdir(), `sketcode-import-${process.pid}.mjs`)
  await esbuild.build({
    stdin: {
      contents: [
        `export { render, useMath, SketchError } from "./packages/core/src/index.ts"`,
        `export { prepare } from "./packages/math/src/index.ts"`,
      ].join("\n"),
      resolveDir: sketcodeDir,
      loader: "ts",
    },
    bundle: true,
    platform: "node",
    format: "esm",
    outfile,
    logLevel: "warning",
  })
  const engine = await import(pathToFileURL(outfile).href)
  rmSync(outfile, { force: true })
  engine.useMath(await engine.prepare())
  return engine
}

// כל בלוק ```sketcode הופך ל-<figure class="sketcode"> עם ה-SVG, בשורה אחת (גם בתוך
// callout, עם ה-> שלו). שורה ריקה הייתה סוגרת את בלוק ה-HTML.
function drawDiagrams(body, chapter) {
  const out = []
  const lines = body.split("\n")
  let count = 0
  for (let i = 0; i < lines.length; i++) {
    const open = lines[i].match(/^((?:>\s?)*)\s*```sketcode\s*$/)
    if (!open) {
      out.push(lines[i])
      continue
    }
    const prefix = open[1]
    const source = []
    let j = i + 1
    for (; j < lines.length; j++) {
      const line = lines[j].slice(prefix.length)
      if (/^\s*```\s*$/.test(line)) break
      source.push(line)
    }
    if (j === lines.length) problems.push(`${chapter.slug}: בלוק sketcode שלא נסגר`)
    count++
    out.push(prefix + figure(source.join("\n"), `${chapter.slug.replace(/\W+/g, "-")}-${count}`, chapter))
    i = j
  }
  return out.join("\n")
}

function figure(source, key, chapter) {
  try {
    const { svg } = sketcode.render(source)
    return `<figure class="sketcode">${uniqueIds(svg, key).replace(/>\s*\n\s*</g, "><").replace(/\n/g, " ")}</figure>`
  } catch (e) {
    const where = e instanceof sketcode.SketchError && e.line > 0 ? `, שורה ${e.line}: ${source.split("\n")[e.line - 1]?.trim()}` : ""
    problems.push(`${chapter.slug}: ציור ${key.split("-").pop()} לא נוצר (${e.message}${where})`)
    const text = String(e.message).replace(/[<>&]/g, (c) => ({ "<": "&lt;", ">": "&gt;", "&": "&amp;" })[c])
    return `<div class="sketcode-error">Sketcode: ${text}</div>`
  }
}

// כמה SVG באותו עמוד חולקים מרחב שמות אחד של id (למשל התבנית של hatched), אז לכל
// ציור יש סיומת משלו.
function uniqueIds(svg, key) {
  const ids = [...svg.matchAll(/\bid="([^"]+)"/g)].map((m) => m[1])
  for (const id of new Set(ids)) {
    const escaped = id.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")
    svg = svg.replace(new RegExp(`(id="|#)${escaped}(?=["')])`, "g"), `$1${id}-${key}`)
  }
  return svg
}

// ---------------------------------------------------------------- כתיבת העמודים

for (const topic of topics) rmSync(join(content, topic.dir), { recursive: true, force: true })
rmSync(join(content, "images"), { recursive: true, force: true })

const yamlString = (s) => JSON.stringify(s)
let diagrams = 0

for (const topic of topics) {
  mkdirSync(join(content, topic.dir), { recursive: true })
  for (const chapter of topic.chapters) {
    let body = chapter.lines.join("\n")
    body = obsidianOnly(body)
    body = outsideCode(body, (text) => fixLinks(text, topic, chapter))
    body = outsideCode(body, (text) => collectImages(text, topic, chapter))
    body = drawDiagrams(body, chapter)
    diagrams += (body.match(/<figure class="sketcode">/g) ?? []).length
    body = body.replace(/\n{3,}/g, "\n\n").trim()

    const front = [
      "---",
      `title: ${yamlString(chapter.title)}`,
      `group: ${yamlString(topic.title)}`,
      `topic: ${topic.n}`,
      "---",
      "",
    ]
    writeFileSync(join(content, `${chapter.slug}.md`), front.join("\n") + "\n" + body + "\n")
  }
}

// דברים ש-Obsidian סולח עליהם והאתר לא:
//   - רווח קשיח (nbsp) אחרי סוג תיבת ההבלטה, "> [!משפט] ": Quartz לא מזהה את התיבה;
//   - הסביבה multline של MathJax, שאין ב-KaTeX: gather* הכי קרובה אליה.
function obsidianOnly(body) {
  return body
    .replace(/^((?:>\s*)+\[![^\]]+\][+-]?)[ \t ]+$/gm, "$1")
    .replace(/^((?:>\s*)+\[![^\]]+\][+-]?) +/gm, "$1 ")
    .replace(/\\(begin|end)\{multline\*?\}/g, "\\$1{gather*}")
}

// מפעיל fn רק על הטקסט שמחוץ לבלוקי קוד ולקוד בתוך שורה, כדי ש-[[...]] בקוד (וב-sketcode)
// יישאר כמו שהוא.
function outsideCode(body, fn) {
  const out = []
  let fence = null
  for (const line of body.split("\n")) {
    const marker = isFence(line)
    if (marker) {
      if (!fence) fence = marker[2]
      else if (line.replace(/^(?:>\s?)*\s*/, "").startsWith(fence)) fence = null
      out.push(line)
      continue
    }
    if (fence) out.push(line)
    else out.push(line.split(/(`[^`]*`)/).map((part, i) => (i % 2 ? part : fn(part))).join(""))
  }
  return out.join("\n")
}

// [[#כותרת|טקסט]] מצביע לכותרת באותו חלק, ו-[[נושא 4 - מיון טופולוגי/3 - הוכחת נכונות#כותרת|טקסט]]
// לחלק אחר. כל קישור מקבל את הכתובת של העמוד באתר ואת הכותרת כמו שהיא כתובה בו.
function fixLinks(text, topic, chapter) {
  return text.replace(/(!?)\[\[([^\]|#]*)(#[^\]|]+)?((?:\\?\|)[^\]]*)?\]\]/g, (all, embed, target, anchor, alias) => {
    if (embed) return all
    // בתוך טבלה כותבים [[...\|...]]: ה-\ נשאר צמוד לטקסט שלפני ה-|.
    const bar = alias?.startsWith("\\|") ? "\\|" : "|"
    const shown = alias ? alias.slice(bar.length) : undefined
    target = target.trim().replace(/\\$/, "")
    anchor = anchor?.slice(1).replace(/\\$/, "").trim()

    let page = chapter
    if (target) {
      const [folder, file] = target.includes("/") ? target.split("/") : [topic.folder, target]
      const other = topics.find((t) => t.folder === folder.trim())
      if (!other) {
        if (folders.some((f) => f.name === folder.trim())) pending.add(folder.trim())
        else problems.push(`${chapter.slug}: קישור לנושא שלא קיים בכספת, ${all}`)
        return shown ?? anchor ?? file
      }
      page = other.chapters.find((c) => c.file === file.trim())
      if (!page) {
        problems.push(`${chapter.slug}: קישור לחלק שלא קיים, ${all}`)
        return shown ?? anchor ?? file
      }
    }
    if (!anchor || (page.heading && normal(anchor) === normal(page.heading))) {
      if (page === chapter && !target) problems.push(`${chapter.slug}: קישור ריק, ${all}`)
      return `[[${page.slug}${bar}${shown ?? page.title}]]`
    }
    const heading = page.headings.get(normal(anchor))
    if (!heading) {
      // קישור שבור גם ב-Obsidian: נשאר רק הטקסט.
      problems.push(`${chapter.slug}: לא נמצאה הכותרת, ${all}`)
      return shown ?? anchor
    }
    const where = page === chapter ? "" : page.slug
    return `[[${where}#${heading}${bar}${shown ?? anchor}]]`
  })
}

// תמונות: ![[שם]] או ![](שם). מחפשים את הקובץ בכל הכספת לפי השם שלו.
let vaultFiles
function findInVault(name) {
  vaultFiles ??= readdirSync(vault, { recursive: true, withFileTypes: true })
    .filter((entry) => entry.isFile() && !/(^|\/)\.(obsidian|git|claude)(\/|$)/.test(entry.parentPath.slice(vault.length)))
    .map((entry) => join(entry.parentPath, entry.name))
  return vaultFiles.filter((path) => basename(path) === name)
}

function collectImages(text, topic, chapter) {
  const add = (all, file) => {
    const name = basename(decodeURI(file.trim()))
    const found = findInVault(name)
    if (found.length === 0) problems.push(`${chapter.slug}: תמונה חסרה, ${name}`)
    else if (found.length > 1) problems.push(`${chapter.slug}: כמה קבצים בשם ${name} בכספת`)
    else images.set(name, found[0])
    return all
  }
  return text
    .replace(/!\[\[([^\]|#]+)(\|[^\]]*)?\]\]/g, add)
    .replace(/!\[[^\]]*\]\((?!https?:)([^)\s]+)\)/g, add)
}

if (images.size) mkdirSync(join(content, "images"), { recursive: true })
for (const [name, path] of images) copyFileSync(path, join(content, "images", name))

// ההגדרות של Callout Studio (צבעים, אייקונים), שהתוסף שלו ל-Quartz קורא בבנייה.
const studio = join(vault, "callout-studio-quartz.md")
if (existsSync(studio)) copyFileSync(studio, join(content, "callout-studio-quartz.md"))
else problems.push("לא נמצא callout-studio-quartz.md בכספת: תיבות ההבלטה יוצגו בלי הצבעים והאייקונים")

const pages = topics.reduce((sum, t) => sum + t.chapters.length, 0)
console.log(`יובאו ${topics.length} נושאים: ${pages} עמודים, ${diagrams} ציורים, ${images.size} תמונות.`)
if (pending.size) {
  console.log(`\nקישורים לנושאים שעוד לא באתר נשארו טקסט (יהפכו לקישורים כשהנושאים ייכנסו ל-TOPICS):`)
  for (const name of [...pending].sort((a, b) => a.localeCompare(b, "he", { numeric: true }))) console.log(`  - ${name}`)
}
if (problems.length) {
  console.log(`\n${problems.length} דברים לבדוק:`)
  for (const p of problems) console.log(`  - ${p}`)
  process.exitCode = 1
}
