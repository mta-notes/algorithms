```sketchbit
row
  align start
  step : $a$ הוא הראשון שהתגלה, בזמן 1.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,?]$
      note f below color red/0 : $[10,11]$
      style b, c, d, e, f opaque color white
      style a opaque color neutral-500
      layout grid
        a  b  e
        c  d  f
    column
      array A1
        | a |   |   |   |   |   |
        highlight 0 color orange
        title : רשימת גילוי
      array A2
        |   |   |   |   |   |   |
        title : רשימת סיום
  step : אחריו $b$ התגלה בזמן 2.
    graph
      remove style b, c, d, e, f
      note b above : $[2,?]$
      style c, d, e, f opaque color white
      style b opaque color neutral-500
      style a -> b bold color green
    A1
      | a | b |   |   |   |   |
      remove highlight 0
      highlight 1 color orange
  step : ו־$d$ התגלה בזמן 3.
    graph
      remove style c, d, e, f
      note d below : $[3,?]$
      style c, e, f opaque color white
      style d opaque color neutral-500
      style b -> d bold color green
    A1
      | a | b | d |   |   |   |
      remove highlight 1
      highlight 2 color orange
  step : ל־$d$ לא היו שכנים, ולכן הוא הושחר בזמן 4.
    graph
      remove style a, b, d
      note d below : $[3,4]$
      style a, b opaque color neutral-500
      style d opaque color black
    A1
      remove highlight 2
    A2
      | d |   |   |   |   |   |
      highlight 0 color orange
  step : הרקורסיה חזרה ל־$b$, והוא הושחר בזמן 5.
    graph
      remove style a, b
      remove style a -> b, b -> d
      note b above : $[2,5]$
      style a opaque color neutral-500
      style b opaque color black
      style b -> d bold color green/40
      style a -> b bold color green
    A2
      | d | b |   |   |   |   |
      remove highlight 0
      highlight 1 color orange
  step : אחר כך חזרנו ל־$a$, ו־$a$ גילה את $c$, כלומר $c$ התגלה בזמן 6.\n(שימו לב: הביקור חזרה ב־$a$ לא גרם לשעון לתקתק. אנחנו מזיזים את האינדקסים של השעון רק כשהופכים קודקוד לאפור או שהופכים קודקוד לשחור!)
    remove column
    graph
      then
      remove style a -> b
      style a -> b bold color green/40
      note c below : $[6,?]$
      style c opaque color neutral-500
      style a -> c bold color green
    then
    column
      array A1
        | a | b | d | c |   |   |
        highlight 3 color orange
        title : רשימת גילוי
      array A2
        | d | b |   |   |   |   |
        title : רשימת סיום
  step : ל־$c$ לא היו שכנים לבנים, ולכן הוא הושחר בזמן 7.
    remove graph
    remove column
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,?]$
      note b above : $[2,5]$
      note c below : $[6,7]$
      note d below : $[3,4]$
      note f below color red/0 : $[10,11]$
      style e, f opaque color white
      style a opaque color neutral-500
      style b, c, d opaque color black
      style a -> b, b -> d bold color green/40
      style a -> c bold color green
      layout grid
        a  b  e
        c  d  f
    column
      array A1
        | a | b | d | c |   |   |
        title : רשימת גילוי
      array A2
        | d | b | c |   |   |   |
        highlight 2 color orange
        title : רשימת סיום
  step : הרקורסיה חזרה ל־$a$, והוא הושחר בזמן 8.
    graph
      remove style a
      remove style a -> c
      note a above : $[1,8]$
      style a opaque color black
      style a -> c bold color green/40
    A2
      | d | b | c | a |   |   |
      remove highlight 2
      highlight 3 color orange
  step : בזמן 9 הגענו ל־$e$.
    graph
      remove style e, f
      note e above : $[9,?]$
      style f opaque color white
      style e opaque color neutral-500
    A1
      | a | b | d | c | e |   |
      highlight 4 color orange
    A2
      remove highlight 3
  step : בזמן 10 הגענו ל־$f$.
    graph
      remove style f
      note f below : $[10,?]$
      note f below color red/0 : $[10,11]$
      style f opaque color neutral-500
      style e -> f bold color green
    A1
      | a | b | d | c | e | f |
      remove highlight 4
      highlight 5 color orange
  step : $f$ הושחר בזמן 11.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      layout grid
        a  b  e
        c  d  f
      remove looks
      note a above : $[1,8]$
      note b above : $[2,5]$
      note c below : $[6,7]$
      note d below : $[3,4]$
      note e above : $[9,?]$
      note f below : $[10,11]$
      style e opaque color neutral-500
      style a, b, c, d, f opaque color black
      style a -> b, b -> d, a -> c bold color green/40
      style e -> f bold color green
    A1
      | a | b | d | c | e | f |
      remove looks
    A2
      | d | b | c | a | f |   |
      remove looks
      highlight 4 color orange
  step : ואז $e$ הושחר בזמן 12.
    graph
      remove style e
      remove style e -> f
      note e above : $[9,12]$
      style e opaque color black
      style e -> f bold color green/40
    A2
      | d | b | c | a | f | e |
      remove highlight 4
      highlight 5 color orange
```
