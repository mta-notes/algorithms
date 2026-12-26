```sketchbit
graph
  a -> b
  a -> d
  a -> c
  b -> d
  c -> d
  e -> d
  e -> f
  layout grid
    a  b  e
    c  d  f
  step : הלולאה הראשית מתחילה ב־$a$. הוא לבן, ולכן היא מפעילה VISIT(a), ו־$a$ נצבע באפור.
    style b, d, c, e, f opaque color white once
    style a opaque color neutral-500
    ring a color orange once
  step : עכשיו VISIT(a) עוברת על השכנים של $a$ לפי הסדר. הראשון הוא $b$, והוא לבן, ולכן קוראים ל־VISIT(b), ו־$b$ נצבע באפור.
    style d, c, e, f opaque color white once
    style b opaque color neutral-500
    style a -> b bold color green
    ring b color orange once
  step : השכן היחיד של $b$ הוא $d$, והוא לבן, ולכן VISIT(d), ו־$d$ נצבע באפור. שימו לב לעומק של הרקורסיה: הלולאה הראשית קראה ל־$a$, שקרא ברקורסיה ל־$b$, שקרא ברקורסיה ל־$d$. אני כבר נמצאת בעומק 4.
    style c, e, f opaque color white
    style a, b, d opaque color neutral-500 once
    style b -> d bold color green
    ring d color orange
  step : ל־$d$ אין שכנים, ולכן הוא נצבע בשחור.
    style d opaque color black
  step : והרקורסיה חוזרת ל־$b$.
    remove style a -> b, b -> d
    remove ring d
    style b -> d bold color green/40
    style a -> b bold color green
    ring b color orange
  step : גם ל־$b$ אין עוד שכנים, ולכן הוא נצבע בשחור.
    remove style a, b
    style a opaque color neutral-500
    style b opaque color black
  step : והרקורסיה חוזרת ל־$a$.
    remove style a -> b
    remove ring b
    style a -> b bold color green/40
    ring a color orange
  step : עכשיו $a$ ממשיך לשכן הבא שלו, $d$, ו־$d$ כבר שחור, ולכן לא נוגעים בו.
  step : השכן הבא של $a$ הוא $c$, והוא לבן, ולכן VISIT(c), ו־$c$ נצבע באפור.
    remove style c, e, f
    remove ring a
    style e, f opaque color white
    style c opaque color neutral-500
    style a -> c bold color green
    ring c color orange
  step : השכן היחיד של $c$ הוא $d$, אבל הוא שחור, ולכן לא נוגעים בו.
  step : אין ל־$c$ עוד שכנים, ולכן הוא נצבע בשחור.
    remove style a, c
    style a opaque color neutral-500
    style c opaque color black
  step : הרקורסיה חוזרת ל־$a$.
    remove style a -> c
    remove ring c
    style a -> c bold color green/40
    ring a color orange
  step : ל־$a$ אין עוד שכנים, ולכן גם הוא נצבע בשחור.
    remove style a
    style a opaque color black
  step : סיימנו עם $a$. חוזרים ללולאה הראשית. $b$ שחור, ולכן אין מה לעשות איתו.
    remove ring a
  step : גם $c$ שחור, ולכן אין מה לעשות איתו.
  step : וגם $d$ שחור, ולכן אין מה לעשות איתו.
  step : ואז הלולאה הראשית מגיעה ל־$e$, וסוף סוף נתקלנו שוב בקודקוד לבן: VISIT(e), ו־$e$ נצבע באפור.
    remove style e, f
    style f opaque color white
    style e opaque color neutral-500
    ring e color orange
  step : $e$ מסתכל על $d$, ו־$d$ שחור, ולכן לא נוגעים בו.
  step : אחר כך $e$ מסתכל על $f$, ו־$f$ לבן, ולכן VISIT(f), ו־$f$ נצבע באפור.
    remove style f
    remove ring e
    style e, f opaque color neutral-500 once
    style e -> f bold color green
    ring f color orange
  step : ל־$f$ אין שכנים, ולכן הוא נצבע בשחור.
    style f opaque color black
  step : והרקורסיה חוזרת ל־$e$.
    remove style e -> f
    remove ring f
    style e -> f bold color green/40
    ring e color orange
  step : אין ל־$e$ עוד שכנים, ולכן גם הוא נצבע בשחור.
    remove style e
    style e opaque color black
  step : הלולאה הראשית סיימה עם $e$ והיא עוברת ל־$f$.
    remove ring e
  step : קודקוד $f$ כבר שחור, ולכן הלולאה הראשית יוצאת מ־$f$, וזהו. היא נעצרת. אין יותר קודקודים שהיא לא עברה עליהם. נגמר האלגוריתם. כולם שחורים.
```
