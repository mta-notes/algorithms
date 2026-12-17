```sketcode
graph
  s -> a, b
  b -> t
  layout grid
    .  a  .
    s  .  t
    .  b  .
  step : $U=\lbrace a\rbrace$ (הקודקוד הצבוע). בשלב 1 מוצאים את $\delta(s,v)$ לכל $v$.
    style a opaque color amber
    note s left : $0$
    note a above : $1$
    note b below : $1$
    note t right : $2$
  step : בדיקות מקדימות: אין שני קודקודים של $U$ באותה רמה, אין קודקוד של $U$ ברמה מתקדמת יותר מזו של $t$, ואין ברמה של $t$ קודקוד של $U$ חוץ ממנו. ממשיכים.
    style a opaque color amber
    note s left : $0$
    note a above : $1$
    note b below : $1$
    note t right : $2$
    ring a color orange
  step : בונים את $H$. ברמה 1 יש קודקוד מ־$U$, $a$, ולכן מוחקים את כל האחרים ברמה, כלומר את $b$, ואת הקשתות שנוגעות בו.
    style a opaque color amber
    remove b
    note s left : $0$
    note a above : $1$
    note t right : $2$
  step : בין הקודקודים שנשארו משאירים רק קשתות בין רמות עוקבות. הקשת $s\to a$ נשארת.
    style a opaque color amber
    style s -> a bold color green
    note s left : $0$
    note a above : $1$
    note t right : $2$
  step : מוצאים את המק״בים ב־$H$. ל־$t$ אין שום קשת נכנסת, ולכן המרחק מ־$s$ ל־$t$ ב־$H$ הוא אינסוף.
    style a opaque color amber
    style s -> a bold color green
    style t opaque color red
    note s left : $0$
    note a above : $1$
    note t right : $\infty$
  step : האלגוריתם מחזיר ״לא קיים מסלול כנדרש״.
    style a opaque color amber
    style s -> a bold color green
    style t opaque color red
    note s left : $0$
    note a above : $1$
    note t right : $\infty$
```
