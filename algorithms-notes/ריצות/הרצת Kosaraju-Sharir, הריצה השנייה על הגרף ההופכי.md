```sketcode
graph
  B -> A
  C -> A
  D -> B
  C -> D
  B -> C
  D -> E
  F -> E
  E -> F
  layout grid
    A  B  E
    C  D  F
  step : שלב הביניים. בונים את $G^T$: הקשת מ־$A$ ל־$B$ משנה כיוון, הקשת מ־$A$ ל־$C$ משנה כיוון, הקשת מ־$B$ ל־$D$ משנה כיוון, וכן הלאה.\nעכשיו יש לי לולאה ראשית שכבר לא יכולה להיות מה שתבקשו, והיא לא יכולה להיות שרירותית. הפעם הלולאה הראשית חייבת להיות רשימת הסיום מהריצה הראשונה, בסדר הפוך:\n$A, E, F, B, D, C$
    style A, B, C, D, E, F opaque color white
  step : הריצה השנייה, על $G^T$. הפעם אני דווקא לא טורחת לכתוב רשימת סיום, כי היא לא מעניינת אותי בכלל. מה שכן מעניין אותי הפעם זה עצי ה־DFS. אני ממשיכה לסווג את הקשתות לפי אותם צבעים, ומתחילה ספירה חדשה של זמנים.\n$A$ הוא הראשון בלולאה הראשית, והוא לבן, ולכן מתחילה VISIT(A). ב־$G^T$ לא יוצאת מ־$A$ אף קשת, ולכן $A$ מאפיר ומשחיר מיד. זה העץ הראשון: $\lbrace A \rbrace$.
    style B, C, D, E, F opaque color white
    style A opaque color black
    note A above : $[1,2]$
  step : הלולאה הראשית מגיעה ל־$E$, והוא לבן, ולכן מתחיל עץ חדש ו־$E$ מאפיר.
    style B, C, D, F opaque color white
    style E opaque color neutral-500
    style A opaque color black
    note A above : $[1,2]$
    note E above : $[3,?]$
  step : $E$ רואה את $F$, שהוא לבן, ולכן $F$ הבן שלו בעץ, ו־$F$ מאפיר.
    style B, C, D opaque color white
    style E, F opaque color neutral-500
    style A opaque color black
    style E -> F bold color green
    note A above : $[1,2]$
    note E above : $[3,?]$
    note F below : $[4,?]$
  step : $F$ רואה את $E$, אבל $E$ אפור, כלומר הוא אב קדמון של $F$, ולכן $F \to E$ היא קשת חוזרת. $F$ מתעלם ממנו ומשחיר, ואחריו משחיר $E$. זה העץ השני: $\lbrace E,F \rbrace$.\nהלולאה הראשית עוברת על $F$, אבל הוא כבר שחור, ולכן לא מתחילים ממנו כלום.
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
  step : הלולאה הראשית מגיעה ל־$B$, והוא לבן, ולכן מתחיל עץ שלישי ו־$B$ מאפיר.
    style C, D opaque color white
    style B opaque color neutral-500
    style A, E, F opaque color black
    style E -> F bold color green/40
    style F -> E dashed color red
    note A above : $[1,2]$
    note B above : $[7,?]$
    note E above : $[3,6]$
    note F below : $[4,5]$
  step : $B$ רואה את $A$, אבל $A$ כבר שחור, ולכן $B$ מתעלם ממנו. $A$ הוא לא צאצא של $B$, והוא בעץ אחר, ולכן $B \to A$ היא קשת חוצה. אחר כך $B$ רואה את $C$, שהוא לבן, ולכן $C$ הבן שלו, ו־$C$ מאפיר.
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
  step : גם $C$ רואה את $A$, שהוא שחור, ומתעלם ממנו. זו עוד קשת חוצה. אחר כך הוא רואה את $D$, שהוא לבן, ולכן $D$ הבן שלו, ו־$D$ מאפיר.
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
  step : $D$ רואה שני שכנים, ושניהם לא לבנים. $B$ אפור, והוא אב קדמון של $D$, ולכן $D \to B$ היא קשת חוזרת. $E$ כבר שחור, והוא בעץ אחר, ולכן $D \to E$ היא קשת חוצה.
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
  step : שימו לב לקשת $D \to E$: היא בדיוק מה שהיה מכניס את $E$ לעץ הזה, לולא הסדר של הלולאה הראשית. $E$ כבר סיים בעץ של עצמו, ולכן הקשת הזו לא גוררת אותו לכאן.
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
  step : עכשיו $D$ משחיר, אחריו $C$, ואחריו $B$. זה העץ השלישי: $\lbrace B,C,D \rbrace$.\n$D$ ו־$C$ בלולאה הראשית כבר שחורים, ולכן הריצה נגמרה.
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
```
