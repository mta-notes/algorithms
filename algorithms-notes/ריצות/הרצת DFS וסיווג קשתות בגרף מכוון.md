```sketcode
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
    style b, c, d, e, f opaque color white
    style a opaque color neutral-500
    note a above : $[1,?]$
    note f below color red/0 : $[10,11]$
  step : $a$ גילה את $b$, שהיה לבן, ולכן זו קשת עץ.
    style d, c, e, f opaque color white
    style a, b opaque color neutral-500
    style a -> b bold color green
    note a above : $[1,?]$
    note b above : $[2,?]$
    note f below color red/0 : $[10,11]$
  step : $b$ גילה את $d$, וגם זו קשת עץ.
    style c, e, f opaque color white
    style a, b, d opaque color neutral-500
    style a -> b, b -> d bold color green
    note a above : $[1,?]$
    note b above : $[2,?]$
    note d below : $[3,?]$
    note f below color red/0 : $[10,11]$
  step : $d$ השחיר, והרקורסיה חזרה ל־$b$.
    style c, e, f opaque color white
    style a, b opaque color neutral-500
    style d opaque color black
    style b -> d bold color green/40
    style a -> b bold color green
    note a above : $[1,?]$
    note b above : $[2,?]$
    note d below : $[3,4]$
    note f below color red/0 : $[10,11]$
  step : ל־$b$ אין עוד שכנים, אז גם הוא השחיר, וחזרנו ל־$a$.
    style c, e, f opaque color white
    style a opaque color neutral-500
    style b, d opaque color black
    style a -> b, b -> d bold color green/40
    note a above : $[1,?]$
    note b above : $[2,5]$
    note d below : $[3,4]$
    note f below color red/0 : $[10,11]$
  step : $a$ מסתכל על $d$, והוא שחור. $d$ הוא נכד של $a$ בעץ, ולכן זו קשת קדמית.
    style c, e, f opaque color white
    style a opaque color neutral-500
    style b, d opaque color black
    style a -> b, b -> d bold color green/40
    style a -> d dashed color blue
    note a above : $[1,?]$
    note b above : $[2,5]$
    note d below : $[3,4]$
    note f below color red/0 : $[10,11]$
  step : אחר כך $a$ רואה את $c$, שהוא לבן: קשת עץ.
    style e, f opaque color white
    style a, c opaque color neutral-500
    style b, d opaque color black
    style a -> b, b -> d bold color green/40
    style a -> c bold color green
    style a -> d dashed color blue
    note a above : $[1,?]$
    note b above : $[2,5]$
    note c below : $[6,?]$
    note d below : $[3,4]$
    note f below color red/0 : $[10,11]$
  step : $c$ רואה את $d$, והוא שחור. $d$ הוא לא צאצא של $c$, אלא דוד שלו, ולכן זו קשת חוצה.
    style e, f opaque color white
    style a, c opaque color neutral-500
    style b, d opaque color black
    style a -> b, b -> d bold color green/40
    style a -> c bold color green
    style a -> d dashed color blue
    style c -> d dashed color purple
    note a above : $[1,?]$
    note b above : $[2,5]$
    note c below : $[6,?]$
    note d below : $[3,4]$
    note f below color red/0 : $[10,11]$
  step : $c$ משחיר, והרקורסיה חוזרת ל־$a$.
    style e, f opaque color white
    style a opaque color neutral-500
    style b, c, d opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    style a -> d dashed color blue
    style c -> d dashed color purple
    note a above : $[1,?]$
    note b above : $[2,5]$
    note c below : $[6,7]$
    note d below : $[3,4]$
    note f below color red/0 : $[10,11]$
  step : $a$ משחיר. הלולאה הראשית מדלגת על $b$, $c$ ו־$d$, כי הם כבר שחורים.
    style e, f opaque color white
    style a, b, c, d opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    style a -> d dashed color blue
    style c -> d dashed color purple
    note a above : $[1,8]$
    note b above : $[2,5]$
    note c below : $[6,7]$
    note d below : $[3,4]$
    note f below color red/0 : $[10,11]$
  step : הלולאה הראשית מגיעה ל־$e$, והוא מאפיר.
    style f opaque color white
    style e opaque color neutral-500
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    style a -> d dashed color blue
    style c -> d dashed color purple
    note a above : $[1,8]$
    note b above : $[2,5]$
    note c below : $[6,7]$
    note d below : $[3,4]$
    note e above : $[9,?]$
    note f below color red/0 : $[10,11]$
  step : $e$ רואה את $d$, שחור ובעץ אחר: קשת חוצה.
    style f opaque color white
    style e opaque color neutral-500
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    style a -> d dashed color blue
    style c -> d, e -> d dashed color purple
    note a above : $[1,8]$
    note b above : $[2,5]$
    note c below : $[6,7]$
    note d below : $[3,4]$
    note e above : $[9,?]$
    note f below color red/0 : $[10,11]$
  step : $e$ רואה את $f$, שהוא לבן: קשת עץ.
    style e, f opaque color neutral-500
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    style e -> f bold color green
    style a -> d dashed color blue
    style c -> d, e -> d dashed color purple
    note a above : $[1,8]$
    note b above : $[2,5]$
    note c below : $[6,7]$
    note d below : $[3,4]$
    note e above : $[9,?]$
    note f below : $[10,?]$
  step : $f$ מאפיר ורואה את $e$, שעדיין אפור: קשת חוזרת.
    style e, f opaque color neutral-500
    style a, b, d, c opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    style e -> f bold color green
    style a -> d dashed color blue
    style c -> d, e -> d dashed color purple
    style f -> e dashed color red
    note a above : $[1,8]$
    note b above : $[2,5]$
    note c below : $[6,7]$
    note d below : $[3,4]$
    note e above : $[9,?]$
    note f below : $[10,?]$
  step : $f$ משחיר.
    style e opaque color neutral-500
    style a, b, c, d, f opaque color black
    style a -> b, b -> d, a -> c bold color green/40
    style e -> f bold color green
    style a -> d dashed color blue
    style c -> d, e -> d dashed color purple
    style f -> e dashed color red
    note a above : $[1,8]$
    note b above : $[2,5]$
    note c below : $[6,7]$
    note d below : $[3,4]$
    note e above : $[9,?]$
    note f below : $[10,11]$
  step : $e$ משחיר. $f$ כבר שחור, ולכן האלגוריתם עוצר.
    style a, b, c, d, e, f opaque color black
    style a -> b, b -> d, a -> c, e -> f bold color green/40
    style a -> d dashed color blue
    style c -> d, e -> d dashed color purple
    style f -> e dashed color red
    note a above : $[1,8]$
    note b above : $[2,5]$
    note c below : $[6,7]$
    note d below : $[3,4]$
    note e above : $[9,12]$
    note f below : $[10,11]$
```
