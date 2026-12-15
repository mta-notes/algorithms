```sketcode
graph
  A -> B
  A -> D
  A -> C
  B -> D
  C -> D
  E -> D
  E -> F
  F -> E
  layout grid
    A  B  E
    C  D  F
  step : הלולאה הראשית מתחילה ב־$A$. הוא לבן, ולכן הוא מאפיר, וזמן הגילוי שלו הוא 1.
    style B, C, D, E, F opaque color white
    style A opaque color neutral-500
    note A above : $[1,?]$
    note F below color red/0 : $[10,11]$
  step : $A$ גילה את $B$, שהיה לבן, ולכן זו קשת עץ.
    style D, C, E, F opaque color white
    style A, B opaque color neutral-500
    style A -> B bold color green
    note A above : $[1,?]$
    note B above : $[2,?]$
    note F below color red/0 : $[10,11]$
  step : $B$ גילה את $D$, וגם זו קשת עץ.
    style C, E, F opaque color white
    style A, B, D opaque color neutral-500
    style A -> B, B -> D bold color green
    note A above : $[1,?]$
    note B above : $[2,?]$
    note D below : $[3,?]$
    note F below color red/0 : $[10,11]$
  step : $D$ השחיר, והרקורסיה חזרה ל־$B$.
    style C, E, F opaque color white
    style A, B opaque color neutral-500
    style D opaque color black
    style B -> D bold color green/40
    style A -> B bold color green
    note A above : $[1,?]$
    note B above : $[2,?]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
  step : ל־$B$ אין עוד שכנים, אז גם הוא השחיר, וחזרנו ל־$A$.
    style C, E, F opaque color white
    style A opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    note A above : $[1,?]$
    note B above : $[2,5]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
  step : $A$ מסתכל על $D$, והוא שחור. $D$ הוא נכד של $A$ בעץ, ולכן זו קשת קדמית.
    style C, E, F opaque color white
    style A opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    style A -> D dashed color blue
    note A above : $[1,?]$
    note B above : $[2,5]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
  step : אחר כך $A$ רואה את $C$, שהוא לבן: קשת עץ.
    style E, F opaque color white
    style A, C opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    style A -> C bold color green
    style A -> D dashed color blue
    note A above : $[1,?]$
    note B above : $[2,5]$
    note C below : $[6,?]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
  step : $C$ רואה את $D$, והוא שחור. $D$ הוא לא צאצא של $C$, אלא דוד שלו, ולכן זו קשת חוצה.
    style E, F opaque color white
    style A, C opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    style A -> C bold color green
    style A -> D dashed color blue
    style C -> D dashed color purple
    note A above : $[1,?]$
    note B above : $[2,5]$
    note C below : $[6,?]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
  step : $C$ משחיר, והרקורסיה חוזרת ל־$A$.
    style E, F opaque color white
    style A opaque color neutral-500
    style B, C, D opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    style A -> D dashed color blue
    style C -> D dashed color purple
    note A above : $[1,?]$
    note B above : $[2,5]$
    note C below : $[6,7]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
  step : $A$ משחיר. הלולאה הראשית מדלגת על $B$, $C$ ו־$D$, כי הם כבר שחורים.
    style E, F opaque color white
    style A, B, C, D opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    style A -> D dashed color blue
    style C -> D dashed color purple
    note A above : $[1,8]$
    note B above : $[2,5]$
    note C below : $[6,7]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
  step : הלולאה הראשית מגיעה ל־$E$, והוא מאפיר.
    style F opaque color white
    style E opaque color neutral-500
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    style A -> D dashed color blue
    style C -> D dashed color purple
    note A above : $[1,8]$
    note B above : $[2,5]$
    note C below : $[6,7]$
    note D below : $[3,4]$
    note E above : $[9,?]$
    note F below color red/0 : $[10,11]$
  step : $E$ רואה את $D$, שחור ובעץ אחר: קשת חוצה.
    style F opaque color white
    style E opaque color neutral-500
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    style A -> D dashed color blue
    style C -> D, E -> D dashed color purple
    note A above : $[1,8]$
    note B above : $[2,5]$
    note C below : $[6,7]$
    note D below : $[3,4]$
    note E above : $[9,?]$
    note F below color red/0 : $[10,11]$
  step : $E$ רואה את $F$, שהוא לבן: קשת עץ.
    style E, F opaque color neutral-500
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    style E -> F bold color green
    style A -> D dashed color blue
    style C -> D, E -> D dashed color purple
    note A above : $[1,8]$
    note B above : $[2,5]$
    note C below : $[6,7]$
    note D below : $[3,4]$
    note E above : $[9,?]$
    note F below : $[10,?]$
  step : $F$ מאפיר ורואה את $E$, שעדיין אפור: קשת חוזרת.
    style E, F opaque color neutral-500
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    style E -> F bold color green
    style A -> D dashed color blue
    style C -> D, E -> D dashed color purple
    style F -> E dashed color red
    note A above : $[1,8]$
    note B above : $[2,5]$
    note C below : $[6,7]$
    note D below : $[3,4]$
    note E above : $[9,?]$
    note F below : $[10,?]$
  step : $F$ משחיר.
    style E opaque color neutral-500
    style A, B, C, D, F opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    style E -> F bold color green
    style A -> D dashed color blue
    style C -> D, E -> D dashed color purple
    style F -> E dashed color red
    note A above : $[1,8]$
    note B above : $[2,5]$
    note C below : $[6,7]$
    note D below : $[3,4]$
    note E above : $[9,?]$
    note F below : $[10,11]$
  step : $E$ משחיר. $F$ כבר שחור, ולכן האלגוריתם עוצר.
    style A, B, C, D, E, F opaque color black
    style A -> B, B -> D, A -> C, E -> F bold color green/40
    style A -> D dashed color blue
    style C -> D, E -> D dashed color purple
    style F -> E dashed color red
    note A above : $[1,8]$
    note B above : $[2,5]$
    note C below : $[6,7]$
    note D below : $[3,4]$
    note E above : $[9,12]$
    note F below : $[10,11]$
```
