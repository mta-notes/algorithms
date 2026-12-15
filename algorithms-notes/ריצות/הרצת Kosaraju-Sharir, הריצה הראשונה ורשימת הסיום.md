```sketcode
row
  step : הריצה הראשונה, על $G$.\nבריצה הזו אני לא טורחת לבנות עצים, למרות שזה פלט סטנדרטי של DFS. אבל אני מאוד־מאוד מקפידה לבנות את רשימת הסיום, רשימת ההשחרה: כל קודקוד שמשחיר נכנס אליה, לפי הסדר.\nהלולאה הראשית מתחילה ב־$B$. הוא לבן, ולכן היא קוראת ל־VISIT(B), ו־$B$ מאפיר. רשימת הסיום עדיין ריקה.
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
  step : השכן היחיד של $B$ הוא $D$, והוא לבן, ולכן הרקורסיה נכנסת אליו. הקשת $B \to D$ היא קשת עץ, ו־$D$ מאפיר.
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
  step : השכן היחיד של $D$ הוא $C$, והוא לבן. עוד קשת עץ, ו־$C$ מאפיר.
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
  step : השכן היחיד של $C$ הוא $B$, אבל $B$ אפור ולא לבן, ולכן $C$ מתעלם ממנו. $B$ הוא אב קדמון של $C$ בעץ, ולכן הקשת $C \to B$ היא קשת חוזרת. אין ל־$C$ יותר שכנים, והוא משחיר. הוא הקודקוד הראשון שסיים, ולכן הוא ראשון ברשימת הסיום.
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
      style B -> D, D -> C bold color green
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
  step : הרקורסיה חוזרת ל־$D$, שאין לו יותר שכנים, והוא משחיר ונכנס לרשימה. אחריו היא חוזרת ל־$B$, וגם לו אין יותר שכנים, ולכן גם הוא משחיר. כאן נגמרה הקריאה הראשונה ל־VISIT מהלולאה הראשית.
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
      layout grid
        A  B  E
        C  D  F
      then
      style D opaque color black
      style B -> D bold color green/40
      then
      style B opaque color black
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
    then
    array
      | C | D | B |
      highlight 1 .. 2
      title : רשימת הסיום
  step : הלולאה הראשית עוברת ל־$C$, אבל הוא כבר שחור, ולכן לא מתחילים ממנו VISIT.\nהלולאה הראשית עוברת ל־$E$, הוא לבן, ולכן מתחילה VISIT(E), ו־$E$ מאפיר.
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
  step : $E$ רואה את השכן $D$, אבל $D$ שחור, ולכן $E$ עוזב אותו במנוחה. $D$ הוא לא צאצא של $E$, הוא בכלל בעץ אחר, ולכן הקשת $E \to D$ היא קשת חוצה.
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
  step : השכן השני של $E$ הוא $F$, והוא לבן, ולכן הרקורסיה נכנסת אליו, ו־$F$ מאפיר.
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
  step : השכן היחיד של $F$ הוא $E$, אבל הוא אפור, ולכן $F$ מתעלם ממנו. $E$ הוא האבא של $F$ בעץ, ולכן הקשת $F \to E$ היא קשת חוזרת. $F$ משחיר. הרקורסיה חוזרת ל־$E$, שאין לו יותר שכנים, והוא משחיר אחרי $F$.
    graph
      A -> B, C
      B -> D
      D -> C
      C -> B
      E -> D, F
      F -> E
      style A opaque color white
      style B, C, D opaque color black
      style E, F opaque color neutral-500
      style B -> D, D -> C bold color green/40
      style E -> F bold color green
      style C -> B, F -> E dashed color red
      style E -> D dashed color purple
      layout grid
        A  B  E
        C  D  F
      then
      style F opaque color black
      style E -> F bold color green/40
      then
      style E opaque color black
      note B above : $[1,6]$
      note C below : $[3,4]$
      note D below : $[2,5]$
      note E above : $[7,10]$
      note F below : $[8,9]$
    then
    array
      | C | D | B | F | E |
      highlight 3 .. 4
      title : רשימת הסיום
  step : הלולאה הראשית עוברת ל־$D$, אבל הוא כבר שחור, ולכן לא מתחילים ממנו VISIT. כנ"ל לגבי $F$.\nהלולאה הראשית עוברת ל־$A$, הוא לבן, ולכן מתחילה VISIT(A), ו־$A$ מאפיר.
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
  step : שני השכנים של $A$, $B$ ו־$C$, כבר שחורים, ולכן אין לו מה לגלות, והוא משחיר מיד. $A$ התגלה אחרי ש־$B$ ו־$C$ כבר סיימו, והם לא צאצאים שלו, ולכן שתי הקשתות $A \to B$ ו־$A \to C$ הן קשתות חוצות. $A$ הוא הקודקוד האחרון ברשימת הסיום.\nזו רשימת הסיום של הריצה הראשונה: $C, D, B, F, E, A$. את העצים של הריצה הזו אני זורקת לפח. הם לא מעניינים אותי.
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
```
