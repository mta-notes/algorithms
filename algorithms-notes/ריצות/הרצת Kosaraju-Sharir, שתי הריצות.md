```sketcode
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
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, c, d, e, f opaque color white
      style b opaque color neutral-500
      note b above : $[1,?]$
      layout grid
        a  b  e
        c  d  f
  step : $b$ רואה את $d$ הלבן: קשת עץ, ו־$d$ מאפיר.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, c, e, f opaque color white
      style b, d opaque color neutral-500
      style b -> d bold color green
      note b above : $[1,?]$
      note d below : $[2,?]$
      layout grid
        a  b  e
        c  d  f
  step : $d$ רואה את $c$ הלבן: עוד קשת עץ, ו־$c$ מאפיר.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, e, f opaque color white
      style b, c, d opaque color neutral-500
      style b -> d, d -> c bold color green
      note b above : $[1,?]$
      note c below : $[3,?]$
      note d below : $[2,?]$
      layout grid
        a  b  e
        c  d  f
  step : $c$ רואה את $b$ האפור, אב קדמון שלו: קשת חוזרת. $c$ משחיר ראשון.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, e, f opaque color white
      style b, d opaque color neutral-500
      style c opaque color black
      style d -> c bold color green/40
      style b -> d bold color green
      style c -> b dashed color red
      note b above : $[1,?]$
      note c below : $[3,4]$
      note d below : $[2,?]$
      layout grid
        a  b  e
        c  d  f
    array
      | c |
      highlight 0 .. 0
      title : רשימת הסיום
  step : חוזרים ל־$d$: אין לו עוד שכנים, הוא משחיר ונכנס לרשימה.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, e, f opaque color white
      style b opaque color neutral-500
      style c, d opaque color black
      style d -> c bold color green/40
      style b -> d bold color green/40
      style c -> b dashed color red
      note b above : $[1,?]$
      note c below : $[3,4]$
      note d below : $[2,5]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d |
      highlight 1 .. 1
      title : רשימת הסיום
  step : חוזרים ל־$b$: גם הוא משחיר ונכנס לרשימה.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, e, f opaque color white
      style b, c, d opaque color black
      style b -> d, d -> c bold color green/40
      style c -> b dashed color red
      note b above : $[1,6]$
      note c below : $[3,4]$
      note d below : $[2,5]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b |
      highlight 2 .. 2
      title : רשימת הסיום
  step : $c$ כבר שחור. הלולאה הראשית מתחילה מ־$e$, והוא מאפיר.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, f opaque color white
      style e opaque color neutral-500
      style b, c, d opaque color black
      style b -> d, d -> c bold color green/40
      style c -> b dashed color red
      note b above : $[1,6]$
      note c below : $[3,4]$
      note d below : $[2,5]$
      note e above : $[7,?]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b |
      title : רשימת הסיום
  step : $e$ רואה את $d$ השחור, שנמצא בעץ אחר: קשת חוצה.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, f opaque color white
      style e opaque color neutral-500
      style b, c, d opaque color black
      style b -> d, d -> c bold color green/40
      style c -> b dashed color red
      style e -> d dashed color purple
      note b above : $[1,6]$
      note c below : $[3,4]$
      note d below : $[2,5]$
      note e above : $[7,?]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b |
      title : רשימת הסיום
  step : $e$ רואה את $f$ הלבן, ו־$f$ מאפיר.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a opaque color white
      style e, f opaque color neutral-500
      style b, c, d opaque color black
      style b -> d, d -> c bold color green/40
      style e -> f bold color green
      style c -> b dashed color red
      style e -> d dashed color purple
      note b above : $[1,6]$
      note c below : $[3,4]$
      note d below : $[2,5]$
      note e above : $[7,?]$
      note f below : $[8,?]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b |
      title : רשימת הסיום
  step : $f$ רואה את $e$ האפור: קשת חוזרת. $f$ משחיר ונכנס לרשימה.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a opaque color white
      style b, c, d, f opaque color black
      style e opaque color neutral-500
      style b -> d, d -> c, e -> f bold color green/40
      style c -> b, f -> e dashed color red
      style e -> d dashed color purple
      note b above : $[1,6]$
      note c below : $[3,4]$
      note d below : $[2,5]$
      note e above : $[7,?]$
      note f below : $[8,9]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f |
      highlight 3 .. 3
      title : רשימת הסיום
  step : חוזרים ל־$e$: אין לו עוד שכנים, הוא משחיר ונכנס לרשימה.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a opaque color white
      style b, c, d, e, f opaque color black
      style b -> d, d -> c, e -> f bold color green/40
      style c -> b, f -> e dashed color red
      style e -> d dashed color purple
      note b above : $[1,6]$
      note c below : $[3,4]$
      note d below : $[2,5]$
      note e above : $[7,10]$
      note f below : $[8,9]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e |
      highlight 4 .. 4
      title : רשימת הסיום
  step : $d$ ו־$f$ כבר שחורים. הלולאה הראשית מתחילה מ־$a$.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style b, c, d, e, f opaque color black
      style a opaque color neutral-500
      style b -> d, d -> c, e -> f bold color green/40
      style c -> b, f -> e dashed color red
      style e -> d dashed color purple
      note a above : $[11,?]$
      note b above : $[1,6]$
      note c below : $[3,4]$
      note d below : $[2,5]$
      note e above : $[7,10]$
      note f below : $[8,9]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e |
      title : רשימת הסיום
  step : שני השכנים של $a$ שחורים: שתי קשתות חוצות, ו־$a$ משחיר אחרון.
    graph
      a -> b, c
      b -> d
      d -> c
      c -> b
      e -> d, f
      f -> e
      style a, b, c, d, e, f opaque color black
      style b -> d, d -> c, e -> f bold color green/40
      style c -> b, f -> e dashed color red
      style e -> d, a -> b, a -> c dashed color purple
      note a above : $[11,12]$
      note b above : $[1,6]$
      note c below : $[3,4]$
      note d below : $[2,5]$
      note e above : $[7,10]$
      note f below : $[8,9]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 5 .. 5
      title : רשימת הסיום
  step : בונים את $G^T$: כל קשת מתהפכת.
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
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style b, c, d, e, f opaque color white
      style a opaque color black
      note a above : $[1,2]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 5 .. 5
      title : רשימת הסיום
  step : הבא ברשימה הוא $e$: הוא לבן, ולכן מתחיל ממנו עץ חדש.
    graph
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style b, c, d, f opaque color white
      style e opaque color neutral-500
      style a opaque color black
      note a above : $[1,2]$
      note e above : $[3,?]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 4 .. 4
      title : רשימת הסיום
  step : $e$ רואה את $f$ הלבן, ו־$f$ מאפיר.
    graph
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style b, c, d opaque color white
      style e, f opaque color neutral-500
      style a opaque color black
      style e -> f bold color green
      note a above : $[1,2]$
      note e above : $[3,?]$
      note f below : $[4,?]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 4 .. 4
      title : רשימת הסיום
  step : $f$ רואה את $e$ האפור: קשת חוזרת. $f$ ו־$e$ משחירים, והעץ השני הוא $\lbrace e,f \rbrace$.
    graph
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style b, c, d opaque color white
      style a opaque color black
      style e, f opaque color neutral-500
      style e -> f bold color green
      style f -> e dashed color red
      then
      style f opaque color black
      style e -> f bold color green/40
      then
      style e opaque color black
      note a above : $[1,2]$
      note e above : $[3,6]$
      note f below : $[4,5]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 4 .. 4
      title : רשימת הסיום
  step : $f$ כבר שחור. הבא ברשימה הוא $b$, ומתחיל עץ שלישי.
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
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style d opaque color white
      style b, c opaque color neutral-500
      style a, e, f opaque color black
      style e -> f bold color green/40
      style b -> c bold color green
      style f -> e dashed color red
      style b -> a dashed color purple
      note a above : $[1,2]$
      note b above : $[7,?]$
      note c below : $[8,?]$
      note e above : $[3,6]$
      note f below : $[4,5]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 2 .. 2
      title : רשימת הסיום
  step : גם $c$ רואה את $a$ (קשת חוצה), ואחריו את $d$ הלבן.
    graph
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style b, c, d opaque color neutral-500
      style a, e, f opaque color black
      style e -> f bold color green/40
      style b -> c, c -> d bold color green
      style f -> e dashed color red
      style b -> a, c -> a dashed color purple
      note a above : $[1,2]$
      note b above : $[7,?]$
      note c below : $[8,?]$
      note d below : $[9,?]$
      note e above : $[3,6]$
      note f below : $[4,5]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 2 .. 2
      title : רשימת הסיום
  step : $d$ רואה את $b$ האפור (קשת חוזרת) ואת $e$ השחור (קשת חוצה).
    graph
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style b, c, d opaque color neutral-500
      style a, e, f opaque color black
      style e -> f bold color green/40
      style b -> c, c -> d bold color green
      style f -> e, d -> b dashed color red
      style b -> a, c -> a, d -> e dashed color purple
      note a above : $[1,2]$
      note b above : $[7,?]$
      note c below : $[8,?]$
      note d below : $[9,?]$
      note e above : $[3,6]$
      note f below : $[4,5]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 2 .. 2
      title : רשימת הסיום
  step : $d$, $c$ ו־$b$ משחירים. העץ השלישי הוא $\lbrace b,c,d \rbrace$, והריצה נגמרה.
    graph
      b -> a
      c -> a
      d -> b
      c -> d
      b -> c
      d -> e
      f -> e
      e -> f
      style b, c opaque color neutral-500
      style a, d, e, f opaque color black
      style e -> f, c -> d bold color green/40
      style b -> c bold color green
      style f -> e, d -> b dashed color red
      style b -> a, c -> a, d -> e dashed color purple
      then
      style c opaque color black
      style b -> c bold color green/40
      then
      style b opaque color black
      note a above : $[1,2]$
      note b above : $[7,12]$
      note c below : $[8,11]$
      note d below : $[9,10]$
      note e above : $[3,6]$
      note f below : $[4,5]$
      layout grid
        a  b  e
        c  d  f
    array
      | c | d | b | f | e | a |
      highlight 2 .. 2
      title : רשימת הסיום
```
