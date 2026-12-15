```sketcode
row
  align start
  step : $A$ הוא הראשון שהתגלה, בזמן 1.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,?]$
      note F below color red/0 : $[10,11]$
      style B, C, D, E, F opaque color white
      style A opaque color neutral-500
      title : זמן 1
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A |   |   |   |   |   |
        highlight 0 color orange
        title : רשימת גילוי
      array
        |   |   |   |   |   |   |
        title : רשימת סיום
  step : אחריו $B$ התגלה בזמן 2.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,?]$
      note B above : $[2,?]$
      note F below color red/0 : $[10,11]$
      style C, D, E, F opaque color white
      style A, B opaque color neutral-500
      style A -> B bold color green
      title : זמן 2
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B |   |   |   |   |
        highlight 1 color orange
        title : רשימת גילוי
      array
        |   |   |   |   |   |   |
        title : רשימת סיום
  step : ו־$D$ התגלה בזמן 3.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,?]$
      note B above : $[2,?]$
      note D below : $[3,?]$
      note F below color red/0 : $[10,11]$
      style C, E, F opaque color white
      style A, B, D opaque color neutral-500
      style A -> B, B -> D bold color green
      title : זמן 3
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D |   |   |   |
        highlight 2 color orange
        title : רשימת גילוי
      array
        |   |   |   |   |   |   |
        title : רשימת סיום
  step : ל־$D$ לא היו שכנים, ולכן הוא הושחר בזמן 4.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,?]$
      note B above : $[2,?]$
      note D below : $[3,4]$
      note F below color red/0 : $[10,11]$
      style C, E, F opaque color white
      style A, B opaque color neutral-500
      style D opaque color black
      style A -> B, B -> D bold color green
      title : זמן 4
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D |   |   |   |
        title : רשימת גילוי
      array
        | D |   |   |   |   |   |
        highlight 0 color orange
        title : רשימת סיום
  step : הרקורסיה חזרה ל־$B$, והוא הושחר בזמן 5.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,?]$
      note B above : $[2,5]$
      note D below : $[3,4]$
      note F below color red/0 : $[10,11]$
      style C, E, F opaque color white
      style A opaque color neutral-500
      style B, D opaque color black
      style B -> D bold color green/40
      style A -> B bold color green
      title : זמן 5
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D |   |   |   |
        title : רשימת גילוי
      array
        | D | B |   |   |   |   |
        highlight 1 color orange
        title : רשימת סיום
  step : אחר כך חזרנו ל־$A$, ו־$A$ גילה את $C$, כלומר $C$ התגלה בזמן 6.\n(שימו לב: הביקור חזרה ב־$A$ לא גרם לשעון לתקתק. אנחנו מזיזים את האינדקסים של השעון רק כשהופכים קודקוד לאפור או שהופכים קודקוד לשחור!)
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,?]$
      note B above : $[2,5]$
      note C below : $[6,?]$
      note D below : $[3,4]$
      note F below color red/0 : $[10,11]$
      style E, F opaque color white
      style A, C opaque color neutral-500
      style B, D opaque color black
      style A -> B, B -> D bold color green/40
      style A -> C bold color green
      title : זמן 6
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D | C |   |   |
        highlight 3 color orange
        title : רשימת גילוי
      array
        | D | B |   |   |   |   |
        title : רשימת סיום
  step : ל־$C$ לא היו שכנים לבנים, ולכן הוא הושחר בזמן 7.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,?]$
      note B above : $[2,5]$
      note C below : $[6,7]$
      note D below : $[3,4]$
      note F below color red/0 : $[10,11]$
      style E, F opaque color white
      style A opaque color neutral-500
      style B, C, D opaque color black
      style A -> B, B -> D bold color green/40
      style A -> C bold color green
      title : זמן 7
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D | C |   |   |
        title : רשימת גילוי
      array
        | D | B | C |   |   |   |
        highlight 2 color orange
        title : רשימת סיום
  step : הרקורסיה חזרה ל־$A$, והוא הושחר בזמן 8.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,8]$
      note B above : $[2,5]$
      note C below : $[6,7]$
      note D below : $[3,4]$
      note F below color red/0 : $[10,11]$
      style E, F opaque color white
      style A, B, C, D opaque color black
      style A -> B, B -> D, A -> C bold color green/40
      title : זמן 8
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D | C |   |   |
        title : רשימת גילוי
      array
        | D | B | C | A |   |   |
        highlight 3 color orange
        title : רשימת סיום
  step : בזמן 9 הגענו ל־$E$.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,8]$
      note B above : $[2,5]$
      note C below : $[6,7]$
      note D below : $[3,4]$
      note E above : $[9,?]$
      note F below color red/0 : $[10,11]$
      style F opaque color white
      style E opaque color neutral-500
      style A, B, C, D opaque color black
      style A -> B, B -> D, A -> C bold color green/40
      title : זמן 9
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D | C | E |   |
        highlight 4 color orange
        title : רשימת גילוי
      array
        | D | B | C | A |   |   |
        title : רשימת סיום
  step : בזמן 10 הגענו ל־$F$.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,8]$
      note B above : $[2,5]$
      note C below : $[6,7]$
      note D below : $[3,4]$
      note E above : $[9,?]$
      note F below : $[10,?]$
      note F below color red/0 : $[10,11]$
      style E, F opaque color neutral-500
      style A, B, C, D opaque color black
      style A -> B, B -> D, A -> C bold color green/40
      style E -> F bold color green
      title : זמן 10
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D | C | E | F |
        highlight 5 color orange
        title : רשימת גילוי
      array
        | D | B | C | A |   |   |
        title : רשימת סיום
  step : $F$ הושחר בזמן 11.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,8]$
      note B above : $[2,5]$
      note C below : $[6,7]$
      note D below : $[3,4]$
      note E above : $[9,?]$
      note F below : $[10,11]$
      style E opaque color neutral-500
      style A, B, C, D, F opaque color black
      style A -> B, B -> D, A -> C bold color green/40
      style E -> F bold color green
      title : זמן 11
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D | C | E | F |
        title : רשימת גילוי
      array
        | D | B | C | A | F |   |
        highlight 4 color orange
        title : רשימת סיום
  step : ואז $E$ הושחר בזמן 12.
    graph
      A -> B, D, C
      B -> D
      C -> D
      E -> D, F
      note A above : $[1,8]$
      note B above : $[2,5]$
      note C below : $[6,7]$
      note D below : $[3,4]$
      note E above : $[9,12]$
      note F below : $[10,11]$
      style A, B, C, D, E, F opaque color black
      style A -> B, B -> D, A -> C, E -> F bold color green/40
      title : זמן 12
      layout grid
        A  B  E
        C  D  F
    column
      array
        | A | B | D | C | E | F |
        title : רשימת גילוי
      array
        | D | B | C | A | F | E |
        highlight 5 color orange
        title : רשימת סיום
```
