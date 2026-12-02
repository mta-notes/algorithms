// הגדרות הקורס: הקובץ היחיד שחובה לערוך בקורס חדש. כל השאר (עיצוב, רכיבים,
// פריסה) מגיע מריפו הבסיס, mta-notes/quartz-hebrew, שנמשך ל-.theme/ בכל בנייה.

import { existsSync, readFileSync } from "node:fs"
import { join } from "node:path"
import { createSite } from "./theme/site"

const repository = "mta-notes/algorithms"

const site = await createSite({
  name: "אלגוריתמים",
  repository,
  baseUrl: "mta-notes.github.io/algorithms",
  // גרף של צמתים וקשתות, על תכלת.
  icon: "network",
  color: "#0e7490",

  hero: {
    eyebrow: "תמלול ההקלטות, עדיין בכתיבה",
    title: "אלגוריתמים,",
    titleAccent: "צעד אחרי צעד.",
    lead: "ממושג האלגוריתם ורדוקציה, דרך ייצוג מספרים ומושגים מתורת הגרפים, ועד מיון טופולוגי ומעגל אוילר. כל ההגדרות, ההוכחות והדוגמאות מההרצאות, עם ציור לכל גרף.",
    primary: { text: "להתחיל לקרוא" },
    secondary: { text: "הקוד ב-GitHub", href: `https://github.com/${repository}`, icon: "github" },
  },
})

// הסגנונות של ציורי Sketcode. scripts/import-notes.mjs מצייר אותם בלי <style> בכל SVG, וכותב
// את הסגנונות פעם אחת ל-content/sketcode.css. כ-CSS של תוסף, Quartz כותב אותו לקובץ אחד,
// static/resource-style-<hash>.css, שכל עמוד טוען, גם בתצוגה המקדימה של קישור ובמעבר בין
// עמודים. השם משתנה עם התוכן, כך שדפדפן לא נשאר עם הסגנונות של גרסה קודמת של Sketcode.
// ignorePatterns: את content/sketcode.css עצמו לא מעתיקים לאתר.
site.config.configuration.ignorePatterns.push("sketcode.css")
site.config.plugins.transformers.push({
  name: "SketcodeStylesheet",
  externalResources(ctx) {
    const file = join(ctx.argv.directory, "sketcode.css")
    // בתוכן מייבוא ישן אין את הקובץ, וכל SVG מביא <style> משלו.
    if (!existsSync(file)) return {}
    return { css: [{ content: readFileSync(file, "utf8"), inline: true }] }
  },
})

export default site.config
export const layout = site.layout
