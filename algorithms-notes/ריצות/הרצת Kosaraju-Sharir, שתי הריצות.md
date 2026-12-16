```sketcode
row
  step : הריצה הראשונה, על $G$. כל הקודקודים עוד לבנים.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, B, C, D, E, F opaque color white
      layout grid
        A  B  E
        C  D  F
  step : הלולאה הראשית מתחילה ב־$B$: הוא לבן, ולכן הוא מאפיר.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, C, D, E, F opaque color white
      style B opaque color neutral-500
      note B above : $[1,?]$
      layout grid
        A  B  E
        C  D  F
  step : $B$ רואה את $D$ הלבן: קשת עץ, ו־$D$ מאפיר.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, C, E, F opaque color white
      style B, D opaque color neutral-500
      style B -> D bold color green
      note B above : $[1,?]$
      note D below : $[2,?]$
      layout grid
        A  B  E
        C  D  F
  step : $D$ רואה את $C$ הלבן: עוד קשת עץ, ו־$C$ מאפיר.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, E, F opaque color white
      style B, C, D opaque color neutral-500
      style B -> D, D -> C bold color green
      note B above : $[1,?]$
      note C below : $[3,?]$
      note D below : $[2,?]$
      layout grid
        A  B  E
        C  D  F
  step : $C$ רואה את $B$ האפור, אב קדמון שלו: קשת חוזרת. $C$ משחיר ראשון.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, E, F opaque color white
      style B, D opaque color neutral-500
      style C opaque color black
      style D -> C bold color green/40
      style B -> D bold color green
      style C -> B dashed color red
      note B above : $[1,?]$
      note C below : $[3,4]$
      note D below : $[2,?]$
      layout grid
        A  B  E
        C  D  F
    array
      | C |
      highlight 0 .. 0
      title : רשימת הסיום
  step : חוזרים ל־$D$: אין לו עוד שכנים, הוא משחיר ונכנס לרשימה.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, E, F opaque color white
      style B opaque color neutral-500
      style C, D opaque color black
      style D -> C bold color green/40
      style B -> D bold color green/40
      style C -> B dashed color red
      note B above : $[1,?]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D |
      highlight 1 .. 1
      title : רשימת הסיום
  step : חוזרים ל־$B$: גם הוא משחיר ונכנס לרשימה.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, E, F opaque color white
      style B, C, D opaque color black
      style B -> D, D -> C bold color green/40
      style C -> B dashed color red
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B |
      highlight 2 .. 2
      title : רשימת הסיום
  step : $C$ כבר שחור. הלולאה הראשית מתחילה מ־$E$, והוא מאפיר.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, F opaque color white
      style E opaque color neutral-500
      style B, C, D opaque color black
      style B -> D, D -> C bold color green/40
      style C -> B dashed color red
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      note E above : $[7,?]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B |
      title : רשימת הסיום
  step : $E$ רואה את $D$ השחור, שנמצא בעץ אחר: קשת חוצה.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, F opaque color white
      style E opaque color neutral-500
      style B, C, D opaque color black
      style B -> D, D -> C bold color green/40
      style C -> B dashed color red
      style E -> D dashed color purple
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      note E above : $[7,?]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B |
      title : רשימת הסיום
  step : $E$ רואה את $F$ הלבן, ו־$F$ מאפיר.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A opaque color white
      style E, F opaque color neutral-500
      style B, C, D opaque color black
      style B -> D, D -> C bold color green/40
      style E -> F bold color green
      style C -> B dashed color red
      style E -> D dashed color purple
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      note E above : $[7,?]$
      note F below : $[8,?]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B |
      title : רשימת הסיום
  step : $F$ רואה את $E$ האפור: קשת חוזרת. $F$ משחיר ונכנס לרשימה.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A opaque color white
      style B, C, D, F opaque color black
      style E opaque color neutral-500
      style B -> D, D -> C, E -> F bold color green/40
      style C -> B, F -> E dashed color red
      style E -> D dashed color purple
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      note E above : $[7,?]$
      note F below : $[8,9]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F |
      highlight 3 .. 3
      title : רשימת הסיום
  step : חוזרים ל־$E$: אין לו עוד שכנים, הוא משחיר ונכנס לרשימה.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A opaque color white
      style B, C, D, E, F opaque color black
      style B -> D, D -> C, E -> F bold color green/40
      style C -> B, F -> E dashed color red
      style E -> D dashed color purple
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      note E above : $[7,10]$
      note F below : $[8,9]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E |
      highlight 4 .. 4
      title : רשימת הסיום
  step : $D$ ו־$F$ כבר שחורים. הלולאה הראשית מתחילה מ־$A$.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style B, C, D, E, F opaque color black
      style A opaque color neutral-500
      style B -> D, D -> C, E -> F bold color green/40
      style C -> B, F -> E dashed color red
      style E -> D dashed color purple
      note A above : $[11,?]$
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      note E above : $[7,10]$
      note F below : $[8,9]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E |
      title : רשימת הסיום
  step : שני השכנים של $A$ שחורים: שתי קשתות חוצות, ו־$A$ משחיר אחרון.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A, B, C, D, E, F opaque color black
      style B -> D, D -> C, E -> F bold color green/40
      style C -> B, F -> E dashed color red
      style E -> D, A -> B, A -> C dashed color purple
      note A above : $[11,12]$
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      note E above : $[7,10]$
      note F below : $[8,9]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 5 .. 5
      title : רשימת הסיום
  step : בונים את $G^T$: כל קשת מתהפכת.
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style A, B, C, D, E, F opaque color white
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      title : רשימת הסיום
  step : הריצה השנייה מתחילה מסוף הרשימה, ב־$A$. אין ממנו קשתות, ולכן העץ הראשון הוא $\lbrace A \rbrace$.
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style B, C, D, E, F opaque color white
      style A opaque color black
      note A above : $[1,2]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 5 .. 5
      title : רשימת הסיום
  step : הבא ברשימה הוא $E$: הוא לבן, ולכן מתחיל ממנו עץ חדש.
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style B, C, D, F opaque color white
      style E opaque color neutral-500
      style A opaque color black
      note A above : $[1,2]$
      note E above : $[3,?]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 4 .. 4
      title : רשימת הסיום
  step : $E$ רואה את $F$ הלבן, ו־$F$ מאפיר.
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style B, C, D opaque color white
      style E, F opaque color neutral-500
      style A opaque color black
      style E -> F bold color green
      note A above : $[1,2]$
      note E above : $[3,?]$
      note F below : $[4,?]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 4 .. 4
      title : רשימת הסיום
  step : $F$ רואה את $E$ האפור: קשת חוזרת. $F$ ו־$E$ משחירים, והעץ השני הוא $\lbrace E,F \rbrace$.
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style B, C, D opaque color white
      style A opaque color black
      style E, F opaque color neutral-500
      style E -> F bold color green
      style F -> E dashed color red
      then
      style F opaque color black
      style E -> F bold color green/40
      then
      style E opaque color black
      note A above : $[1,2]$
      note E above : $[3,6]$
      note F below : $[4,5]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 4 .. 4
      title : רשימת הסיום
  step : $F$ כבר שחור. הבא ברשימה הוא $B$, ומתחיל עץ שלישי.
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style C, D opaque color white
      style B opaque color neutral-500
      style A, E, F opaque color black
      style E -> F bold color green/40
      style F -> E dashed color red
      note A above : $[1,2]$
      note B above : $[7,?]$
      note E above : $[3,6]$
      note F below : $[4,5]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 2 .. 2
      title : רשימת הסיום
  step : $B$ רואה את $A$ השחור (קשת חוצה), ואחריו את $C$ הלבן.
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style D opaque color white
      style B, C opaque color neutral-500
      style A, E, F opaque color black
      style E -> F bold color green/40
      style B -> C bold color green
      style F -> E dashed color red
      style B -> A dashed color purple
      note A above : $[1,2]$
      note B above : $[7,?]$
      note C below : $[8,?]$
      note E above : $[3,6]$
      note F below : $[4,5]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 2 .. 2
      title : רשימת הסיום
  step : גם $C$ רואה את $A$ (קשת חוצה), ואחריו את $D$ הלבן.
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style B, C, D opaque color neutral-500
      style A, E, F opaque color black
      style E -> F bold color green/40
      style B -> C, C -> D bold color green
      style F -> E dashed color red
      style B -> A, C -> A dashed color purple
      note A above : $[1,2]$
      note B above : $[7,?]$
      note C below : $[8,?]$
      note D below : $[9,?]$
      note E above : $[3,6]$
      note F below : $[4,5]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 2 .. 2
      title : רשימת הסיום
  step : $D$ רואה את $B$ האפור (קשת חוזרת) ואת $E$ השחור (קשת חוצה).
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style B, C, D opaque color neutral-500
      style A, E, F opaque color black
      style E -> F bold color green/40
      style B -> C, C -> D bold color green
      style F -> E, D -> B dashed color red
      style B -> A, C -> A, D -> E dashed color purple
      note A above : $[1,2]$
      note B above : $[7,?]$
      note C below : $[8,?]$
      note D below : $[9,?]$
      note E above : $[3,6]$
      note F below : $[4,5]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 2 .. 2
      title : רשימת הסיום
  step : $D$, $C$ ו־$B$ משחירים. העץ השלישי הוא $\lbrace B,C,D \rbrace$, והריצה נגמרה.
    graph
      B -> A
      C -> A
      D -> B
      C -> D
      B -> C
      D -> E
      F -> E
      E -> F
      style B, C opaque color neutral-500
      style A, D, E, F opaque color black
      style E -> F, C -> D bold color green/40
      style B -> C bold color green
      style F -> E, D -> B dashed color red
      style B -> A, C -> A, D -> E dashed color purple
      then
      style C opaque color black
      style B -> C bold color green/40
      then
      style B opaque color black
      note A above : $[1,2]$
      note B above : $[7,12]$
      note C below : $[8,11]$
      note D below : $[9,10]$
      note E above : $[3,6]$
      note F below : $[4,5]$
      layout grid
        A  B  E
        C  D  F
    array
      | C | D | B | F | E | A |
      highlight 2 .. 2
      title : רשימת הסיום
```
