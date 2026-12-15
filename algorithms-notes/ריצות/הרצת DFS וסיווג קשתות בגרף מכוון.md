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
  step : התחלנו מ־$A$. $A$ האפיר, ואז גילה את $B$: זו קשת עץ, ו־$A$ הוא האבא של $B$ בעץ.
    style D, C, E, F opaque color white
    style A, B opaque color neutral-500
    style A -> B bold color green
    note A above : $[1,?]$
    note B above : $[2,?]$
    note F below color red/0 : $[10,11]$
    title : A→B
  step : $B$ גילה את $D$, וגם זו קשת עץ.
    style C, E, F opaque color white
    style A, B, D opaque color neutral-500
    style A -> B, B -> D bold color green
    note A above : $[1,?]$
    note B above : $[2,?]$
    note D below : $[3,?]$
    note F below color red/0 : $[10,11]$
    title : B→D
  step : ואז $D$ השחיר, והרקורסיה חזרה ל־$B$.
    style C, E, F opaque color white
    style A, B opaque color neutral-500
    style D opaque color black
    style B -> D bold color green/40
    style A -> B bold color green
    note A above : $[1,?]$
    note B above : $[2,?]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
    title : משחיר D
  step : ל־$B$ אין יותר שכנים, אז גם הוא השחיר, והרקורסיה חזרה ל־$A$.
    style C, E, F opaque color white
    style A opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    note A above : $[1,?]$
    note B above : $[2,5]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
    title : משחיר B
  step : עכשיו $A$ מסתכל על $D$, ורואה שהוא כבר שחור, ו־$D$ הוא צאצא של $A$, ליתר דיוק הנכד שלו, כי $D$ הוא הבן של $B$, ו־$B$ הוא הבן של $A$. כלומר, זו קשת קדמית.\nשימו לב לא להתבלבל: הקשת $A \to D$ היא קדמית כי $D$ הוא צאצא של $A$ בעץ, דרך $B$, ולא בגלל הקשת הישירה ביניהם. כדי להחליט מי צאצא של מי מסתכלים רק על קשתות העץ. אפשר גם להסתכל על זמני הגילוי כפי שראינו בטענה שבסוף הפרק הקודם: $D$ התגלה בזמן 3, אחרי $A$ שהתגלה בזמן 1.
    style C, E, F opaque color white
    style A opaque color neutral-500
    style B, D opaque color black
    style A -> B, B -> D bold color green/40
    style A -> D dashed color blue
    note A above : $[1,?]$
    note B above : $[2,5]$
    note D below : $[3,4]$
    note F below color red/0 : $[10,11]$
    title : A→D
  step : אחר כך $A$ רואה את $C$, שהוא לבן, ולכן זו קשת עץ.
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
    title : A→C
  step : $C$ רואה את $D$, והוא שחור, אבל $C$ הוא לא אב קדמון של $D$, אלא דוד שלו, ולכן זו קשת חוצה.\nגם כאן קל להתבלבל. אם השאלה שאתם שואלים את עצמכם בראש היא "האם $D$ הוא צאצא של $C$?", התשובה נראית מובנת מאליה: ברור שכן, הנה רואים את הקשת ביניהם, $C$ הוא האבא של $D$. אבל זה לא נכון! כשאנחנו שואלים האם $D$ הוא צאצא של $C$, אנחנו מדברים על העץ שנבנה עד עכשיו. ואם נסתכל על העץ (הקשתות הירוקות), נראה שאין בו שום מסלול מ־$C$ אל $D$.\nושוב, אם זה מבלבל אתכם, תוכלו לעבוד עם הטענה שכתובה בסוף הפרק הקודם ולהסתכל על זמני הגילוי: $D$ התגלה בזמן 3, לפני $C$ שהתגלה בזמן 6.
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
    title : C→D
  step : נמשיך. $C$ משחיר, והרקורסיה חוזרת ל־$A$.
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
    title : משחיר C
  step : וגם $A$ משחיר.\nעכשיו הלולאה הראשית מנסה לרוץ על $B$, $C$ ו־$D$, אבל שלושתם שחורים, ולכן אין לה אפילו מה להתחיל.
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
    title : משחיר A
  step : הלולאה הראשית מגיעה ל־$E$, והוא מאפיר. הוא מסתכל על $D$, ורואה שהוא שחור. $D$ הוא לא צאצא של $E$, הוא בכלל בעץ אחר (ואכן, הוא התגלה בזמן 3, הרבה לפני $E$ שהתגלה בזמן 9). אז זו קשת חוצה.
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
    title : E→D
  step : אחר כך $E$ רואה את $F$, הוא לבן, וזו קשת עץ.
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
    title : E→F
  step : $F$ מאפיר, ושימו לב: $F$ רואה את $E$, ו־$E$ אפור בשלב הזה. אז זו קשת חוזרת.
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
    title : F→E
  step : ואחרי זה $F$ משחיר.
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
    title : משחיר F
  step : ואז גם $E$ משחיר.\nהלולאה הראשית סיימה עם $E$ והיא עוברת ל־$F$. כמובן שאין מה לעשות עם $F$, ולכן סיימנו והאלגוריתם עוצר.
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
    title : משחיר E
```
