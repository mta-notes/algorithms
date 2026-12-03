---
title: "תרגילים"
group: "אוילר והמילטון"
topic: 5
aliases: ["euler-circuit/21-exercises"]
---

## 19.1 תרגיל: מתי מעגל אוילר פשוט?

[!שאלה]
מתי מעגל אוילר הוא מעגל פשוט? ומתי לא?

[!תשובה]
> [!פלשבק] פלשבק
> [[graph-concepts/08-paths-cycles-connectivity#8.2 מעגלים|מעגל פשוט]] הוא מעגל שחוץ מהקודקוד הראשון והאחרון אין בו חזרות על קודקודים.

**מתי כן?** רק במקרה פרטי־פרטי־פרטי: כשהגרף עצמו הוא מעגל פשוט, כלומר כל הקודקודים שלו בדרגה 2 (בגרף מכוון: בכל קודקוד נכנסת קשת אחת ויוצאת קשת אחת). אז מעגל אוילר הוא פשוט המעגל הזה עצמו, ואין בו שום חזרה על קודקוד.

**ומתי לא?** ברגע שיש בגרף קודקוד אחד שהדרגה שלו גדולה מ־2 (בגרף מכוון: שנכנסות אליו לפחות שתי קשתות, ולכן יוצאות ממנו גם לפחות שתיים), מעגל אוילר כבר לא פשוט. למה? בואו נסתכל, למשל, על קודקוד מדרגה 4. פעם אחת אני מגיעה אליו בקשת, ויוצאת ממנו בקשת אחרת. אבל מה עם שתי הקשתות הנוספות שמחוברות אליו? אני חייבת לעבור גם עליהן, כי זו ההגדרה של מעגל אוילר: כל הקשתות. כלומר, אני מחויבת לחזור לקודקוד הזה פעם נוספת. וכך בכל קודקוד שהדרגה שלו גדולה מ־2: אני בהכרח אחזור אליו שוב ושוב, כי אני חייבת לבקר בכל הקשתות שנכנסות אליו ויוצאות ממנו.

בקיצור: מעגל אוילר הוא מעגל פשוט אמ"ם הגרף כולו הוא מעגל פשוט אחד.

## 19.2 תרגיל: מספר ההופעות במעגל

[!שאלה] 
אם יש לנו מעגל אוילר, וקודקוד $x$ כלשהו, כמה פעמים בדיוק $x$ מופיע במעגל? 

[!תשובה] 
חצי מהדרגה שלו. על כל הופעה של $x$ במעגל יש קשת אחת מימינו וקשת אחת משמאלו. למשל, אם הדרגה של $x$ היא 6, הוא מופיע במעגל 3 פעמים. בגרף מכוון זה אומר שהוא מופיע $d_{in}(x)$ פעמים, שזה גם $d_{out}(x)$: כל הופעה היא כניסה אחת ויציאה אחת.

(ומה עם הקודקוד שהמעגל מתחיל בו? בסדרה שמתארת את המעגל הוא כתוב פעמיים, בהתחלה ובסוף, ובכל מקום כזה יש לו רק קשת אחת: יוצאת בהתחלה, ונכנסת בסוף. אבל המעגל סגור, ולכן שתי הכתיבות האלה יחד הן הופעה אחת, שבה נכנסים לקודקוד בסוף ויוצאים ממנו בהתחלה. למשל, אם הדרגה שלו 6, הוא מופיע פעמיים באמצע המעגל, עם שתי קשתות בכל פעם, ועוד פעם אחת בהתחלה ובסוף, שגם בה יש שתי קשתות. בסך הכול 3 הופעות ו־6 קשתות. בסדרה עצמה הקודקוד כתוב 4 פעמים, אבל ההתחלה והסוף נחשבים יחד להופעה אחת.)

## 19.3 תרגיל: סידור אבני דומינו

נתונה ערימה של $m$ אבני דומינו שונות, שבה כל אבן מכילה שני מספרים שונים בין 1 ל־$n$. אין חשיבות לסדר בין שני המספרים שעל האבן, וכל מספר מופיע לפחות על אבן אחת. סידור חוקי של אבני הדומינו הוא סידור בשורה, שבו המספר שכתוב בצד הימני של כל אבן שווה למספר שכתוב בצד השמאלי של האבן שמונחת מימינה.

[!שאלה]
הציעו אלגוריתם שמכריע אם קיים סידור חוקי של כל אבני הדומינו.

[!תשובה]
נוח להציג את הקלט כגרף לא מכוון $G=(V,E)$, כאשר $V=\lbrace 1, \ldots, n \rbrace$, ו־$E$ היא קבוצת אבני הדומינו הנתונות: כל אבן היא צלע בין שני המספרים שעליה.

**בעיה שקולה:** האם קיים בגרף מסלול אוילר? (סידור חוקי של כל האבנים הוא בדיוק טיול שעובר על כל צלע פעם אחת: כל שתי אבנים שכנות חולקות מספר, כלומר קודקוד).

כזכור, ראינו [[euler-and-hamilton/17-euler-path#17.1 מה זה מסלול אוילר?|בפרק 17.1]] את המשפט:

> [!משפט] משפט: מסלול אוילר בגרף לא מכוון
> יהי $G$ גרף לא מכוון קשיר.
>
> ב־$G$ יש מסלול אוילר אמ"ם קיימים בו 0 או 2 קודקודים בעלי דרגה אי־זוגית.

ולכן נבצע את השלבים האים:

> [!אלגוריתם] אלגוריתם סידור אבני דומינו
> 1. נעבור על הגרף ונחשב את הדרגה של כל הקודקודים.
> 2. אם קיימים יותר משני קודקודים עם דרגה אי־זוגית, נחזיר "לא".
> 3. אם קיימים בדיוק שני קודקודים $a$ ו־$b$ עם דרגה אי־זוגית, נוסיף לגרף קודקוד חדש $z$ וקשתות $(z,a)$ ו־$(z,b)$.
> 4. נריץ את האלגוריתם EULER על הגרף.
> 5. נעבור על כל קשתות הגרף, ונבדוק אם יש קשתות שאינן מסומנות. אם קיימות כאלה, נחזיר "לא". אחרת, נחזיר "כן".

למה צריך את שלב 5? המשפט על מסלול אוילר מדבר רק על גרף **קשיר**, ובשאלה לא נאמר שהגרף קשיר. אם הוא לא קשיר, EULER יבנה מעגל רק ברכיב הקשירות שבו הוא התחיל, ויישארו קשתות לא מסומנות ברכיבים האחרים. וזה בדיוק המקרה שבו אין סידור חוקי של כל האבנים.

**זמן הריצה.** חישוב הדרגות, ${\color{#c0392b}\Theta(n+m)}$, ההרצה של EULER, ${\color{#2980b9}\Theta(n+m)}$, והמעבר האחרון על הקשתות, ${\color{#27ae60}\Theta(n+m)}$, הם כולם ליניאריים. ובסך הכול:

$$
T(n,m) = {\color{#c0392b}\Theta(n+m)} + {\color{#2980b9}\Theta(n+m)} + {\color{#27ae60}\Theta(n+m)} = \Theta(n+m)
$$

> [!סיבוכיות] סיבוכיות
> זמן הריצה של אלגוריתם סידור אבני דומינו הוא $\Theta(n+m)$.

## 19.4 תרגיל: מסע הפרש

יש לכם לוח $n \times n$, לוח שחמט (לא חייב להיות $8 \times 8$, אלא $n \times n$ כלשהו), ויש מה שנקרא צעדי פרש. מה זה צעד פרש? אם אני נמצאת במשבצת מסוימת, אני הולכת שני צעדים בכיוון אחד, למעלה, למטה, ימינה או שמאלה, ואז, ב־90 מעלות, את הצעד השלישי. למשל, מהפרש אני יכולה ללכת שניים למעלה ואחד ימינה, או שניים למעלה ואחד שמאלה, או שניים ימינה ואחד למעלה. בקיצור, מכל משבצת יש לי שמונה אפשרויות של צעד פרש, אלא אם כן אני, מן הסתם, בקצה: אם אני בשורה העליונה, למשל, אני לא יכולה ללכת שניים למעלה, כי אני יוצאת מהלוח.

[!שאלה]
הציעו ניסוח שקול לבעיה הבאה, כבעיית גרפים: האם אפשר לכסות לוח בגודל $n \times n$ על ידי צעדי פרש, כשאסור לפרש לדרוך פעמיים על אותה משבצת?

[!תשובה]
אני ממדלת את לוח השחמט לגרף שבו הקודקודים הם המשבצות. כלומר, יש לי $n^2$ קודקודים, כי יש לי $n^2$ משבצות. ומקודקוד $A$ יש קשת לקודקוד $B$ אם קיים צעד פרש מ־$A$ ל־$B$. למשל, אם הפרש נמצא ב־$A$, כל המשבצות שהוא יכול להגיע אליהן בצעד אחד הן שכנים של $A$. ומשבצת שאי־אפשר להגיע אליה מ־$A$ בצעד פרש היא לא שכן של $A$, ואין אליה קשת.

**הבעיה השקולה.** אני מחפשת **מסלול המילטון** בגרף. למה המילטון? כי אני רוצה לעבור בכל קודקוד בדיוק פעם אחת: אסור לפרש לדרוך פעמיים, והוא צריך לכסות את הלוח כולו. ולכן הבעיה (ואני כמובן לא מצפה שתפתרו אותה) היא מציאת מסלול המילטון בגרף כפי שמידלתי אותו. ובמקרה הפרטי, שבו הפרש צריך לסיים באותה משבצת שבה התחיל, מחפשים מעגל המילטון.

כמו שראינו [[euler-and-hamilton/18-hamiltonian-cycle-and-path#18.2 בעיות שקשות מדי למחשב|בפרק 18.2]], מציאת מסלול המילטון בגרף כללי היא בעיה NP־שלמה: אין לה אלגוריתם פולינומיאלי ידוע, ואף אחד גם לא הוכיח שאין. אבל כאן אנחנו לא בגרף כללי. זה גרף שהמבנה שלו מאוד מובהק, ועל גרפים כאלה הבעיה דווקא כן פתירה ביעילות. הפתרון הזה פשוט לא פתרון שמעניין לדבר עליו בקורס שלנו.

(אגב, גם בגרף כזה לא תמיד יש פתרון: בלוח $5 \times 5$ אין מסלול מעגלי של צעדי פרש שמבקר בכל המשבצות בדיוק פעם אחת, אבל יש מסלול שאינו מעגלי. אם זה מעניין אתכם, המסלול נראה [ככה](https://commons.wikimedia.org/wiki/File:Knights-Tour-Animation.gif)).

## 19.5 תרגיל: החלפת פרשים

נתון לוח $3 \times 3$, שעליו מונחים 4 פרשים, 2 כחולים ו־2 כתומים, בפינות הלוח: הכחולים בשתי הפינות העליונות והכתומים בשתי הפינות התחתונות.

[!שאלה]
האם אפשר להחליף את המקומות של הפרשים הכחולים והכתומים בעזרת צעדי פרש בלבד, כשאסור ש־2 כלים יהיו בו־זמנית על אותה משבצת? אם לא, הוכיחו שאי־אפשר.

[!תשובה]
נתחיל מציור של המצב ההתחלתי. הנה הלוח, כשהמשבצות ממוספרות לפי שורות, מלמעלה למטה. הפרשים הכחולים עומדים במשבצות 1 ו־3, והכתומים ב־7 וב־9:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="130" height="130" viewBox="-11 -11 130 130" role="img" aria-label="matrix"><g class="sk-under"><rect class="cellfill" style="fill:#3280ff;fill-opacity:1" x="0" y="0" width="36" height="36"/><rect class="cellfill" style="fill:#3280ff;fill-opacity:1" x="72" y="0" width="36" height="36"/><rect class="cellfill" style="fill:#fc7100;fill-opacity:1" x="0" y="72" width="36" height="36"/><rect class="cellfill" style="fill:#fc7100;fill-opacity:1" x="72" y="72" width="36" height="36"/></g><g class="sk-bg"><path class="grid" d="M36,0V108M72,0V108M0,36H108M0,72H108"/><rect class="frame" x="0" y="0" width="108" height="108" rx="5"/></g><g class="sk-edge"></g><g class="sk-node"><text class="label ink-dark" x="18" y="18" dy=".35em" text-anchor="middle">1</text><text class="label" x="54" y="18" dy=".35em" text-anchor="middle">2</text><text class="label ink-dark" x="90" y="18" dy=".35em" text-anchor="middle">3</text><text class="label" x="18" y="54" dy=".35em" text-anchor="middle">4</text><text class="label" x="54" y="54" dy=".35em" text-anchor="middle">5</text><text class="label" x="90" y="54" dy=".35em" text-anchor="middle">6</text><text class="label ink-dark" x="18" y="90" dy=".35em" text-anchor="middle">7</text><text class="label" x="54" y="90" dy=".35em" text-anchor="middle">8</text><text class="label ink-dark" x="90" y="90" dy=".35em" text-anchor="middle">9</text></g><g class="sk-fg"></g></svg></figure>

עכשיו נמדל את הבעיה לגרף. בגרף יש קודקוד לכל משבצת, וקשת בין שתי משבצות אם פרש יכול לעבור מזו לזו. הקודקודים הכחולים הם המשבצות של הפרשים הכחולים, והקודקודים הכתומים הם המשבצות של הפרשים הכתומים:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="206" height="202" viewBox="-27 -27 206 202" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M17.1,8.3L134.9,65.7"/><path class="edge" d="M8.7,16.9L67.3,131.1"/><path class="edge" d="M67.3,16.9L8.7,131.1"/><path class="edge" d="M84.7,16.9L143.3,131.1"/><path class="edge" d="M134.9,8.3L17.1,65.7"/><path class="edge" d="M143.3,16.9L84.7,131.1"/><path class="edge" d="M17.1,82.3L134.9,139.7"/><path class="edge" d="M134.9,82.3L17.1,139.7"/></g><g class="sk-node"><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="0" cy="0" r="17"/><text class="label ink-dark" x="0" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">6</text><circle class="node" cx="76" cy="148" r="17"/><text class="label" x="76" y="148" dy=".35em" text-anchor="middle">8</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">2</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="0" cy="148" r="17"/><text class="label ink-dark" x="0" y="148" dy=".35em" text-anchor="middle">7</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="152" cy="148" r="17"/><text class="label ink-dark" x="152" y="148" dy=".35em" text-anchor="middle">9</text><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="152" cy="0" r="17"/><text class="label ink-dark" x="152" y="0" dy=".35em" text-anchor="middle">3</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">4</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">5</text></g><g class="sk-fg"></g></svg></figure>

תסתכלו על הגרף. קודם כול, משבצת 5, זו שבאמצע הלוח, מבודדת: מהמשבצת האמצעית כל צעד פרש יוצא מהלוח, ולכן אין לה אף שכן. אף פרש לא יגיע אליה ואף פרש לא ייצא ממנה, אז אפשר לשכוח ממנה. בשאר 8 הקודקודים לכל קודקוד יש בדיוק שני שכנים, והם יוצרים מעגל אחד באורך 8. בציור הקשתות מצטלבות רק כי הקודקודים מסודרים כמו המשבצות בלוח. אבל אם הולכים לאורך הקשתות, מקודקוד 1 עוברים בכל הקודקודים ואז חוזרים ל־1, בסדר הזה:

$$
1 \to 6 \to 7 \to 2 \to 9 \to 4 \to 3 \to 8 \to 1
$$

בואו נצייר את אותו גרף שוב, הפעם כשהקודקודים מסודרים לפי המעגל, ואז רואים שהוא באמת טבעת. שימו לב שהציור הזה יכול לבלבל: הכחולים יושבים בו בצד שמאל והכתומים בצד ימין, למרות שבלוח הכחולים הם למעלה והכתומים למטה. זה רק סידור הקודקודים בציור. כדי לא להתבלבל, סימנתי את היעד של כל צבע: עיגול מקווקו סביב קודקוד אומר שבסוף צריך לעמוד שם פרש בצבע של העיגול. כלומר הכחולים צריכים להגיע ל־7 ול־9, והכתומים ל־1 ול־3:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="216" height="212" viewBox="-32 -32 216 212" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M19,0L57,0"/><path class="edge" d="M0,19L0,55"/><path class="edge" d="M152,55L152,19"/><path class="edge" d="M152,93L152,129"/><path class="edge" d="M19,148L57,148"/><path class="edge" d="M0,129L0,93"/><path class="edge" d="M95,148L133,148"/><path class="edge" d="M95,0L133,0"/></g><g class="sk-node"><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="0" cy="0" r="17"/><text class="label ink-dark" x="0" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">6</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">8</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">2</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="152" cy="0" r="17"/><text class="label ink-dark" x="152" y="0" dy=".35em" text-anchor="middle">7</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="152" cy="148" r="17"/><text class="label ink-dark" x="152" y="148" dy=".35em" text-anchor="middle">9</text><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="0" cy="148" r="17"/><text class="label ink-dark" x="0" y="148" dy=".35em" text-anchor="middle">3</text><circle class="node" cx="76" cy="148" r="17"/><text class="label" x="76" y="148" dy=".35em" text-anchor="middle">4</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">5</text></g><g class="sk-fg"><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="0" r="22"/></g><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="148" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="0" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="148" r="22"/></g></g></svg></figure>

כשמסתכלים על הגרף הזה, קל לראות שההתשובה היא כן, אפשר. והרעיון הוא מאוד פשוט: נסובב את כל הפרשים יחד לאורך המעגל, כולם באותו כיוון, עד שכל פרש מגיע לפינה שמולו.

בהתחלה הפרשים יושבים על המעגל כך: 1 כחול, 6 ריק, 7 כתום, 2 ריק, 9 כתום, 4 ריק, 3 כחול, 8 ריק. כלומר בין כל שני פרשים שכנים על המעגל יש בדיוק משבצת ריקה אחת. לכן אני יכולה להזיז כל פרש צעד אחד קדימה, ואף פרש לא מפריע לאף פרש, כי כל משבצות היעד ריקות. אחרי שכולם זזו צעד אחד, שוב יש בין כל שני פרשים בדיוק משבצת ריקה אחת, ואפשר לעשות את זה שוב.

הנה ארבעת הסיבובים. בכל סיבוב אני מזיזה את כל ארבעת הפרשים צעד אחד קדימה בו־זמנית, בכיוון השעון. בפועל פרשים זזים אחד אחרי השני, אבל כאן הסדר לא משנה, כי כל משבצות היעד ריקות, ולכן אפשר לצייר סיבוב שלם בתמונה אחת. הקשתות הצבועות הן הצעדים של הסיבוב, כל אחת בצבע הפרש שזז, והעיגולים המקווקווים מזכירים את היעד של כל צבע:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="876" height="239" viewBox="-10 -10 876 239" role="img" aria-label="row"><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(22 48.3)"><g class="kx" style="--accent:#3280ff"><path class="edge bold col" d="M19,0L57,0"/></g><path class="edge" d="M0,19L0,55"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M152,55L152,19"/></g><path class="edge" d="M152,93L152,129"/><path class="edge" d="M19,148L57,148"/><g class="kx" style="--accent:#3280ff"><path class="edge bold col" d="M0,129L0,93"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M95,148L133,148"/></g><path class="edge" d="M95,0L133,0"/></g><g transform="translate(242 48.3)"><path class="edge" d="M19,0L57,0"/><g class="kx" style="--accent:#3280ff"><path class="edge bold col" d="M0,19L0,55"/></g><path class="edge" d="M152,55L152,19"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M152,93L152,129"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M19,148L57,148"/></g><path class="edge" d="M0,129L0,93"/><path class="edge" d="M95,148L133,148"/><g class="kx" style="--accent:#3280ff"><path class="edge bold col" d="M95,0L133,0"/></g></g><g transform="translate(462 48.3)"><g class="kx" style="--accent:#3280ff"><path class="edge bold col" d="M19,0L57,0"/></g><path class="edge" d="M0,19L0,55"/><g class="kx" style="--accent:#3280ff"><path class="edge bold col" d="M152,55L152,19"/></g><path class="edge" d="M152,93L152,129"/><path class="edge" d="M19,148L57,148"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M0,129L0,93"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M95,148L133,148"/></g><path class="edge" d="M95,0L133,0"/></g><g transform="translate(682 48.3)"><path class="edge" d="M19,0L57,0"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M0,19L0,55"/></g><path class="edge" d="M152,55L152,19"/><g class="kx" style="--accent:#3280ff"><path class="edge bold col" d="M152,93L152,129"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M19,148L57,148"/></g><path class="edge" d="M0,129L0,93"/><path class="edge" d="M95,148L133,148"/><g class="kx" style="--accent:#3280ff"><path class="edge bold col" d="M95,0L133,0"/></g></g></g><g class="sk-node"><g transform="translate(22 48.3)"><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="76" cy="0" r="17"/><text class="label ink-dark" x="76" y="0" dy=".35em" text-anchor="middle">6</text><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="0" cy="74" r="17"/><text class="label ink-dark" x="0" y="74" dy=".35em" text-anchor="middle">8</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="152" cy="74" r="17"/><text class="label ink-dark" x="152" y="74" dy=".35em" text-anchor="middle">2</text><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">7</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">9</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">3</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="76" cy="148" r="17"/><text class="label ink-dark" x="76" y="148" dy=".35em" text-anchor="middle">4</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">5</text></g><g transform="translate(242 48.3)"><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="0" cy="0" r="17"/><text class="label ink-dark" x="0" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">6</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">8</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">2</text><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="152" cy="0" r="17"/><text class="label ink-dark" x="152" y="0" dy=".35em" text-anchor="middle">7</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="152" cy="148" r="17"/><text class="label ink-dark" x="152" y="148" dy=".35em" text-anchor="middle">9</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="0" cy="148" r="17"/><text class="label ink-dark" x="0" y="148" dy=".35em" text-anchor="middle">3</text><circle class="node" cx="76" cy="148" r="17"/><text class="label" x="76" y="148" dy=".35em" text-anchor="middle">4</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">5</text></g><g transform="translate(462 48.3)"><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="76" cy="0" r="17"/><text class="label ink-dark" x="76" y="0" dy=".35em" text-anchor="middle">6</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="0" cy="74" r="17"/><text class="label ink-dark" x="0" y="74" dy=".35em" text-anchor="middle">8</text><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="152" cy="74" r="17"/><text class="label ink-dark" x="152" y="74" dy=".35em" text-anchor="middle">2</text><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">7</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">9</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">3</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="76" cy="148" r="17"/><text class="label ink-dark" x="76" y="148" dy=".35em" text-anchor="middle">4</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">5</text></g><g transform="translate(682 48.3)"><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="0" cy="0" r="17"/><text class="label ink-dark" x="0" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">6</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">8</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">2</text><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="152" cy="0" r="17"/><text class="label ink-dark" x="152" y="0" dy=".35em" text-anchor="middle">7</text><circle class="node bold opaque" style="fill:#3280ff;fill-opacity:1" cx="152" cy="148" r="17"/><text class="label ink-dark" x="152" y="148" dy=".35em" text-anchor="middle">9</text><circle class="node bold opaque" style="fill:#fc7100;fill-opacity:1" cx="0" cy="148" r="17"/><text class="label ink-dark" x="0" y="148" dy=".35em" text-anchor="middle">3</text><circle class="node" cx="76" cy="148" r="17"/><text class="label" x="76" y="148" dy=".35em" text-anchor="middle">4</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">5</text></g></g><g class="sk-fg"><g transform="translate(22 48.3)"><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="0" r="22"/></g><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="148" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="0" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="148" r="22"/></g><text class="title" direction="rtl" text-anchor="start"><tspan x="174" y="-40.1" dy=".35em">סיבוב 1</tspan></text></g><g transform="translate(242 48.3)"><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="0" r="22"/></g><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="148" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="0" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="148" r="22"/></g><text class="title" direction="rtl" text-anchor="start"><tspan x="174" y="-40.1" dy=".35em">סיבוב 2</tspan></text></g><g transform="translate(462 48.3)"><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="0" r="22"/></g><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="148" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="0" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="148" r="22"/></g><text class="title" direction="rtl" text-anchor="start"><tspan x="174" y="-40.1" dy=".35em">סיבוב 3</tspan></text></g><g transform="translate(682 48.3)"><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="0" r="22"/></g><g class="kx" style="--accent:#3280ff"><circle class="group bold" cx="152" cy="148" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="0" r="22"/></g><g class="kx" style="--accent:#fc7100"><circle class="group bold" cx="0" cy="148" r="22"/></g><text class="title" direction="rtl" text-anchor="start"><tspan x="174" y="-40.1" dy=".35em">סיבוב 4</tspan></text></g></g></svg></figure>

אחרי 4 סיבובים, כלומר 16 צעדי פרש בסך הכול (4 פרשים כפול 4 צעדים), כל פרש עבר חצי מהמעגל ועומד בפינה שמולו באלכסון. הכחולים נמצאים עכשיו ב־9 וב־7, שבהם עמדו הכתומים, והכתומים ב־3 וב־1, שבהם עמדו הכחולים. החלפנו.

**16 הוא גם המינימום.** בסוף הפרשים צריכים לעמוד בארבע הפינות, באותו סדר מעגלי שבו התחילו, כי אי־אפשר לעקוף. עם הצבעים שצריך, זה אפשרי רק אם כל פרש מגיע לפינה שמולו, במרחק 4 על המעגל. ולכן כל פרש צריך לפחות 4 צעדים, ובסך הכול לפחות 16.

## 19.6 תרגיל: Find-Circuit מקודקוד מיוחד

יהי $G$ גרף קשיר, לא מכוון ופשוט. נניח ש־$G$ אוילריאני, כלומר יש בו מעגל אוילר, ובנוסף קיים קודקוד $v$ שנמצא על כל מעגל פשוט של $G$.

[!שאלה]
הוכיחו שכל הפעלה של הפונקציה `Find-Circuit` החל מהקודקוד $v$ תחזיר מעגל אוילר, בלי תלות בסדר הביקור בקשתות.

[!תשובה]
**מה צריך להוכיח?** `Find-Circuit` שמופעלת מ־$v$ מחזירה מעגל $L$ שמתחיל ונגמר ב־$v$ ועובר בכל קשת לכל היותר פעם אחת. את זה כבר הוכחנו [[euler-and-hamilton/16-euler-circuit#16.7 הוכחת הנכונות|בפרק 16.7]], בתנאי שכל הדרגות זוגיות, וכאן הן זוגיות כי $G$ אוילריאני ([[euler-and-hamilton/16-euler-circuit#16.3 הכיוון הקל|פרק 16.3]]). לכן $L$ הוא מעגל אוילר בדיוק כשהוא עובר בכל הקשתות, כלומר כשבסוף הריצה **לא נשארה אף קשת לא מסומנת**.

ובדרך כלל זה בדיוק מה שלא מובטח. [[euler-and-hamilton/16-euler-circuit#16.4 הפונקציה Find-Circuit|בפרק 16.4]] הפונקציה נתקעה ופספסה שלוש קשתות, ולכן היינו צריכים את [[euler-and-hamilton/16-euler-circuit#16.5 האלגוריתם EULER|האלגוריתם EULER]] שמדביק אוזניים. אז מה מיוחד ב־$v$, שאם מתחילים ממנו אין אוזניים להדביק? התשובה בשלושה צעדים:

1. `Find-Circuit` נעצרת רק ב־$v$, ולכן כשהיא נעצרת, כל הקשתות של $v$ מסומנות.
2. בקשתות שנשארו לא מסומנות, לכל קודקוד יש מספר זוגי של קשתות.
3. אבל הקשתות שנשארו לא נוגעות ב־$v$, ובגרף בלי $v$ אין מעגלים. בגרף בלי מעגלים, אם יש בו קשת, יש קודקוד שיש לו קשת אחת בדיוק, ו־1 הוא לא מספר זוגי. סתירה, ולכן לא נשארה אף קשת.

בואו נעבור על זה לאט, על גרף קטן.

---

**הגרף שנעבוד איתו.** משולש ($v, a, b$) וריבוע ($v, c, d, e$) שחולקים את הקודקוד $v$. הגרף קשיר, הדרגה של $v$ היא 4 והדרגה של כל קודקוד אחר היא 2, ולכן הוא אוילריאני. יש בו רק שני מעגלים פשוטים, המשולש והריבוע, ו־$v$ נמצא על שניהם. זה בדיוק המצב של התרגיל. מימין אותו גרף אחרי שמוחקים ממנו את $v$ ואת הקשתות שלו. שם צבעתי בכחול את ה**עלים (Leaves)**, כלומר הקודקודים שיש להם קשת אחת בלבד.

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="604" height="229" viewBox="-10 -10 604 229" role="img" aria-label="row"><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(17 43.3)"><path class="edge" d="M62.4,60.7L13.6,13.3"/><path class="edge" d="M62.4,87.3L13.6,134.7"/><path class="edge" d="M89.6,60.7L138.4,13.3"/><path class="edge" d="M89.6,87.3L138.4,134.7"/><path class="edge" d="M0,19L0,129"/><path class="edge" d="M165.6,13.3L214.4,60.7"/><path class="edge" d="M214.4,87.3L165.6,134.7"/></g><g transform="translate(339 43.3)"><path class="edge" d="M0,19L0,129"/><path class="edge" d="M165.6,13.3L214.4,60.7"/><path class="edge" d="M214.4,87.3L165.6,134.7"/></g></g><g class="sk-node"><g transform="translate(17 43.3)"><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">v</text></g><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">d</text></g><g transform="translate(339 43.3)"><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">b</text></g><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">c</text></g><circle class="node" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">d</text><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">e</text></g></g></g><g class="sk-fg"><g transform="translate(17 43.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G</tspan></text></g><g transform="translate(339 43.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G − v</tspan></text></g></g></svg></figure>

**מה הנתון על $v$ אומר?** אם ב־$G - v$ היה מעגל, הוא היה מעגל פשוט של $G$ שלא עובר ב־$v$, וזה אסור. לכן ל־$G - v$ אין מעגלים, כלומר הוא יער ([[graph-concepts/08-paths-cycles-connectivity#8.6 גרפים מיוחדים|בנושא 3, בפרק 8.6]]). בציור זה ברור: אחרי שמוחקים את $v$ נשארו שני עצים, קשת אחת ($a$ ו־$b$) ומסלול אחד ($c$, $d$ ו־$e$). ביערות יש תמיד עלים, ואת זה נשתמש בהמשך.

> [!למה] טענת עזר
> יהי $G$ גרף לא מכוון ופשוט שאין בו מעגלים, ויש בו לפחות קשת אחת.
>
> קיים ב־$G$ קודקוד שדרגתו בדיוק 1.

ובעברית פשוטה: גרף בלי מעגלים לא יכול להיות "סגור" מכל הצדדים. תמיד יש קודקוד שתלוי על קשת אחת בלבד, כמו עלה על ענף.

> [!הוכחה] הוכחה
> נבחר מסלול פשוט $P = (p_0, p_1, \ldots, p_k)$ שהוא הארוך ביותר בגרף. יש בגרף קשת, ולכן $k \ge 1$. נראה שלקודקוד $p_0$ אין שכן חוץ מ־$p_1$. נניח בשלילה שיש לו עוד שכן $x$.
>
> - אם $x$ לא נמצא על $P$, אפשר להאריך את המסלול ל־$(x, p_0, p_1, \ldots, p_k)$, בסתירה לכך ש־$P$ הארוך ביותר.
> - אם $x$ נמצא על $P$, אז $x = p_i$ עבור $i \ge 2$ ($x$ הוא לא $p_0$, כי אין לולאות עצמיות, ולא $p_1$, לפי הבחירה שלו). אז $(p_0, p_1, \ldots, p_i, p_0)$ הוא מעגל, בסתירה לכך שאין בגרף מעגלים.
>
> לכן הדרגה של $p_0$ היא 1.

---

**שלב 1: איפה `Find-Circuit` נעצרת?** נריץ אותה מ־$v$. נניח שהיא יוצאת קודם למשולש: $v \to a \to b \to v$. אחרי שלוש הקשתות האלה היא שוב ב־$v$, אבל ל־$v$ עוד נשארו שתי קשתות לא מסומנות, אלה של הריבוע. הפונקציה נעצרת רק כשהקודקוד הנוכחי נשאר בלי קשתות לא מסומנות, ולכן היא ממשיכה: $v \to c \to d \to e \to v$. עכשיו כל הקשתות של $v$ מסומנות, ורק עכשיו היא נעצרת. הקשתות המסומנות בירוק:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="584" height="229" viewBox="-10 -10 584 229" role="img" aria-label="row"><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(17 43.3)"><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M62.4,60.7L13.6,13.3"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M62.4,87.3L13.6,134.7"/></g><path class="edge" d="M89.6,60.7L138.4,13.3"/><path class="edge" d="M89.6,87.3L138.4,134.7"/><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M0,19L0,129"/></g><path class="edge" d="M165.6,13.3L214.4,60.7"/><path class="edge" d="M214.4,87.3L165.6,134.7"/></g><g transform="translate(319 43.3)"><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M62.4,60.7L13.6,13.3"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M62.4,87.3L13.6,134.7"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M89.6,60.7L138.4,13.3"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M89.6,87.3L138.4,134.7"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M0,19L0,129"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M165.6,13.3L214.4,60.7"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M214.4,87.3L165.6,134.7"/></g></g></g><g class="sk-node"><g transform="translate(17 43.3)"><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">v</text></g><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">d</text></g><g transform="translate(319 43.3)"><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">v</text></g><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">d</text></g></g><g class="sk-fg"><g transform="translate(17 43.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">L = (v, a, b, v)</tspan></text></g><g transform="translate(319 43.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">L = (v, a, b, v, c, d, e, v)</tspan></text></g></g></svg></figure>

בציור השמאלי הפונקציה חזרה ל־$v$ ועדיין לא נעצרת, כי נשארו לו קשתות. בציור הימני היא נעצרת. וזה לא תלוי בסדר: לפי [[euler-and-hamilton/16-euler-circuit#16.7 הוכחת הנכונות|הטענה מפרק 16.7]], הפונקציה נעצרת תמיד בקודקוד שממנו התחילה, כלומר ב־$v$, ובקודקוד נעצרים רק כשכל הקשתות שלו מסומנות. לכן בכל ריצה, **כשהפונקציה נעצרת כל הקשתות של $v$ מסומנות**.

**שלב 2: מה נשאר בסוף?** נקרא ל־$R$ לקבוצת הקשתות שנשארו לא מסומנות בסוף הריצה. בדוגמה שלנו היא ריקה, אבל את זה אנחנו רוצים להוכיח לכל גרף כזה, ולכן נבדוק מה אפשר להגיד על $R$ בלי לדעת מה יש בה. נספור קשתות מסומנות בכל קודקוד: כל פעם ש־$L$ עובר דרך קודקוד, הוא מסמן שתי קשתות שנוגעות בו, אחת בכניסה ואחת ביציאה. גם ב־$v$ יוצא מספר זוגי: הצעד הראשון (יציאה) והצעד האחרון (כניסה) מסמנים יחד עוד שתי קשתות, כי $L$ סגור. לכן בכל קודקוד מספר הקשתות המסומנות זוגי. גם הדרגה ב־$G$ זוגית, ולכן גם ההפרש ביניהן, כלומר מספר הקשתות של $R$ בקודקוד, זוגי.

**שלב 3: למה $R$ ריקה?** נניח בשלילה שלא. הקשתות של $R$ לא נוגעות ב־$v$ (שלב 1), ולכן כולן קשתות של $G - v$. ל־$G - v$ אין מעגלים, ולכן גם לגרף שנוצר מהקשתות של $R$ אין מעגלים. לפי טענת העזר יש בו קודקוד שיש לו בדיוק קשת אחת של $R$. אבל לכל קודקוד מספר זוגי של קשתות של $R$ (שלב 2), ו־1 הוא לא זוגי. סתירה.

כדי להבין מה הנתון על $v$ בעצם מונע, הנה גרף שבו הוא לא מתקיים: שני משולשים שחולקים את הקודקוד $p$, ו־$v$ הוא קודקוד של אחד מהם בלבד. הגרף אוילריאני, אבל $v$ לא נמצא על המעגל הפשוט $p, r, s$. אם `Find-Circuit` מתחילה ב־$v$ והולכת $v \to p \to q \to v$, היא נעצרת ב־$v$, וכל הקשתות של $v$ מסומנות. אבל המשולש $p, r, s$ נשאר בחוץ:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="358" height="229" viewBox="-27 -53.2 358 229" role="img" aria-label="L = (v, p, q, v)"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M17.1,8.3L134.9,65.7"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M0,19L0,129"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M134.9,82.3L17.1,139.7"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M169.1,65.7L286.9,8.3"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M169.1,82.3L286.9,139.7"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M304,19L304,129"/></g></g><g class="sk-node"><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">v</text></g><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">p</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">q</text><circle class="node" cx="304" cy="0" r="17"/><text class="label" x="304" y="0" dy=".35em" text-anchor="middle">r</text><circle class="node" cx="304" cy="148" r="17"/><text class="label" x="304" y="148" dy=".35em" text-anchor="middle">s</text></g><g class="sk-fg"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">L = (v, p, q, v)</tspan></text></g></svg></figure>

זה בדיוק הדבר שהוכחנו שלא יכול לקרות כשהנתון על $v$ מתקיים. מה שנשאר, $R$, הוא גרף שכל הדרגות בו זוגיות ו־$v$ לא נוגע בו, ולכן הוא חייב להכיל מעגל שלא עובר ב־$v$. בגרף שלנו, שבו $v$ נמצא על כל מעגל פשוט, אין מעגל כזה.

> [!הוכחה] הוכחה
> נריץ את `Find-Circuit` מ־$v$, בכל סדר ביקור שהוא, ונסמן ב־$R$ את הקשתות שנשארו לא מסומנות בסוף. $L$ מתחיל ונגמר ב־$v$ ועובר בכל קשת לכל היותר פעם אחת ([[euler-and-hamilton/16-euler-circuit#16.7 הוכחת הנכונות|פרק 16.7]]), ולכן הוא מעגל אוילר אמ"ם $R$ ריקה.
>
> 1. **ל־$v$ אין קשתות ב־$R$.** הפונקציה נעצרת ב־$v$, ונעצרים רק בקודקוד שאין לו קשתות לא מסומנות.
> 2. **בכל קודקוד מספר זוגי של קשתות של $R$.** כל מעבר של $L$ בקודקוד מסמן שתי קשתות שלו, וגם ההתחלה והסוף של $L$ ב־$v$ מסמנים יחד שתי קשתות. לכן מספר הקשתות המסומנות בכל קודקוד זוגי, וכמו הדרגה ב־$G$, גם ההפרש ביניהן זוגי.
> 3. **נניח בשלילה ש־$R$ לא ריקה.** לפי 1, $R$ היא תת־גרף של $G - v$. $v$ נמצא על כל מעגל פשוט של $G$, ולכן אין ב־$G - v$ מעגל, ואז גם ב־$R$ אין מעגל. לפי טענת העזר יש ב־$R$ קודקוד שיש לו בדיוק קשת אחת של $R$, בסתירה ל־2.
>
> לכן $R$ ריקה, ו־$L$ הוא מעגל אוילר.

שימו לב שבשום מקום בהוכחה לא התייחסנו לאיזו קשת `Find-Circuit` בחרה בכל צעד. הטענה מפרק 16.7 נכונה לכל ריצה, ולכן גם המסקנה נכונה לכל ריצה, וזה בדיוק ה"בלי תלות בסדר הביקור בקשתות" שבשאלה.

---

**ולמה חייבים להתחיל דווקא ב־$v$?** כי הנתון על $v$ לבדו לא מספיק. נחזור לגרף $G$ שלנו (המשולש והריבוע) ונתחיל מ־$a$: $a \to v \to b \to a$. כל הקשתות של $a$ מסומנות, ולכן הפונקציה נעצרת ב־$a$, בזמן שב־$v$ עוד נשארו שתי קשתות לא מסומנות והריבוע כולו נשאר בחוץ (באדום). שלב 1 נכשל: הפונקציה נעצרה בקודקוד שהוא לא $v$, ולכן אין ערובה ש־$v$ מוצה.

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="282" height="229" viewBox="-27 -53.2 282 229" role="img" aria-label="L = (a, v, b, a)"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M62.4,60.7L13.6,13.3"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M62.4,87.3L13.6,134.7"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M89.6,60.7L138.4,13.3"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M89.6,87.3L138.4,134.7"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M0,19L0,129"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M165.6,13.3L214.4,60.7"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M214.4,87.3L165.6,134.7"/></g></g><g class="sk-node"><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">v</text></g><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">d</text></g><g class="sk-fg"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">L = (a, v, b, a)</tspan></text></g></svg></figure>

מ־$a$ יש גם ריצות שמצליחות, למשל אם מ־$v$ הולכים קודם לריבוע. אבל כדי שהטענה תהיה נכונה לכל סדר ביקור, צריך שכל הריצות יצליחו, ולכן ההתחלה ב־$v$ היא לא פרט טכני אלא החלק החשוב בתרגיל.

## 19.7 תרגיל: הסיור במוזיאון

יש מוזיאון. הוא מבנה אחד. התמונות במוזיאון תלויות במסדרונות. בכל מסדרון יש תמונות שתלויות בשני הצדדים. אני רוצה לראות את כל התמונות באופן הבא:

- לעבור בכל מסדרון בדיוק פעמיים, פעם לכל כיוון. (נניח שהמסדרון רחב, וכשאני מסתכלת על התמונות בצד אחד, אני לא יכולה לראות את התמונות שבצד השני. אז מתישהו במהלך הטיול אני רוצה ללכת לאורך הקיר הימני ולהתבונן היטב בתמונות שבו, ומתישהו לאורך הקיר השמאלי.)
- לחזור בסיום לנקודת ההתחלה, כי מאיפה שנכנסתי למוזיאון, משם אני רוצה גם לצאת.

[!שאלה]
באילו תנאים זה אפשרי? כיצד נמצא את הסיור?

[!תשובה]
אין לי פה גרף, חברים. יש לי מוזיאון. ולכן אם אנחנו רוצים למדל את המוזיאון לגרף, אנחנו צריכים להגיד במפורש מה זה הקשתות ומה זה הקודקודים. 

- **הקשתות:** הקשתות עם כיוון (כלומר הגרף מכוון). כל מסדרון ממודל לשתי קשתות אנטי־מקבילות. אם יש לי מסדרון בין שתי נקודות, $A$ ו־$B$, עם תמונות משני הצדדים, אני ממדלת אותו לקשת מ־$A$ ל־$B$ ולקשת מ־$B$ ל־$A$.
- **הקודקודים:** הקודקודים הם קירות, כלומר מקומות שבהם מסדרון נגמר (כולל פתח הכניסה), והצטלבויות של כמה מסדרונות.

עכשיו בואו נסתכל על קודקוד. אם הקודקוד הוא קיר, כלומר סוף של מסדרון, מחובר אליו מסדרון אחד בדיוק. המסדרון הזה ממודל לשתי קשתות, ולכן דרגת הכניסה שלו היא 1 ודרגת היציאה שלו היא 1. ואם הקודקוד הוא הצטלבות של כמה מסדרונות, כל אחד מהמסדרונות ממודל לשתי קשתות אנטי־מקבילות, ולכן מספר הכניסות ומספר היציאות שווים, ושניהם שווים למספר המסדרונות.

כלומר, קיבלתי גרף מכוון שבו לכל קודקוד תמיד מתקיים $d_{in} = d_{out}$. ובנוסף, המוזיאון הוא מבנה אחד, ולכן הגרף קשיר (ומכיוון שכל מסדרון אפשר ללכת בשני הכיוונים, הוא אפילו קשיר חזק). זו בדיוק ההגדרה [[euler-and-hamilton/16-euler-circuit#16.2 המשפט|מפרק 16.2]]: הגרף אוילריאני, ויש בו מעגל אוילר מכוון. ולכן זה תמיד אפשרי.

**איך מוצאים את הסיור?** פשוט מפעילים את האלגוריתם של מעגל אוילר, כמובן בגרסה של הגרף המכוון, שהיא פשוטה יותר (בלי `twin`, כמו ש[[euler-and-hamilton/16-euler-circuit#16.11 גרף מכוון|ראינו בפרק 16.11]]). מוצאים את מעגל אוילר, שמתחיל ונגמר בנקודת ההתחלה, לצורך העניין בפתח המוזיאון, וסיימנו.
