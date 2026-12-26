```sketchbit
graph
  a -> b
  a -> d
  a -> c
  b -> d
  c -> d
  e -> d
  e -> f
  f -> e
  layout grid
    a  b  e
    c  d  f
  step : הלולאה הראשית מתחילה ב־$a$. הוא לבן, ולכן הוא מאפיר, וזמן הגילוי שלו הוא 1.
    style b, c, d, e, f opaque color white once
    style a opaque color neutral-500
    note a above : $[1,?]$
    note f below color red/0 : $[10,11]$
  step : $a$ גילה את $b$, שהיה לבן, ולכן זו קשת עץ.
    style d, c, e, f opaque color white once
    style b opaque color neutral-500
    style a -> b bold color green
    note b above : $[2,?]$
  step : $b$ גילה את $d$, וגם זו קשת עץ.
    style c, e, f opaque color white
    style a, b, d opaque color neutral-500 once
    style a -> b, b -> d bold color green once
    note d below : $[3,?]$
  step : $d$ השחיר, והרקורסיה חזרה ל־$b$.
    style d opaque color black
    style b -> d bold color green/40
    note d below : $[3,4]$
  step : ל־$b$ אין עוד שכנים, אז גם הוא השחיר, וחזרנו ל־$a$.
    remove style a, b
    remove style a -> b
    style a opaque color neutral-500
    style b opaque color black
    style a -> b bold color green/40
    note b above : $[2,5]$
  step : $a$ מסתכל על $d$, והוא שחור. $d$ הוא נכד של $a$ בעץ, ולכן זו קשת קדמית.
    style a -> d dashed color blue
  step : אחר כך $a$ רואה את $c$, שהוא לבן: קשת עץ.
    remove style c, e, f
    style e, f opaque color white
    style c opaque color neutral-500
    style a -> c bold color green
    note c below : $[6,?]$
  step : $c$ רואה את $d$, והוא שחור. $d$ הוא לא צאצא של $c$, אלא דוד שלו, ולכן זו קשת חוצה.
    style c -> d dashed color purple
  step : $c$ משחיר, והרקורסיה חוזרת ל־$a$.
    remove style a, c
    remove style a -> c
    style a opaque color neutral-500 once
    style c opaque color black
    style a -> c bold color green/40
    note c below : $[6,7]$
  step : $a$ משחיר. הלולאה הראשית מדלגת על $b$, $c$ ו־$d$, כי הם כבר שחורים.
    style a, b, c, d opaque color black once
    note a above : $[1,8]$
  step : הלולאה הראשית מגיעה ל־$e$, והוא מאפיר.
    remove style e, f
    style f opaque color white
    style e opaque color neutral-500
    style a opaque color black
    note e above : $[9,?]$
  step : $e$ רואה את $d$, שחור ובעץ אחר: קשת חוצה.
    style e -> d dashed color purple
  step : $e$ רואה את $f$, שהוא לבן: קשת עץ.
    remove style f
    style f opaque color neutral-500
    style e -> f bold color green
    note f below : $[10,?]$
  step : $f$ מאפיר ורואה את $e$, שעדיין אפור: קשת חוזרת.
    style f -> e dashed color red
  step : $f$ משחיר.
    remove style e, f
    style e opaque color neutral-500 once
    style f opaque color black
    note f below : $[10,11]$
  step : $e$ משחיר. $f$ כבר שחור, ולכן האלגוריתם עוצר.
    remove style e -> f
    style e opaque color black
    style e -> f bold color green/40
    note e above : $[9,12]$
```
