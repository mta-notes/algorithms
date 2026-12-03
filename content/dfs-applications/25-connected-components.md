---
title: "רכיבי קשירות"
group: "שימושים של DFS"
topic: 7
aliases: ["dfs-applications/27-connected-components"]
---

## 25.1 הבעיה

בחלק הקודם ענינו על שאלה בינארית. הבעיה השנייה היא עדיין על גרף לא מכוון, אבל בניגוד לקודמת, היא לא בינארית. לא אומרים לי "קחי גרף לא מכוון, ורק תגידי כן או לא", אלא נותנים לי גרף ואומרים לי: תחלקי לי אותו לרכיבי קשירות. כלומר, לא רק להגיד שהגרף לא קשיר, במקרה שהוא לא קשיר, אלא גם לחלק אותו לרכיבים.

> [!פלשבק] פלשבק
> בגרף **לא מכוון**, [[graph-concepts/08-paths-cycles-connectivity#8.4 תת־גרף, קשירות ורכיבי קשירות|רכיב הקשירות]] של $v$ הוא תת־הגרף הקשיר המקסימלי בהכלה שכולל את $v$.

> [!הגדרה] מציאת רכיבי קשירות בגרף לא מכוון
> **קלט:** גרף לא מכוון $G=(V,E)$.
>
> **פלט:** חלוקה של הקודקודים של $G$ לרכיבי קשירות.
>

ובעברית פשוטה: צריך לקבץ את הקודקודים לקבוצות, כך שבתוך כל קבוצה כולם מחוברים לכולם, ואין מסלול בין שתי קבוצות שונות.

למשל, בגרף הבא הייתי רוצה שיגידו לי: "תשמעי, יש רכיב קשירות אחד שמכיל את $a$, $b$ ו־$e$, רכיב קשירות אחר שמכיל את $c$, $f$ ו־$g$, ורכיב שלישי שמכיל את $d$ ו־$h$".

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="282" height="128" viewBox="-27 -27 282 128" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M19,0L57,0"/><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M138.4,13.3L89.6,60.7"/><path class="edge" d="M152,19L152,55"/><path class="edge" d="M95,74L133,74"/><path class="edge" d="M228,19L228,55"/></g><g class="sk-node"><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">b</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">e</text></g><g class="kx" style="--accent:#ab4eff"><circle class="node filled" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#ab4eff"><circle class="node filled" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">f</text></g><g class="kx" style="--accent:#ab4eff"><circle class="node filled" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">g</text></g><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">d</text></g><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">h</text></g></g><g class="sk-fg"></g></svg></figure>

שימו לב: בפרק הנוכחי אנחנו הולכים לדבר רק על גרפים **לא** מכוונים. [[dfs-applications/29-strongly-connected-components#29.1 הבעיה|בפרק 31]] נראה את הבעיה המקבילה על גרפים מכוונים.

## 25.2 האלגוריתם

באלגוריתם מהחלק הקודם, הבינארי, לא הזדקקתי לכל ה־DFS. לקחתי רק את הפרוצדורה `VISIT`, ואז או שהגעתי לכל הקודקודים ועניתי כן, או שלא הגעתי לכולם ועניתי לא. בניגוד לכך, בבעיה הזו אני מבצעת DFS בשלמותו, ממש עם הלולאה הראשית וכל הסיפור: מתחילה כשכולם לבנים, ומסיימת כשכולם שחורים. ומה שאני טוענת הוא שהעצים שמתקבלים הם בדיוק רכיבי הקשירות.

> [!טענה] טענה: עצי DFS הם רכיבי הקשירות
> יהי $G$ גרף לא מכוון, ונריץ עליו DFS.
>
> עצי ה־DFS שמתקבלים מחלקים את הגרף לרכיבי קשירות. כלומר: הקודקודים ששייכים לאותו עץ שייכים לאותו רכיב קשירות בגרף, וכל קודקוד שייך לאחד העצים. הנציג של כל רכיב קשירות יהיה השורש של העץ המתאים.

ובעברית פשוטה: כל עץ DFS הוא רכיב קשירות אחד, וכל רכיב קשירות הוא עץ DFS אחד. ולכן כדי לדעת לאיזה רכיב שייך קודקוד, מספיק לדעת מי השורש של העץ שלו.

אז איך יודעים, לכל קודקוד, מי השורש של העץ שלו? בתוספת אחת קטנה ופשוטה מאוד. יש לי משתנה גלובלי שנקרא `CurrentRoot`. בכל פעם שאני מתחילה עץ חדש, כלומר בלולאה הראשית, המשתנה הזה מתעדכן לשורש של העץ שאני נמצאת בו עכשיו. ובכל פעם שקודקוד מתגלה, מעבר לזה שאני צובעת אותו באפור וכל התהליך הרגיל, אני מעדכנת במערך שנקרא `Root`, מערך השורשים, את הערך של `CurrentRoot`. כך, כשאני נכנסת לפרוצדורה, אני גם יודעת מי השורש של העץ שאני מתעסקת איתו כרגע.

> [!אלגוריתם] אלגוריתם DFS עם שמירת שורשי העצים
> **קלט:** גרף לא מכוון $G=(V,E)$.
>
> **פלט:** מערך `Root`, שבו לכל קודקוד רשום השורש של העץ שלו. כל הקודקודים עם אותו שורש הם רכיב קשירות אחד.
>
> ```
> DFS(Graph G) // DFS with maintenance of tree roots
>   for each vertex u do // INIT
>     Color[u] <- white
>
>   for each vertex u do // MAIN LOOP
>     if Color[u] = white then
>       CurrentRoot <- u
>       VISIT(u, CurrentRoot)
>
>   return Root
>
> VISIT(Vertex u, Vertex CurrentRoot) // Set Root[u] and visit u.
>   Root[u] <- CurrentRoot
>   Color[u] <- gray
>   // begin processing of u
>   for each v in Adj[u] do
>     if Color[v] = white then
>       VISIT(v, CurrentRoot)
>
>   Color[u] <- black
>   // end processing of u
> ```

**זמן הריצה.** זה DFS רגיל, והתוספת היא השמה אחת לכל קודקוד, שלא פוגמת בסיבוכיות.

> [!סיבוכיות] סיבוכיות
> זמן הריצה של אלגוריתם DFS עם שמירת שורשי העצים הוא $\Theta(n+m)$.

## 25.3 דוגמת הרצה

בואו ניקח דוגמה ממש פשוטה. נניח שאני מתחילה עץ ששורשו $A$. אז `CurrentRoot` מקבל את $A$. $A$ קורא ל־$B$ ברקורסיה, $B$ קורא ל־$C$, ו־$C$ קורא ל־$D$. בשלב הראשון $\text{Root}[A] = A$. אחר כך אני נכנסת ברקורסיה ל־$B$, והמשתנה הגלובלי עדיין $A$, כי הוא עוד לא השתנה. אז גם $\text{Root}[B] = A$, וככה גם $C$ ו־$D$. נניח שהעץ הזה נגמר, ואני מתחילה עץ חדש מ־$E$. אז `CurrentRoot` משתנה ל־$E$. נניח ש־$E$ מגלה את $F$, אז $\text{Root}[E] = E$, ובהמשך גם $\text{Root}[F] = E$. בסוף התהליך יש לי מערך שבו רשום לכל קודקוד השורש שלו. ותסכימו איתי שאם ל־$A$, $B$, $C$ ו־$D$ יש אותו שורש, ממילא הם שייכים לאותו העץ.

הנה, למשל, הרצת DFS על הגרף [[#25.1 הבעיה|מפרק 25.1]], שהלולאה הראשית שלה עוברת על הקודקודים לפי הסדר $a, b, \ldots, h$. קשתות העץ ירוקות, והשורשים מודגשים. $a$ מגלה את $b$, ו־$b$ מגלה את $e$. אחר כך הלולאה הראשית מגיעה ל־$c$, שמגלה את $f$, ו־$f$ מגלה את $g$. כש־$g$ מסתכל על $c$, $c$ עדיין אפור, ולכן זו קשת חוזרת (המקווקוות האדומה). בסוף $d$ מגלה את $h$. יצאו שלושה עצים, ששורשיהם $a$, $c$ ו־$d$, והם בדיוק שלושת רכיבי הקשירות.

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="282" height="128" viewBox="-27 -27 282 128" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M19,0L48.8,0"/><path class="head col" d="M57,0L46,5L46,-4.9Z"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M62.4,13.3L19.5,55"/><path class="head col" d="M13.6,60.7L18,49.5L24.9,56.6Z"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M138.4,13.3L95.5,55"/><path class="head col" d="M89.6,60.7L94,49.5L100.9,56.6Z"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M95,74L124.8,74"/><path class="head col" d="M133,74L122,79L122,69.1Z"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge dashed col" d="M152,55L152,25"/><path class="head col" d="M152,19L155.6,27L148.4,27Z"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M228,19L228,46.8"/><path class="head col" d="M228,55L223.1,44L233,44Z"/></g></g><g class="sk-node"><g class="kx" style="--accent:#fc7100"><circle class="node bold filled" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">b</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">e</text></g><g class="kx" style="--accent:#ab4eff"><circle class="node bold filled" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#ab4eff"><circle class="node filled" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">f</text></g><g class="kx" style="--accent:#ab4eff"><circle class="node filled" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">g</text></g><g class="kx" style="--accent:#3280ff"><circle class="node bold filled" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">d</text></g><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">h</text></g></g><g class="sk-fg"></g></svg></figure>

וזה המערך `Root` שהאלגוריתם מחזיר, אחרי שהרצה הסתיימה. כל קודקוד מצביע על השורש של העץ שלו, והקודקודים עם אותו שורש הם רכיב קשירות אחד:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="361" height="93" viewBox="-61.6 -46 361 93" role="img" aria-label="matrix"><g class="sk-under"><g class="kx" style="--accent:#fc7100"><rect class="cellfill" x="0" y="0" width="36" height="36"/></g><g class="kx" style="--accent:#fc7100"><rect class="cellfill" x="36" y="0" width="36" height="36"/></g><g class="kx" style="--accent:#ab4eff"><rect class="cellfill" x="72" y="0" width="36" height="36"/></g><g class="kx" style="--accent:#3280ff"><rect class="cellfill" x="108" y="0" width="36" height="36"/></g><g class="kx" style="--accent:#fc7100"><rect class="cellfill" x="144" y="0" width="36" height="36"/></g><g class="kx" style="--accent:#ab4eff"><rect class="cellfill" x="180" y="0" width="36" height="36"/></g><g class="kx" style="--accent:#ab4eff"><rect class="cellfill" x="216" y="0" width="36" height="36"/></g><g class="kx" style="--accent:#3280ff"><rect class="cellfill" x="252" y="0" width="36" height="36"/></g></g><g class="sk-bg"><path class="grid" d="M36,0V36M72,0V36M108,0V36M144,0V36M180,0V36M216,0V36M252,0V36"/><rect class="frame" x="0" y="0" width="288" height="36" rx="5"/></g><g class="sk-edge"></g><g class="sk-node"><g class="kx" style="--accent:#fc7100"><text class="label" x="18" y="18" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#fc7100"><text class="label" x="54" y="18" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#ab4eff"><text class="label" x="90" y="18" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#3280ff"><text class="label" x="126" y="18" dy=".35em" text-anchor="middle">d</text></g><g class="kx" style="--accent:#fc7100"><text class="label" x="162" y="18" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#ab4eff"><text class="label" x="198" y="18" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#ab4eff"><text class="label" x="234" y="18" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#3280ff"><text class="label" x="270" y="18" dy=".35em" text-anchor="middle">d</text></g><text class="label mu" x="18" y="-18" dy=".35em" text-anchor="middle">a</text><text class="label mu" x="54" y="-18" dy=".35em" text-anchor="middle">b</text><text class="label mu" x="90" y="-18" dy=".35em" text-anchor="middle">c</text><text class="label mu" x="126" y="-18" dy=".35em" text-anchor="middle">d</text><text class="label mu" x="162" y="-18" dy=".35em" text-anchor="middle">e</text><text class="label mu" x="198" y="-18" dy=".35em" text-anchor="middle">f</text><text class="label mu" x="234" y="-18" dy=".35em" text-anchor="middle">g</text><text class="label mu" x="270" y="-18" dy=".35em" text-anchor="middle">h</text><text class="label mu" x="-25.8" y="18" dy=".35em" text-anchor="middle">Root</text></g><g class="sk-fg"></g></svg></figure>

## 25.4 הוכחת הנכונות

כמו תמיד, אני צריכה להראות שכל עץ הוא רכיב קשירות, וגם שכל רכיב קשירות הוא עץ. את ההוכחה אני אגיד לכם בצורה מפורטת. קודם כמה סימונים:

> [!הגדרה] סימונים
> - רכיב קשירות בגרף $G$ ייוצג על ידי קבוצת הקודקודים שהוא מכיל, ויסומן $C$. (זה הפלט הרצוי.)
> - לכל הפעלת DFS מתאים יער שמורכב מעצי DFS. נסמן ב־$T$ את קבוצת הקודקודים שנמצאת בעץ. (זה הפלט של האלגוריתם.)

ובעברית פשוטה: $C$ הוא מה שאנחנו רוצים לקבל, ו־$T$ הוא מה שהאלגוריתם נותן. צריך להראות שהם אותו דבר.

> [!משפט] משפט: עצי DFS הם רכיבי הקשירות
> יהי $G$ גרף לא מכוון.
>
> בכל הפעלת DFS על $G$, לכל רכיב קשירות $C$ מתאים עץ $T$, ושניהם מכילים בדיוק את אותה קבוצת קודקודים.

ובעברית פשוטה: העצים לא חותכים את הרכיבים ולא מערבבים אותם. כל רכיב נמצא בשלמותו בעץ אחד, ובכל עץ יש רק רכיב אחד.

איך מראים ששתי קבוצות שוות זו לזו? בהכלה דו־כיוונית: $C \subseteq T$ וגם $T \subseteq C$. אם אני טוענת שעץ הוא רכיב קשירות, אני צריכה להראות שני דברים. הראשון: שרכיב קשירות נמצא בשלמותו בעץ, ולא שחלקים ממנו עפים לעצים אחרים. והשני: שבעץ יש רק רכיב קשירות אחד. כי אם יש בתוכו שני רכיבי קשירות, האלגוריתם משקר: הוא אומר לי שהעץ הוא רכיב קשירות, ובעצם הוא שניים או יותר.

> [!הוכחה] הוכחה
> יהי $C$ רכיב קשירות, ויהי $r \in C$ הקודקוד הראשון שהתגלה מבין הקודקודים של $C$. אז ביער ה־DFS יש עץ ש־$r$ שייך אליו. נסמן ב־$T_r$ את קבוצת הקודקודים בעץ הזה, ונראה ש־$C = T_r$.
>
> **הכיוון $C \subseteq T_r$:** יהי $v \in C$. מכיוון ש־$v, r \in C$, וזהו רכיב קשירות, קיים מסלול מ־$r$ ל־$v$ ב־$G$. שימו לב שהמסלול הזה מכיל רק קודקודים מ־$C$. בזמן הגילוי של $r$ כל הקודקודים במסלול צבועים בלבן. מעקרון המסלול הלבן, $v$ צאצא של $r$ בעץ ה־DFS. ולכן $v \in T_r$.
>
> **הכיוון $T_r \subseteq C$:** יהי $v \in T_r$. נסתכל על העץ $T_r$, ונתעלם מהכיוונים של הקשתות. קיים בעץ מסלול לא מכוון בין $v$ ל־$r$, כי כל עץ לא מכוון הוא קשיר. הקשתות של העץ מוכלות בקשתות של הגרף, ולכן $v$ נמצא ברכיב הקשירות של $r$. כלומר, $v \in C$.

בואו נעבור על זה לאט.

**$C$ מוכל ב־$T$.** ברכיב קשירות כולם מחוברים לכולם: יש מסלול מכל אחד לכל אחד באותו רכיב. זו ההגדרה של רכיב קשירות. עכשיו אני מסתכלת על רכיב מסוים $C$. אחד מהקודקודים שלו הוא הראשון שהתגלה מתוך הרכיב (לא הראשון בכל הגרף, אלא הראשון ברכיב $C$), ואני קוראת לו $r$. $r$ מחובר במסלולים לכל שאר הקודקודים ברכיב שלו. ולמה כל המסלולים האלה לבנים? כי $r$ הוא הראשון שהתגלה ברכיב, ולכן כשהוא התגלה, כל השאר עדיין היו לבנים. (כן, זה דומה מאוד להוכחה של טענה 1 [[dfs-applications/24-connectivity-check#24.4 הוכחת הנכונות|בחלק הקודם]], עם $s$ ועם כל קודקודי הגרף.) אז ברגע ש־$r$ נמצא באיזשהו עץ, כל הקודקודים של $C$ יהיו צאצאים שלו, כולם, בלי יוצא מן הכלל, באותו עץ. האחד מתוך הרכיב שהתגלה ראשון "שואב" איתו לעץ, בעקרון המסלול הלבן שמופעל שוב ושוב, את כל קודקודי הרכיב. אין מצב שרכיב קשירות יהיה שייך לכמה וכמה עצים. רכיב קשירות מוכל בשלמותו בעץ אחד ויחיד.

אבל עדיין לא השלמתי את ההוכחה. יופי שבעץ יש רכיב קשירות בשלמותו, אבל מי מבטיח לי שאין באותו העץ שני רכיבים, גם $C_1$ וגם $C_2$, שניהם בשלמותם?

**$T$ מוכל ב־$C$.** בואו ניזכר בהגדרה של עץ. בעץ לא מכוון יש דרך להגיע מכל אחד לכל אחד. אם בעץ יש שני רכיבי קשירות שונים, $C_1$ ו־$C_2$, אז אפשר להגיע במסלול ממישהו ב־$C_1$ למישהו ב־$C_2$. וזו כמובן סתירה לכך שאלה שני רכיבי קשירות שונים. הגעתי לסתירה מאוד־מאוד מהר, כי עץ הוא קשיר.

---

תראו איזה כוח האלגוריתם הזה נתן לנו. ברגע שאני יכולה לפרק גרף לא מכוון לרכיבי קשירות בעזרת המערך `Root`, אני יכולה בקלות לענות על שאלות כמו "האם שני קודקודים נמצאים באותו רכיב קשירות?". פשוט אסתכל על ה־`Root` של זה ועל ה־`Root` של זה. אם הם שווים, התשובה היא כן, ואם לא, התשובה היא לא. אפשר גם להדפיס את רכיבי הקשירות: לשים בקבוצה אחת את כל מי ששייך לאותו רכיב, ולהדפיס בפורמט שמתחשק לי. "להלן רכיב קשירות מספר 1: טק, טק, טק. להלן רכיב קשירות מספר 2: טק, טק."

> [!אמלק] אמל"ק
> - **רכיבי קשירות:** מריצים DFS שלם, עם משתנה `CurrentRoot` שמשתנה רק בלולאה הראשית, ומערך `Root`. כל עץ הוא רכיב קשירות. $\Theta(n+m)$.
> - שני קודקודים נמצאים באותו רכיב קשירות אמ"ם ה־`Root` שלהם שווה.
