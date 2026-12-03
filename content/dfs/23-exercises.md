---
title: "תרגילים"
group: "חיפוש עומק בגרף (DFS)"
topic: 6
aliases: ["dfs/25-exercises"]
---

## 23.1 תרגיל: המבוך

נסתכל על מבוך שבנוי משני דברים:

1. חדרים.
2. מסדרונות שמחברים בין חדרים.

לכל מבוך מתאים גרף: הקודקודים הם החדרים, ויש קשת בין שני חדרים אם יש ביניהם מסדרון. המסדרונות דו־כיווניים, כלומר אפשר ללכת בהם לשני הכיוונים, ולכן הגרף **לא מכוון**.

נניח שהרצנו DFS על מבוך מסוים, וקיבלנו את עץ ה־DFS הבא (קשתות העץ בירוק, כמו בכל הציורים עד עכשיו):

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="206" height="377" viewBox="-27 -53.2 206 377" role="img" aria-label="עץ ה־DFS של המבוך"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M76,19L76,55"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M76,93L76,129"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M62.4,161.3L13.6,208.7"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M89.6,161.3L138.4,208.7"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M0,241L0,277"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M152,241L152,277"/></g></g><g class="sk-node"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">r</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="76" cy="148" r="17"/><text class="label" x="76" y="148" dy=".35em" text-anchor="middle">w</text><circle class="node" cx="0" cy="222" r="17"/><text class="label" x="0" y="222" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="0" cy="296" r="17"/><text class="label" x="0" y="296" dy=".35em" text-anchor="middle">u</text><circle class="node" cx="152" cy="296" r="17"/><text class="label" x="152" y="296" dy=".35em" text-anchor="middle">v</text></g><g class="sk-fg"><text class="title" direction="rtl" text-anchor="start"><tspan x="169" y="-35.1" dy=".35em">עץ ה־DFS של המבוך</tspan></text></g></svg></figure>

אחרי הסריקה נחסמו החדרים $r$, $a$ ו־$w$.

[!שאלה]
האם ייתכן שאחרי החסימה אפשר להגיע מהחדר $u$ לחדר $v$ (באמצעות קשתות שאינן בעץ)?

[!תשובה]
**לא, זה לא ייתכן**, ולא משנה איך בדיוק נראה המבוך.

קודם כול, בואו נבין מה בכלל שואלים. את המבוך עצמו **לא** קיבלנו. קיבלנו רק את עץ ה־DFS, כלומר את המסדרונות שדרכם ה־DFS גילה חדרים חדשים. במבוך יכולים להיות עוד הרבה מסדרונות שלא רואים בציור: כל הקשתות שאינן בעץ. בעץ עצמו, הדרך היחידה מ־$u$ ל־$v$ עוברת ב־$w$, והוא חסום. אז השאלה היא: אולי יש מסדרון "עוקף", שאינו בעץ, שמאפשר לעבור מהענף של $b$ לענף של $c$ בלי לעבור ב־$r$, ב־$a$ או ב־$w$?

**מה אנחנו יודעים על הקשתות שאינן בעץ?** הגרף לא מכוון, ו[[dfs/22-edge-classification|בסוף חלק 22]] ראינו שבגרף לא מכוון יש רק קשתות עץ וקשתות חוזרות. קשת עץ מחברת קודקוד להורה שלו, וקשת חוזרת מחברת קודקוד לאב קדמון שלו. כלומר, **כל מסדרון במבוך מחבר חדר לאחד מהאבות הקדמונים שלו בעץ**. מסדרון "הצידה", בין שני חדרים שאף אחד מהם אינו אב קדמון של השני, לא ייתכן.

ועכשיו נסתכל על שני הענפים. $b$ ו־$c$ הם אחים: שניהם ילדים של $w$, ואף אחד מהם אינו אב קדמון של השני. לכן אין מסדרון בין $b$ ל־$c$. ומאותה סיבה אין מסדרון בין $u$ ל־$v$, בין $u$ ל־$c$ ובין $b$ ל־$v$. בציור הענף של $b$ בכחול, הענף של $c$ בכתום, והמסדרונות שלא ייתכנו מסומנים ב־X (לשני האלכסוניים יש X משותף, בנקודה שבה הם נחתכים):

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="206" height="350" viewBox="-27 -27 206 350" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M76,19L76,55"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M76,93L76,129"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M62.4,161.3L13.6,208.7"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M89.6,161.3L138.4,208.7"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M0,241L0,277"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M152,241L152,277"/></g><g class="faded"><path class="edge dashed" d="M19,222L133,222"/></g><g class="faded"><path class="edge dashed" d="M19,296L133,296"/></g><g class="faded"><path class="edge dashed" d="M17.1,230.3L134.9,287.7"/></g><g class="faded"><path class="edge dashed" d="M17.1,287.7L134.9,230.3"/></g></g><g class="sk-node"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">r</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="76" cy="148" r="17"/><text class="label" x="76" y="148" dy=".35em" text-anchor="middle">w</text><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="0" cy="222" r="17"/><text class="label" x="0" y="222" dy=".35em" text-anchor="middle">b</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="0" cy="296" r="17"/><text class="label" x="0" y="296" dy=".35em" text-anchor="middle">u</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="152" cy="296" r="17"/><text class="label" x="152" y="296" dy=".35em" text-anchor="middle">v</text></g></g><g class="sk-fg"><path class="cross" d="M70,216L82,228M70,228L82,216"/><path class="cross" d="M70,290L82,302M70,302L82,290"/><path class="cross" d="M70,253L82,265M70,265L82,253"/><path class="cross" d="M70,253L82,265M70,265L82,253"/></g></svg></figure>

למה זה הגיוני? נניח שהיה מסדרון בין $u$ ל־$v$. אחד מהם התגלה ראשון, נניח $u$. ברגע ש־$u$ התגלה, $v$ היה עדיין לבן, ולכן ה־DFS היה ממשיך מ־$u$ ישר ל־$v$, ו־$v$ היה נהיה צאצא של $u$. אבל בעץ שקיבלנו $v$ הוא לא צאצא של $u$.

ובעברית פשוטה: הענף של $b$ (החדרים $b$ ו־$u$) מחובר לשאר המבוך רק כלפי מעלה. כל מסדרון שיוצא ממנו מגיע לאחד מהאבות הקדמונים של $b$, כלומר ל־$w$, ל־$a$ או ל־$r$. אותו דבר נכון לענף של $c$ (החדרים $c$ ו־$v$). שני הענפים "תלויים" על אותם שלושה חדרים, ואין ביניהם שום חיבור ישיר.

**ומה קורה אחרי החסימה?** נמחק את $r$, $a$ ו־$w$, ואיתם את כל המסדרונות שלהם. נשארו ארבעה חדרים: $b$, $u$, $c$ ו־$v$. בין אילו מהם יכולים להיות מסדרונות? רק בין חדר לאב קדמון שלו, כלומר בין $b$ ל־$u$ ובין $c$ ל־$v$. המבוך נשבר לשני חלקים נפרדים:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="206" height="377" viewBox="-27 -53.2 206 377" role="img" aria-label="אחרי החסימה"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M0,241L0,277"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M152,241L152,277"/></g></g><g class="sk-node"><path class="cross" d="M63.3,-12.7L88.8,12.8M63.3,12.8L88.8,-12.7"/><path class="cross" d="M63.3,61.3L88.8,86.8M63.3,86.8L88.8,61.3"/><path class="cross" d="M63.3,135.3L88.8,160.8M63.3,160.8L88.8,135.3"/><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="0" cy="222" r="17"/><text class="label" x="0" y="222" dy=".35em" text-anchor="middle">b</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="0" cy="296" r="17"/><text class="label" x="0" y="296" dy=".35em" text-anchor="middle">u</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="152" cy="296" r="17"/><text class="label" x="152" y="296" dy=".35em" text-anchor="middle">v</text></g></g><g class="sk-fg"><text class="title" direction="rtl" text-anchor="start"><tspan x="169" y="-35.1" dy=".35em">אחרי החסימה</tspan></text></g></svg></figure>

מ־$u$ אפשר להגיע רק ל־$b$, ומ־$v$ רק ל־$c$. ולכן אחרי החסימה אי־אפשר להגיע מ־$u$ ל־$v$, לא משנה אילו מסדרונות נוספים יש במבוך.

> [!הוכחה] הוכחה
> נניח בשלילה שאחרי החסימה יש מסלול $P$ מ־$u$ ל־$v$. המסלול לא עובר ב־$r$, ב־$a$ וב־$w$, ולכן כל הקודקודים שלו הם מבין $b, u, c, v$. נסמן $X = \lbrace b, u \rbrace$ ו־$Y = \lbrace c, v \rbrace$. המסלול מתחיל ב־$X$ ונגמר ב־$Y$, ולכן יש בו קשת $\lbrace x, y \rbrace$ שבה $x \in X$ ו־$y \in Y$.
>
> הגרף לא מכוון, ולכן כל קשת בו היא קשת עץ או קשת חוזרת. בשני המקרים, אחד מקצות הקשת הוא אב קדמון של השני. אבל האבות הקדמונים של קודקוד ב־$X$ (כולל הוא עצמו) נמצאים כולם ב־$\lbrace b, u, w, a, r \rbrace$, ואין שם אף קודקוד של $Y$. ולהפך, האבות הקדמונים של קודקוד ב־$Y$ נמצאים כולם ב־$\lbrace c, v, w, a, r \rbrace$, ואין שם אף קודקוד של $X$. כלומר $x$ אינו אב קדמון של $y$, ו־$y$ אינו אב קדמון של $x$. סתירה.

---

[!שאלה] 
האם התשובה היתה משתנה אם נניח היינו חוסמים רק את $w$ ולא את $a$ ו־$r$?

[!תשובה] 
כן! עכשיו יהיה אפשר לעבור בין חדר $u$ לחדר $v$.

נניח שבמבוך יש, חוץ ממסדרונות העץ, גם מסדרון בין $u$ ל־$a$ ומסדרון בין $v$ ל־$r$. אלה קשתות חוזרות: הן מחברות חדר לאב קדמון שלו, ולכן הן לגיטימיות לגמרי. ואם רק $w$ חסום, אפשר ללכת $u \to a \to r \to v$ (בכתום):

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="217" height="377" viewBox="-27 -53.2 217 377" role="img" aria-label="רק $w$ חסום"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M76,19L76,55"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M0,241L0,277"/></g><g class="kx" style="--accent:#00c65a"><path class="edge bold col" d="M152,241L152,277"/></g><g class="kx" style="--accent:#fc7100"><path class="edge dashed bold col" d="M6.2,278L69.8,92"/></g><g class="kx" style="--accent:#fc7100"><path class="edge dashed bold col" d="M159.9,278.7Q234.1,117.2 91.3,11.3"/></g></g><g class="sk-node"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">r</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">a</text><path class="cross" d="M63.3,135.3L88.8,160.8M63.3,160.8L88.8,135.3"/><circle class="node" cx="0" cy="222" r="17"/><text class="label" x="0" y="222" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="0" cy="296" r="17"/><text class="label" x="0" y="296" dy=".35em" text-anchor="middle">u</text><circle class="node" cx="152" cy="296" r="17"/><text class="label" x="152" y="296" dy=".35em" text-anchor="middle">v</text></g><g class="sk-fg"><g class="title"><text class="title" x="172.1" y="-35.1" dy=".35em" direction="rtl" text-anchor="middle">רק</text><g class="tex" transform="translate(145.7,-30.6) scale(0.01495)"><g stroke-width="0" transform="scale(1,-1)"><g><g><path d="M449 431C432 431 414 421 406 404C398 388 342 155 342 153C340 145 340 135 339 119L339 96L334 87C312 46 290 26 258 26C209 26 184 59 184 111L184 124C187 163 198 200 232 291C248 333 250 341 250 358C250 405 217 441 161 441C152 441 144 441 138 439C99 429 67 398 43 349C34 331 30 319 24 301C22 294 21 290 21 287C21 283 25 280 27 278L41 278C60 278 57 278 61 287C72 329 89 362 110 383C125 398 138 404 154 404L159 404C171 404 173 397 173 379C173 358 172 353 151 297C123 221 111 184 106 152C104 143 104 129 104 116C104 29 166-11 252-11C305-11 331 16 355 48C374 11 423-11 482-11C489-11 495-11 501-10C567 3 607 65 633 130C645 161 658 203 671 253C684 310 690 328 690 368C690 408 675 435 648 442C645 442 643 443 641 443C612 443 580 417 580 385C580 373 585 362 596 353C620 333 632 310 632 273C632 268 632 263 631 258C628 240 611 177 600 148C572 66 535 26 487 26C471 26 458 30 446 38C426 53 420 69 420 107C420 125 420 131 422 142C427 180 483 377 483 402C483 421 467 431 449 431Z"></path></g></g></g></g><text class="title" x="122.3" y="-35.1" dy=".35em" direction="rtl" text-anchor="middle">חסום</text></g></g></svg></figure>

ואפשר לבדוק שעם שני המסדרונות האלה באמת יכול לצאת עץ ה־DFS שבשאלה: אם מתחילים מ־$r$, ו־$r$ בודק את $a$ לפני $v$, ו־$a$ בודק את $w$ לפני $u$, אז ה־DFS מגיע ל־$u$ דרך $w$ ו־$b$, ורואה משם את $a$ כשהוא אפור. ובאותו אופן $v$ רואה את $r$ כשהוא אפור.

הלקח הכללי: בגרף לא מכוון, תת־עץ של עץ ה־DFS מחובר לשאר הגרף רק דרך האבות הקדמונים של השורש שלו. כדי להיות בטוחים שהוא מנותק, בלי לדעת אילו קשתות חוזרות יש בגרף, צריך לחסום את כולם. כאן לענפים של $b$ ושל $c$ יש אותם אבות קדמונים, $w$, $a$ ו־$r$, ורק כשכל השלושה חסומים, הענפים מנותקים זה מזה.
