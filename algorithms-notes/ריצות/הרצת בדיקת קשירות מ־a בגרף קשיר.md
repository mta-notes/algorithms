```sketcode
graph
  a -- b, c
  b -- d
  c -- d
  e -- d
  layout grid
    a  b  e
    c  d  .
  step : $a$ מאפיר ומגלה את $b$: קשת עץ $a \to b$.
    remove a -- b
    a -> b
    style c, d, e opaque color white
    style a, b opaque color neutral-500
    style a -> b bold color green
  step : השכן הראשון של $b$ הוא $a$, ו־$a$ כבר אפור, ולכן $b$ מגלה את $d$.
    remove b -- d
    b -> d
    style c, e opaque color white
    style a, b, d opaque color neutral-500
    style a -> b, b -> d bold color green
  step : $d$ רואה את $b$, שהוא כבר אפור, ולכן מגלה את $c$.
    remove c -- d
    d -> c
    style e opaque color white
    style a, b, c, d opaque color neutral-500
    style a -> b, b -> d, d -> c bold color green
  step : שני השכנים של $c$, שהם $a$ ו־$d$, כבר אפורים, ולכן $c$ משחיר.
    style e opaque color white
    style a, b, d opaque color neutral-500
    style c opaque color black
    style a -> b, b -> d, d -> c bold color green
  step : הרקורסיה חוזרת ל־$d$, שמגלה את $e$.
    remove e -- d
    d -> e
    style a, b, d, e opaque color neutral-500
    style c opaque color black
    style d -> c bold color green/40
    style a -> b, b -> d, d -> e bold color green
  step : השכן היחיד של $e$, שהוא $d$, אפור, ולכן $e$ משחיר מיד.
    style a, b, d opaque color neutral-500
    style c, e opaque color black
    style d -> c bold color green/40
    style a -> b, b -> d, d -> e bold color green
  step : אחר כך משחירים $d$, $b$ ו־$a$ (השכן האחרון של $a$, שהוא $c$, כבר שחור). העץ מכיל את כל חמשת הקודקודים.
    style a, b, c, d, e opaque color black
    style a -> b, b -> d, d -> c, d -> e bold color green/40
```
