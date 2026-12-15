```sketcode
graph
  A -> B
  A -> D
  A -> C
  B -> D
  C -> D
  E -> D
  E -> F
  layout grid
    A  B  E
    C  D  F
  step : הלולאה הראשית מתחילה ב־$A$. הוא לבן, ולכן היא מפעילה VISIT(A), ו־$A$ נצבע באפור.
    style B, D, C, E, F opaque color white
    style A opaque color neutral-500
    ring A color orange
  step : עכשיו VISIT(A) עוברת על השכנים של $A$ לפי הסדר. הראשון הוא $B$, והוא לבן, ולכן קוראים ל־VISIT(B), ו־$B$ נצבע באפור.
    style D, C, E, F opaque color white
    style A, B opaque color neutral-500
    style A -> B bold color green
    ring B color orange
  step : השכן היחיד של $B$ הוא $D$, והוא לבן, ולכן VISIT(D), ו־$D$ נצבע באפור. שימו לב לעומק של הרקורסיה: הלולאה הראשית קראה ל־$A$, שקרא ברקורסיה ל־$B$, שקרא ברקורסיה ל־$D$. אני כבר נמצאת בעומק 4.
    style C, E, F opaque color white
    style A, B, D opaque color neutral-500
    style A -> B, B -> D bold color green
    ring D color orange
  step : ל־$D$ אין שכנים, ולכן הוא נצבע בשחור.
    style C, E, F opaque color white
    style A, B opaque color neutral-500
    style D opaque color black
    style A -> B, B -> D bold color green
    ring D color orange
  step : והרקורסיה חוזרת ל־$B$.
    style C, E, F opaque color white
    style A, B opaque color neutral-500
    style D opaque color black
    style B -> D bold color green/40
    style A -> B bold color green
    ring B color orange
  step : גם ל־$B$ אין עוד שכנים, ולכן הוא נצבע בשחור.
    style C, E, F opaque color white
    style A opaque color neutral-500
    style B, D opaque color black
    style B -> D bold color green/40
    style A -> B bold color green
    ring B color orange
  step : והרקורסיה חוזרת ל־$A$.
    style C, E, F opaque color white
    style A opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    ring A color orange
  step : עכשיו $A$ ממשיך לשכן הבא שלו, $D$, ו־$D$ כבר שחור, ולכן לא נוגעים בו.
    style C, E, F opaque color white
    style A opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    ring D color orange
  step : וחוזרים מ־$D$ אל $A$.
    style C, E, F opaque color white
    style A opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    ring A color orange
  step : השכן הבא של $A$ הוא $C$, והוא לבן, ולכן VISIT(C), ו־$C$ נצבע באפור.
    style E, F opaque color white
    style A, C opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    style A -> C bold color green
    ring C color orange
  step : השכן היחיד של $C$ הוא $D$, אבל הוא שחור, ולכן לא נוגעים בו.
    style E, F opaque color white
    style A, C opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    style A -> C bold color green
    ring D color orange
  step : אין ל־$C$ עוד שכנים, ולכן הוא נצבע בשחור.
    style E, F opaque color white
    style A opaque color neutral-500
    style B, D, C opaque color black
    style A -> B, B -> D bold color green/40
    style A -> C bold color green
    ring C color orange
  step : הרקורסיה חוזרת ל־$A$.
    style E, F opaque color white
    style A opaque color neutral-500
    style B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    ring A color orange
  step : ל־$A$ אין עוד שכנים, ולכן גם הוא נצבע בשחור.
    style E, F opaque color white
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    ring A color orange
  step : סיימנו עם $A$. חוזרים ללולאה הראשית. $B$ שחור, ולכן אין מה לעשות איתו.
    style E, F opaque color white
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    ring B color orange
  step : גם $C$ שחור, ולכן אין מה לעשות איתו.
    style E, F opaque color white
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    ring C color orange
  step : וגם $D$ שחור, ולכן אין מה לעשות איתו.
    style E, F opaque color white
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    ring D color orange
  step : ואז הלולאה הראשית מגיעה ל־$E$, וסוף סוף נתקלנו שוב בקודקוד לבן: VISIT(E), ו־$E$ נצבע באפור.
    style F opaque color white
    style E opaque color neutral-500
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    ring E color orange
  step : $E$ מסתכל על $D$, ו־$D$ שחור, ולכן לא נוגעים בו.
    style F opaque color white
    style E opaque color neutral-500
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    ring D color orange
  step : חוזרים מ־$D$ אל $E$.
    style F opaque color white
    style E opaque color neutral-500
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    ring E color orange
  step : אחר כך $E$ מסתכל על $F$, ו־$F$ לבן, ולכן VISIT(F), ו־$F$ נצבע באפור.
    style E, F opaque color neutral-500
    style A, B, D, C opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    style E -> F bold color green
    ring F color orange
  step : ל־$F$ אין שכנים, ולכן הוא נצבע בשחור.
    style E opaque color neutral-500
    style A, B, D, C, F opaque color black
    style A -> B, B -> D, A -> C bold color green/40
    style E -> F bold color green
    ring F color orange
  step : והרקורסיה חוזרת ל־$E$.
    style E opaque color neutral-500
    style A, B, D, C, F opaque color black
    style A -> B, B -> D, A -> C, E -> F bold color green/40
    ring E color orange
  step : אין ל־$E$ עוד שכנים, ולכן גם הוא נצבע בשחור.
    style A, B, D, C, E, F opaque color black
    style A -> B, B -> D, A -> C, E -> F bold color green/40
    ring E color orange
  step : הלולאה הראשית סיימה עם $E$ והיא עוברת ל־$F$.
    style A, B, D, C, E, F opaque color black
    style A -> B, B -> D, A -> C, E -> F bold color green/40
    ring F color orange
  step : קודקוד $F$ כבר שחור, ולכן הלולאה הראשית יוצאת מ־$F$, וזהו. היא נעצרת. אין יותר קודקודים שהיא לא עברה עליהם. נגמר האלגוריתם. כולם שחורים.
    style A, B, D, C, E, F opaque color black
    style A -> B, B -> D, A -> C, E -> F bold color green/40
```
