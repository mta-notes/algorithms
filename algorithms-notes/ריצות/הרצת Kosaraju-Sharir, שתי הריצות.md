```sketchbit
row
  step : הריצה הראשונה, על $G$. כל הקודקודים עוד לבנים.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, b, c, d, e, f opaque color white
      layout grid
        a  b  e
        c  d  f
  step : הלולאה הראשית מתחילה ב־$b$: הוא לבן, ולכן הוא מאפיר.
    graph
      remove style a, b, c, d, e, f
      style a, c, d, e, f opaque color white
      style b opaque color neutral-500
      note b above : $[1,?]$
  step : $b$ רואה את $d$ הלבן: קשת עץ, ו־$d$ מאפיר.
    graph
      remove style a, c, d, e, f
      style a, c, e, f opaque color white
      style d opaque color neutral-500
      style b -> d bold color green
      note d below : $[2,?]$
  step : $d$ רואה את $c$ הלבן: עוד קשת עץ, ו־$c$ מאפיר.
    graph
      remove style a, c, e, f
      style a, e, f opaque color white
      style c opaque color neutral-500
      style d -> c bold color green
      note c below : $[3,?]$
  step : $c$ רואה את $b$ האפור, אב קדמון שלו: קשת חוזרת. $c$ משחיר ראשון.
    graph
      remove style b, c, d
      remove style b -> d, d -> c
      style b, d opaque color neutral-500
      style c opaque color black
      style d -> c bold color green/40
      style b -> d bold color green
      style c -> b dashed color red
      note c below : $[3,4]$
    array
      | c |
      highlight 0 .. 0
      title : רשימת הסיום
  step : חוזרים ל־$d$: אין לו עוד שכנים, הוא משחיר ונכנס לרשימה.
    graph
      remove style b, d
      style b opaque color neutral-500
      style d opaque color black
      style b -> d bold color green/40
      note d below : $[2,5]$
    array
      | c | d |
      remove highlight 0 .. 0
      highlight 1 .. 1
  step : חוזרים ל־$b$: גם הוא משחיר ונכנס לרשימה.
    graph
      remove style b
      style b opaque color black
      style b -> d bold color green/40
      note b above : $[1,6]$
    array
      | c | d | b |
      remove highlight 1 .. 1
      highlight 2 .. 2
  step : $c$ כבר שחור. הלולאה הראשית מתחילה מ־$e$, והוא מאפיר.
    graph
      remove style a, e, f
      style a, f opaque color white
      style e opaque color neutral-500
      note e above : $[7,?]$
    array
      remove highlight 2 .. 2
  step : $e$ רואה את $d$ השחור, שנמצא בעץ אחר: קשת חוצה.
    graph
      style e -> d dashed color purple
  step : $e$ רואה את $f$ הלבן, ו־$f$ מאפיר.
    graph
      remove style a, f
      style a opaque color white
      style f opaque color neutral-500
      style e -> f bold color green
      note f below : $[8,?]$
  step : $f$ רואה את $e$ האפור: קשת חוזרת. $f$ משחיר ונכנס לרשימה.
    graph
      remove style e, f
      remove style e -> f
      style f opaque color black
      style e opaque color neutral-500
      style e -> f bold color green/40
      style f -> e dashed color red
      note f below : $[8,9]$
    array
      | c | d | b | f |
      highlight 3 .. 3
  step : חוזרים ל־$e$: אין לו עוד שכנים, הוא משחיר ונכנס לרשימה.
    graph
      remove style e
      style e opaque color black
      note e above : $[7,10]$
    array
      | c | d | b | f | e |
      remove highlight 3 .. 3
      highlight 4 .. 4
  step : $d$ ו־$f$ כבר שחורים. הלולאה הראשית מתחילה מ־$a$.
    graph
      style a opaque color neutral-500
      note a above : $[11,?]$
    array
      remove highlight 4 .. 4
  step : שני השכנים של $a$ שחורים: שתי קשתות חוצות, ו־$a$ משחיר אחרון.
    graph
      remove style a
      style a opaque color black
      style a -> b, a -> c dashed color purple
      note a above : $[11,12]$
    array
      | c | d | b | f | e | a |
      highlight 5 .. 5
  step : בונים את $G^T$: כל קשת מתהפכת.
    remove graph
    remove array
    graph
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style a, b, c, d, e, f opaque color white
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      title : רשימת הסיום
  step : הריצה השנייה מתחילה מסוף הרשימה, ב־$a$. אין ממנו קשתות, ולכן העץ הראשון הוא $\lbrace a \rbrace$.
    graph
      remove style a, b, c, d, e, f
      style b, c, d, e, f opaque color white
      style a opaque color black
      note a above : $[1,2]$
    array
      highlight 5 .. 5
  step : הבא ברשימה הוא $e$: הוא לבן, ולכן מתחיל ממנו עץ חדש.
    graph
      remove style b, c, d, e, f
      style b, c, d, f opaque color white
      style e opaque color neutral-500
      note e above : $[3,?]$
    array
      remove highlight 5 .. 5
      highlight 4 .. 4
  step : $e$ רואה את $f$ הלבן, ו־$f$ מאפיר.
    graph
      remove style b, c, d, f
      style b, c, d opaque color white
      style f opaque color neutral-500
      style e -> f bold color green
      note f below : $[4,?]$
  step : $f$ רואה את $e$ האפור: קשת חוזרת. $f$ ו־$e$ משחירים, והעץ השני הוא $\lbrace e,f \rbrace$.
    graph
      then
      then
      style f -> e dashed color red
      style f opaque color black
      style e -> f bold color green/40
      style e opaque color black
      note e above : $[3,6]$
      note f below : $[4,5]$
  step : $f$ כבר שחור. הבא ברשימה הוא $b$, ומתחיל עץ שלישי.
    remove graph
    remove array
    graph
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style c, d opaque color white
      style b opaque color neutral-500
      style a, e, f opaque color black
      style e -> f bold color green/40
      style f -> e dashed color red
      note a above : $[1,2]$
      note b above : $[7,?]$
      note e above : $[3,6]$
      note f below : $[4,5]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 2 .. 2
      title : רשימת הסיום
  step : $b$ רואה את $a$ השחור (קשת חוצה), ואחריו את $c$ הלבן.
    graph
      remove style c, d
      style d opaque color white
      style c opaque color neutral-500
      style b -> c bold color green
      style b -> a dashed color purple
      note c below : $[8,?]$
  step : גם $c$ רואה את $a$ (קשת חוצה), ואחריו את $d$ הלבן.
    graph
      remove style d
      style d opaque color neutral-500
      style c -> d bold color green
      style c -> a dashed color purple
      note d below : $[9,?]$
  step : $d$ רואה את $b$ האפור (קשת חוזרת) ואת $e$ השחור (קשת חוצה).
    graph
      style d -> b dashed color red
      style d -> e dashed color purple
  step : $d$, $c$ ו־$b$ משחירים. העץ השלישי הוא $\lbrace b,c,d \rbrace$, והריצה נגמרה.
    graph
      then
      then
      remove style b, c, d
      remove style b -> c, c -> d
      style b, c opaque color neutral-500
      style d opaque color black
      style c -> d bold color green/40
      style b -> c bold color green
      style c opaque color black
      style b -> c bold color green/40
      style b opaque color black
      note b above : $[7,12]$
      note c below : $[8,11]$
      note d below : $[9,10]$
```
