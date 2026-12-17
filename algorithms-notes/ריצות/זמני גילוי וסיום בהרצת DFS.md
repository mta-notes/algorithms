```sketcode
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
      array
        | a |   |   |   |   |   |
        highlight 0 color orange
        title : רשימת גילוי
      array
        |   |   |   |   |   |   |
        title : רשימת סיום
  step : אחריו $b$ התגלה בזמן 2.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,?]$
      note b above : $[2,?]$
      note f below color red/0 : $[10,11]$
      style c, d, e, f opaque color white
      style a, b opaque color neutral-500
      style a -> b bold color green
      layout grid
        a  b  e
        c  d  f
    column
      array
        | a | b |   |   |   |   |
        highlight 1 color orange
        title : רשימת גילוי
      array
        |   |   |   |   |   |   |
        title : רשימת סיום
  step : ו־$d$ התגלה בזמן 3.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,?]$
      note b above : $[2,?]$
      note d below : $[3,?]$
      note f below color red/0 : $[10,11]$
      style c, e, f opaque color white
      style a, b, d opaque color neutral-500
      style a -> b, b -> d bold color green
      layout grid
        a  b  e
        c  d  f
    column
      array
        | a | b | d |   |   |   |
        highlight 2 color orange
        title : רשימת גילוי
      array
        |   |   |   |   |   |   |
        title : רשימת סיום
  step : ל־$d$ לא היו שכנים, ולכן הוא הושחר בזמן 4.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,?]$
      note b above : $[2,?]$
      note d below : $[3,4]$
      note f below color red/0 : $[10,11]$
      style c, e, f opaque color white
      style a, b opaque color neutral-500
      style d opaque color black
      style a -> b, b -> d bold color green
      layout grid
        a  b  e
        c  d  f
    column
      array
        | a | b | d |   |   |   |
        title : רשימת גילוי
      array
        | d |   |   |   |   |   |
        highlight 0 color orange
        title : רשימת סיום
  step : הרקורסיה חזרה ל־$b$, והוא הושחר בזמן 5.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,?]$
      note b above : $[2,5]$
      note d below : $[3,4]$
      note f below color red/0 : $[10,11]$
      style c, e, f opaque color white
      style a opaque color neutral-500
      style b, d opaque color black
      style b -> d bold color green/40
      style a -> b bold color green
      layout grid
        a  b  e
        c  d  f
    column
      array
        | a | b | d |   |   |   |
        title : רשימת גילוי
      array
        | d | b |   |   |   |   |
        highlight 1 color orange
        title : רשימת סיום
  step : אחר כך חזרנו ל־$a$, ו־$a$ גילה את $c$, כלומר $c$ התגלה בזמן 6.\n(שימו לב: הביקור חזרה ב־$a$ לא גרם לשעון לתקתק. אנחנו מזיזים את האינדקסים של השעון רק כשהופכים קודקוד לאפור או שהופכים קודקוד לשחור!)
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,?]$
      note b above : $[2,5]$
      note d below : $[3,4]$
      note f below color red/0 : $[10,11]$
      style c, e, f opaque color white
      style a opaque color neutral-500
      style b, d opaque color black
      style a -> b, b -> d bold color green/40
      layout grid
        a  b  e
        c  d  f
      then
      note c below : $[6,?]$
      style c opaque color neutral-500
      style a -> c bold color green
    then
    column
      array
        | a | b | d | c |   |   |
        highlight 3 color orange
        title : רשימת גילוי
      array
        | d | b |   |   |   |   |
        title : רשימת סיום
  step : ל־$c$ לא היו שכנים לבנים, ולכן הוא הושחר בזמן 7.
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
      array
        | a | b | d | c |   |   |
        title : רשימת גילוי
      array
        | d | b | c |   |   |   |
        highlight 2 color orange
        title : רשימת סיום
  step : הרקורסיה חזרה ל־$a$, והוא הושחר בזמן 8.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,8]$
      note b above : $[2,5]$
      note c below : $[6,7]$
      note d below : $[3,4]$
      note f below color red/0 : $[10,11]$
      style e, f opaque color white
      style a, b, c, d opaque color black
      style a -> b, b -> d, a -> c bold color green/40
      layout grid
        a  b  e
        c  d  f
    column
      array
        | a | b | d | c |   |   |
        title : רשימת גילוי
      array
        | d | b | c | a |   |   |
        highlight 3 color orange
        title : רשימת סיום
  step : בזמן 9 הגענו ל־$e$.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,8]$
      note b above : $[2,5]$
      note c below : $[6,7]$
      note d below : $[3,4]$
      note e above : $[9,?]$
      note f below color red/0 : $[10,11]$
      style f opaque color white
      style e opaque color neutral-500
      style a, b, c, d opaque color black
      style a -> b, b -> d, a -> c bold color green/40
      layout grid
        a  b  e
        c  d  f
    column
      array
        | a | b | d | c | e |   |
        highlight 4 color orange
        title : רשימת גילוי
      array
        | d | b | c | a |   |   |
        title : רשימת סיום
  step : בזמן 10 הגענו ל־$f$.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,8]$
      note b above : $[2,5]$
      note c below : $[6,7]$
      note d below : $[3,4]$
      note e above : $[9,?]$
      note f below : $[10,?]$
      note f below color red/0 : $[10,11]$
      style e, f opaque color neutral-500
      style a, b, c, d opaque color black
      style a -> b, b -> d, a -> c bold color green/40
      style e -> f bold color green
      layout grid
        a  b  e
        c  d  f
    column
      array
        | a | b | d | c | e | f |
        highlight 5 color orange
        title : רשימת גילוי
      array
        | d | b | c | a |   |   |
        title : רשימת סיום
  step : $f$ הושחר בזמן 11.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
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
      layout grid
        a  b  e
        c  d  f
    column
      array
        | a | b | d | c | e | f |
        title : רשימת גילוי
      array
        | d | b | c | a | f |   |
        highlight 4 color orange
        title : רשימת סיום
  step : ואז $e$ הושחר בזמן 12.
    graph
      a -> b, d, c
      b -> d
      c -> d
      e -> d, f
      note a above : $[1,8]$
      note b above : $[2,5]$
      note c below : $[6,7]$
      note d below : $[3,4]$
      note e above : $[9,12]$
      note f below : $[10,11]$
      style a, b, c, d, e, f opaque color black
      style a -> b, b -> d, a -> c, e -> f bold color green/40
      layout grid
        a  b  e
        c  d  f
    column
      array
        | a | b | d | c | e | f |
        title : רשימת גילוי
      array
        | d | b | c | a | f | e |
        highlight 5 color orange
        title : רשימת סיום
```
