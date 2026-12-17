```sketcode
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
    style b, d, c, e, f opaque color white
    style a opaque color neutral-500
    ring a color orange
  step : עכשיו VISIT(a) עוברת על השכנים של $a$ לפי הסדר. הראשון הוא $b$, והוא לבן, ולכן קוראים ל־VISIT(b), ו־$b$ נצבע באפור.
    style d, c, e, f opaque color white
    style a, b opaque color neutral-500
    style a -> b bold color green
    ring b color orange
  step : השכן היחיד של $b$ הוא $d$, והוא לבן, ולכן VISIT(d), ו־$d$ נצבע באפור. שימו לב לעומק של הרקורסיה: הלולאה הראשית קראה ל־$a$, שקרא ברקורסיה ל־$b$, שקרא ברקורסיה ל־$d$. אני כבר נמצאת בעומק 4.
    style c, e, f opaque color white
    style a, b, d opaque color neutral-500
    style a -> b, b -> d bold color green
    ring d color orange
  step : ל־$d$ אין שכנים, ולכן הוא נצבע בשחור.
    style c, e, f opaque color white
    style a, b opaque color neutral-500
    style d opaque color black
    style a -> b, b -> d bold color green
    ring d color orange
  step : והרקורסיה חוזרת ל־$b$.
    style c, e, f opaque color white
    style a, b opaque color neutral-500
    style d opaque color black
    style b -> d bold color green/40
    style a -> b bold color green
    ring b color orange
  step : גם ל־$b$ אין עוד שכנים, ולכן הוא נצבע בשחור.
    style c, e, f opaque color white
    style a opaque color neutral-500
    style b, d opaque color black
    style b -> d bold color green/40
    style a -> b bold color green
    ring b color orange
  step : והרקורסיה חוזרת ל־$a$.
    style c, e, f opaque color white
    style a opaque color neutral-500
    style b, d opaque color black
    style a -> b, b -> d bold color green/40
    ring a color orange
  step : עכשיו $a$ ממשיך לשכן הבא שלו, $d$, ו־$d$ כבר שחור, ולכן לא נוגעים בו.
    style c, e, f opaque color white
    style a opaque color neutral-500
    style b, d opaque color black
    style a -> b, b -> d bold color green/40
    ring a color orange
  step : השכן הבא של $a$ הוא $c$, והוא לבן, ולכן VISIT(c), ו־$c$ נצבע באפור.
    style e, f opaque color white
    style a, c opaque color neutral-500
    style b, d opaque color black
    style a -> b, b -> d bold color green/40
    style a -> c bold color green
    ring c color orange
  step : השכן היחיד של $c$ הוא $d$, אבל הוא שחור, ולכן לא נוגעים בו.
    style e, f opaque color white
    style a, c opaque color neutral-500
    style b, d opaque color black
    style a -> b, b -> d bold color green/40
    style a -> c bold color green
    ring c color orange
  step : אין ל־$c$ עוד שכנים, ולכן הוא נצבע בשחור.
    style e, f opaque color white
    style a opaque color neutral-500
    style b, d, c opaque color black
    style a -> b, b -> d bold color green/40
    style a -> c bold color green
    ring c color orange
  step : הרקורסיה חוזרת ל־$a$.
    style e, f opaque color white
    style a opaque color neutral-500
    style b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    ring a color orange
  step : ל־$a$ אין עוד שכנים, ולכן גם הוא נצבע בשחור.
    style e, f opaque color white
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    ring a color orange
  step : סיימנו עם $a$. חוזרים ללולאה הראשית. $b$ שחור, ולכן אין מה לעשות איתו.
    style e, f opaque color white
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
  step : גם $c$ שחור, ולכן אין מה לעשות איתו.
    style e, f opaque color white
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
  step : וגם $d$ שחור, ולכן אין מה לעשות איתו.
    style e, f opaque color white
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
  step : ואז הלולאה הראשית מגיעה ל־$e$, וסוף סוף נתקלנו שוב בקודקוד לבן: VISIT(e), ו־$e$ נצבע באפור.
    style f opaque color white
    style e opaque color neutral-500
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    ring e color orange
  step : $e$ מסתכל על $d$, ו־$d$ שחור, ולכן לא נוגעים בו.
    style f opaque color white
    style e opaque color neutral-500
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    ring e color orange
  step : אחר כך $e$ מסתכל על $f$, ו־$f$ לבן, ולכן VISIT(f), ו־$f$ נצבע באפור.
    style e, f opaque color neutral-500
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    style e -> f bold color green
    ring f color orange
  step : ל־$f$ אין שכנים, ולכן הוא נצבע בשחור.
    style e opaque color neutral-500
    style a, b, d, c, f opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    style e -> f bold color green
    ring f color orange
  step : והרקורסיה חוזרת ל־$e$.
    style e opaque color neutral-500
    style a, b, d, c, f opaque color black
    style a -> b, b -> d, a -> c, e -> f bold color green/40
    ring e color orange
  step : אין ל־$e$ עוד שכנים, ולכן גם הוא נצבע בשחור.
    style a, b, d, c, e, f opaque color black
    style a -> b, b -> d, a -> c, e -> f bold color green/40
    ring e color orange
  step : הלולאה הראשית סיימה עם $e$ והיא עוברת ל־$f$.
    style a, b, d, c, e, f opaque color black
    style a -> b, b -> d, a -> c, e -> f bold color green/40
  step : קודקוד $f$ כבר שחור, ולכן הלולאה הראשית יוצאת מ־$f$, וזהו. היא נעצרת. אין יותר קודקודים שהיא לא עברה עליהם. נגמר האלגוריתם. כולם שחורים.
    style a, b, d, c, e, f opaque color black
    style a -> b, b -> d, a -> c, e -> f bold color green/40
```
