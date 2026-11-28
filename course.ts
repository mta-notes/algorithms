// הגדרות הקורס: הקובץ היחיד שחובה לערוך בקורס חדש. כל השאר (עיצוב, רכיבים,
// פריסה) מגיע מריפו הבסיס, mta-notes/quartz-hebrew, שנמשך ל-.theme/ בכל בנייה.

import { createSite } from "./theme/site"

const repository = "mta-notes/algorithms"

const site = await createSite({
  name: "אלגוריתמים",
  repository,
  baseUrl: "mta-notes.github.io/algorithms",
  // גרף של צמתים וקשתות, על כתום.
  icon: "network",
  color: "#c2410c",

  hero: {
    eyebrow: "ספר הקורס, מתוך ההרצאות והמצגות",
    title: "אלגוריתמים,",
    titleAccent: "צעד אחרי צעד.",
    lead: "ממושג האלגוריתם ורדוקציה, דרך ייצוג מספרים ומושגים מתורת הגרפים, ועד מיון טופולוגי ומעגל אוילר. כל ההגדרות, ההוכחות והדוגמאות מההרצאות, עם ציור לכל גרף.",
    primary: { text: "להתחיל לקרוא" },
    secondary: { text: "הקוד ב-GitHub", href: `https://github.com/${repository}`, icon: "github" },
  },
})

export default site.config
export const layout = site.layout
