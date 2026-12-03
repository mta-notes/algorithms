---
title: "מסלולים, מעגלים וקשירות"
group: "מושגים מתורת הגרפים"
topic: 3
---

## 8.1 מסלולים

בחלק הקודם הסתכלנו על קודקודים ועל הקשתות שנוגעות בהם. עכשיו בואו נראה איך הולכים בגרף. מסלול הוא קודקוד, ואז קשת שעוברת לקודקוד הבא, ואז קשת שעוברת לקודקוד הבא, וכן הלאה.

> [!הגדרה] הגדרה
> **מסלול (Path):** סדרת קודקודים $(v_0, v_1, \ldots, v_k)$ תיקרא מסלול אם כל זוג קודקודים עוקבים מחוברים בקשת $(v_i, v_{i+1})$. נסמן מסלול זה כך: $v_0 \leadsto v_k$.

> [!הגדרה] הגדרה
> **אורך המסלול:** מספר הקודקודים במסלול פחות 1. (מסלול שיש בו קודקוד אחד בלבד הוא מסלול באורך 0.)

> [!הגדרה] הגדרה
> **מסלול פשוט (Simple Path):** מסלול שבו כל הקודקודים שונים זה מזה.

ובעברית פשוטה: מסלול הוא רצף של קודקודים, שבו מכל קודקוד אפשר לעבור לקודקוד שאחריו בקשת. האורך שלו הוא מספר הקשתות שעוברים בהן, ומסלול פשוט הוא מסלול שלא חוזר לאף קודקוד.

(אני לא כל כך מתעניינת בגרפים לא פשוטים, ולכן אני רושמת מסלול רק כסדרה של קודקודים. בהגדרה פורמלית יותר רושמים גם את הקשתות שבמסלול, וזה שימושי כשיש קשתות מקבילות: אם אפשר להגיע מ־$v_0$ ל־$v_1$ בכמה קשתות, צריך להגיד באיזו מהן הלכתי. אבל אנחנו מדברים בדרך כלל על גרפים פשוטים, אז מספיק לרשום את הקודקודים.)

 שתי הערות חשובות:

1. למסלול יש כיוון, כסדר הקודקודים שבו.
2. מסלול לא יעבור על אותה הקשת $\lbrace u, v \rbrace$ בכיוונים מנוגדים, פעם אחת בכיוון $v \rightarrow u$ ופעם שנייה בכיוון $u \rightarrow v$.

---

נתון גרף לא מכוון, ובו המסלול $(A, B, D, C, E, B, G)$.

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="206" height="276" viewBox="-103 -27 206 276" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M0,19L0,55"/><path class="edge" d="M-13.6,87.3L-62.4,134.7"/><path class="edge" d="M-67.3,164.9L-46.7,205.1"/><path class="edge" d="M-29.3,205.1L-8.7,164.9"/><path class="edge" d="M0,129L0,93"/><path class="edge" d="M13.6,87.3L62.4,134.7"/></g><g class="sk-node"><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="-76" cy="148" r="17"/><text class="label" x="-76" y="148" dy=".35em" text-anchor="middle">D</text><circle class="node" cx="-38" cy="222" r="17"/><text class="label" x="-38" y="222" dy=".35em" text-anchor="middle">C</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">E</text><circle class="node" cx="76" cy="148" r="17"/><text class="label" x="76" y="148" dy=".35em" text-anchor="middle">G</text></g><g class="sk-fg"></g></svg></figure>

[!שאלה]
מה האורך של המסלול?

[!תשובה]
זה מסלול באורך 6 (לפי ההגדרה: יש בו 7 קודקודים, ו־$7 - 1 = 6$.).

[!שאלה]
האם הגרף הוא **גרף** פשוט?

[!תשובה]
כן! זה גרף פשוט, כי אין בו קשתות מקבילות.

[!שאלה]
האם **המסלול** פשוט?

[!תשובה]
לא, וזו בדיוק הדקות ששווה לשים אליה לב: **הגרף פשוט, אבל המסלול לא פשוט**. למה המסלול לא פשוט? כי חזרתי על קודקוד פעמיים: הגעתי מ־$A$ ל־$B$, ל־$D$, ל־$C$ ול־$E$, חזרתי ל־$B$, ואז המשכתי ל־$G$. ברגע שבתוך המסלול חוזרים לקודקוד שכבר היינו בו, כלומר יש בתוכו מעין מעגל, זה לגיטימי, זה סבבה, אבל זה מסלול לא פשוט.

[!שאלה]
הגרף לא מכוון. האם גם המסלול לא מכוון?

[!תשובה]
לא! מסלולים הם תמיד מכוונים: יש קודקוד ראשון, שני, שלישי. התחלתי ב־$A$ וסיימתי ב־$G$, ולכן למסלול יש כיוון, גם כשהגרף לא מכוון.

## 8.2 מעגלים

> [!הגדרה] הגדרה
> בגרף מכוון, **מעגל (Cycle)** הוא מסלול:
> - מאורך 1 לפחות.
> - שהקודקוד האחרון בו זהה לראשון.

> [!הגדרה] הגדרה
> בגרף לא מכוון, **מעגל (Cycle)** הוא מסלול:
> - מאורך 3 לפחות.
> - שהקודקוד האחרון בו זהה לראשון.

> [!הגדרה] הגדרה
> **מעגל פשוט (Simple Cycle)**, בגרף מכוון או לא מכוון, הוא מעגל שפרט לקודקוד הראשון והאחרון אין בו חזרות על קודקודים.

ובעברית פשוטה: מעגל הוא מסלול שחוזר לנקודת ההתחלה שלו. הקודקוד הראשון והאחרון חוזרים על עצמם בכל מקרה, אבל זה לא נחשב, זה רק בגלל שזה מעגל. אם פרט להם עוד קודקוד חוזר על עצמו, המעגל לא פשוט.

למקרה שאתם תוהים לעצמכם: למה אורך 1 בגרף מכוון, ו־3 בגרף לא מכוון? אז בגרף מכוון, לולאה עצמית $(v,v)$ היא מעגל באורך 1. אבל בגרף לא מכוון, "מעגל" כמו $(u, v, u)$ היה עובר על אותה קשת $\lbrace u, v \rbrace$ הלוך וחזור, וכמו שכבר אמרנו קודם (ההערה השנייה [[#8.1 מסלולים|בפרק 8.1]]) מסלול לא עובר על אותה קשת בכיוונים מנוגדים. לכן המעגל הקצר ביותר בגרף לא מכוון הוא משולש.

איך כותבים מעגל? כמו מסלול, בתוך סוגריים: הקודקוד הראשון, השני, השלישי, וכן הלאה. ומקפידים לרשום את הקודקוד הראשון, שהוא גם האחרון, גם בהתחלה וגם בסוף. למשל, $(v_0, v_1, \ldots, v_0)$.

---

נתון הגרף הבא, עם הקודקודים 1 עד 6:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="168" height="276" viewBox="-65 -27 168 276" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M-8.7,16.9L-29.3,57.1"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M-19,74L19,74"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M29.3,57.1L8.7,16.9"/></g><path class="edge" d="M29.3,90.9L8.7,131.1"/><path class="edge" d="M8.7,164.9L29.3,205.1"/><path class="edge" d="M46.7,205.1L67.3,164.9"/><path class="edge" d="M67.3,131.1L46.7,90.9"/></g><g class="sk-node"><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node" cx="-38" cy="74" r="17"/><text class="label" x="-38" y="74" dy=".35em" text-anchor="middle">6</text><circle class="node" cx="38" cy="74" r="17"/><text class="label" x="38" y="74" dy=".35em" text-anchor="middle">2</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">5</text><circle class="node" cx="38" cy="222" r="17"/><text class="label" x="38" y="222" dy=".35em" text-anchor="middle">4</text><circle class="node" cx="76" cy="148" r="17"/><text class="label" x="76" y="148" dy=".35em" text-anchor="middle">3</text></g><g class="sk-fg"></g></svg></figure>
[!שאלה]
איזה גרף זה?

[!תשובה]
זה גרף לא מכוון פשוט. הוא פשוט, כי אין בו קשתות מקבילות, והוא לא מכוון, כי אין חיצים על הקשתות.

[!שאלה]
תנו דוגמה למעגל פשוט בגרף.

[!תשובה]
$(1, 6, 2, 1)$: אני הולכת מ־1 ל־6, מ־6 ל־2, וסוגרת ב־1 (הקשתות שלו צבועות באדום). זה מעגל פשוט, כי לא חזרתי על קודקודים, חוץ מהראשון והאחרון, שזה לא נחשב, כי זה בעצם מה שהופך אותו למעגל.

[!שאלה]
תנו דוגמה למעגל לא פשוט בגרף.

[!תשובה]
$(1, 2, 5, 4, 3, 2, 6, 1)$. שימו לב: גם כאן התחלתי ב־1 וסיימתי ב־1, וזה רק אומר שזה מעגל, זה הכול. אבל חוץ מה־1 שבהתחלה ובסוף, 2 חוזר על עצמו: הוא מופיע פעמיים, כי הלכתי מ־1 ל־2, ל־5, ל־4, ל־3, שוב ל־2, ואז ל־6 ול־1. כלומר, במעגל לא פשוט יש מישהו שחוזר על עצמו.

___

יש גרפים שאין בהם מעגלים בכלל. לאחד מהם יש שם מיוחד, והוא ילווה אותנו הרבה. על זה נדבר בפרק הבא.

## 8.3 גרף מכוון חסר מעגלים: DAG

בפרק הקודם הגדרנו מעגלים. עוד מושג חשוב נקרא DAG, ראשי תיבות של Directed Acyclic Graph.

> [!הגדרה] הגדרה
> **גרף מכוון חסר מעגלים (DAG, Directed Acyclic Graph)**, שנקרא גם **גרף אציקלי**, הוא גרף מכוון שאין בו מעגלים בכלל. כלומר, כל מסלול בגרף יסתיים בקודקוד ששונה מקודקוד ההתחלה.

ובעברית פשוטה: אי־אפשר לייצר בו מעגלים. לא משנה מאיזה קודקוד מתחילים ולאן הולכים, אף פעם לא חוזרים לנקודת ההתחלה.

הנה דוגמה:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="434" height="276" viewBox="-27 -27 434 276" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M13.6,60.7L58.1,17.4"/><path class="head" d="M62.4,13.3L59.2,21.4L54.1,16.3Z"/><path class="edge" d="M89.6,13.3L134.1,56.6"/><path class="head" d="M138.4,60.7L130.1,57.7L135.2,52.6Z"/><path class="edge" d="M62.4,134.7L17.9,91.4"/><path class="head" d="M13.6,87.3L21.9,90.3L16.8,95.4Z"/><path class="edge" d="M89.6,134.7L134.1,91.4"/><path class="head" d="M138.4,87.3L135.2,95.4L130.1,90.3Z"/><path class="edge" d="M317.6,60.7L362.1,17.4"/><path class="head" d="M366.4,13.3L363.2,21.4L358.1,16.3Z"/><path class="edge" d="M380,19L380,123"/><path class="head" d="M380,129L376.4,121L383.6,121Z"/><path class="edge" d="M19,222L127,222"/><path class="head" d="M133,222L125,225.6L125,218.4Z"/></g><g class="sk-node"><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="76" cy="148" r="17"/><text class="label" x="76" y="148" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="304" cy="74" r="17"/><text class="label" x="304" y="74" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="380" cy="0" r="17"/><text class="label" x="380" y="0" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="380" cy="148" r="17"/><text class="label" x="380" y="148" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="0" cy="222" r="17"/><text class="label" x="0" y="222" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="380" cy="222" r="17"/><text class="label" x="380" y="222" dy=".35em" text-anchor="middle">k</text></g><g class="sk-fg"></g></svg></figure>

אתם רואים שהגרף הזה חסר מעגלים? האם אתם יכולים לעשות פה מעגל? לא. אם תתחילו, נניח, ב־$d$, תוכלו להגיע מ־$d$ ל־$b$, מ־$b$ ל־$a$, ומ־$a$ ל־$c$. אבל מ־$c$ לא תוכלו לחזור ל־$d$, כי כל הקשתות מובילות רק קדימה, ואין בגרף אף קשת שחוזרת אחורה. כך גם בשאר חלקי הגרף: מ־$i$ אפשר להגיע ל־$h$ ול־$j$ ולא חזרה, ומ־$e$ אפשר להגיע ל־$f$ ולא חזרה. זו דוגמה לגרף מכוון חסר מעגלים, כלומר ל־DAG.

> [!מלכודת] מלכודת
> בגרף לא מכוון חסר מעגלים יש לכל היותר $n-1$ קשתות (זה המקרה של עץ, שנגיע אליו [[#8.6 גרפים מיוחדים|בפרק 8.6]]). אבל ב־DAG יכולות להיות יותר מ־$n-1$ קשתות. אפילו בדוגמה שלמעלה, בריבוע של $a$, $b$, $c$ ו־$d$ יש $n = 4$ קודקודים ו־4 קשתות, כלומר יותר מ־$n-1 = 3$.

___

עד עכשיו עסקנו במסלולים בתוך גרף. עכשיו נשאל: מאילו קודקודים אפשר להגיע לאילו קודקודים? זו שאלת הקשירות, ועליה בפרק הבא.

## 8.4 תת־גרף, קשירות ורכיבי קשירות

[[#8.1 מסלולים|בפרק 8.1]] הגדרנו מסלולים. בעזרתם אפשר לשאול: האם אפשר להגיע מכל קודקוד לכל קודקוד? המושג הזה נקרא קשירות, והוא מוגדר **רק בגרף לא מכוון**. בגרפים מכוונים יש הגדרה אחרת, ונגיע אליה בפרק הבא.

לפני שנעבור לדבר על מושג הקשירות, נצטרך להגדיר מושג נוסף בשם "תת־גרף":

> [!הגדרה] הגדרה
> יהיו $G = (V, E)$ ו־$G' = (V', E')$ גרפים (מכוונים או לא מכוונים). $G'$ ייקרא **תת־גרף (Subgraph)** של $G$ אם:
> 1. $V' \subseteq V$.
> 2. $E' = \lbrace \lbrace u, v \rbrace \in E \mid u, v \in V' \rbrace$.

ובעברית פשוטה: בוחרים חלק מהקודקודים של הגרף, ואז לוקחים את **כל** הקשתות של $G$ ששני הקצוות שלהן נמצאים בקבוצה שנבחרה.

> **הערה של ניב:** אולי זה זכור לכם שבבדידה למדנו שתת־גרף דורש רק $E' \subseteq E$, כלומר מותר לבחור כל קבוצת קשתות מתוך הקשתות של $G$ (כל עוד קצותיהן ב־$V'$), והמבנה שמגדיר את $E'$ כמו כאן קראנו לו אז בבדידה בשם **תת־גרף מושרה (Induced Subgraph)**. בקורס הזה נתייחס לזה פשוט בתור תת־גרף.

---

נחזור לגרף הלא מכוון $G$ שראינו [[graph-concepts/07-basic-definitions#7.2 גרף מכוון וגרף לא מכוון|בפרק 7.2]]. בכל ציור, משמאל נמצא $G$ ומימין נמצא גרף $G'$ (בירוק), ואני שואלת: האם $G'$ הוא תת־גרף של $G$? בדקו שני דברים: האם כל הקודקודים של $G'$ נמצאים ב־$G$, ואם כן, האם הקשתות של $G'$ הן **בדיוק** הקשתות של $G$ בין הקודקודים האלה.

[!שאלה]
האם $G'$ הוא תת־גרף של $G$?

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="1094" height="409" viewBox="-10 -10 1094 409" role="img" aria-label="row"><g class="sk-under"><rect class="sep" x="0" y="0" width="522" height="388.3" rx="6"/><rect class="sep" x="562" y="0" width="511.2" height="388.3" rx="6"/></g><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(33 59.3)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M95,0L209,0"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/><path class="edge" d="M393.6,60.7L442.4,13.3"/><path class="edge" d="M393.6,87.3L442.4,134.7"/><path class="edge" d="M456,19L456,129"/><path class="edge" d="M247,296L285,296"/></g><g transform="translate(584.2 62.8)"><path class="edge" d="M393.6,60.7L442.4,13.3"/><path class="edge" d="M393.6,87.3L442.4,134.7"/><path class="edge" d="M456,19L456,129"/></g></g><g class="sk-node"><g transform="translate(33 59.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="380" cy="74" r="17"/><text class="label" x="380" y="74" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="456" cy="0" r="17"/><text class="label" x="456" y="0" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="456" cy="148" r="17"/><text class="label" x="456" y="148" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="228" cy="296" r="17"/><text class="label" x="228" y="296" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="304" cy="296" r="17"/><text class="label" x="304" y="296" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="456" cy="296" r="17"/><text class="label" x="456" y="296" dy=".35em" text-anchor="middle">k</text></g><g transform="translate(584.2 62.8)"><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="380" cy="74" r="17"/><text class="label" x="380" y="74" dy=".35em" text-anchor="middle">i</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="456" cy="0" r="17"/><text class="label" x="456" y="0" dy=".35em" text-anchor="middle">h</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="456" cy="148" r="17"/><text class="label" x="456" y="148" dy=".35em" text-anchor="middle">j</text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="0" y="0" dy=".35em" text-anchor="middle"> </text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="456" y="296" dy=".35em" text-anchor="middle"> </text></g></g></g><g class="sk-fg"><g transform="translate(33 59.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G</tspan></text></g><g transform="translate(584.2 62.8)"><text class="title" text-anchor="start"><tspan x="-6.2" y="-35.1" dy=".35em">G'</tspan></text></g></g></svg></figure>

[!תשובה]
כן. תנאי 1: $V' = \lbrace c, h, i, j \rbrace$, וכל הקודקודים האלה נמצאים ב־$G$. תנאי 2: בין ארבעת הקודקודים האלה יש ב־$G$ שלוש קשתות, $\lbrace i, h \rbrace$, $\lbrace i, j \rbrace$ ו־$\lbrace h, j \rbrace$, ובדיוק אותן יש ב־$G'$. ל־$c$ אין שכנים בתוך $V'$ ($c$ מחובר ב־$G$ רק ל־$a$, ל־$b$ ול־$d$), ולכן הוא נשאר בודד, וזה בסדר גמור.

[!שאלה]
האם $G'$ הוא תת־גרף של $G$?

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="1094" height="409" viewBox="-10 -10 1094 409" role="img" aria-label="row"><g class="sk-under"><rect class="sep" x="0" y="0" width="522" height="388.3" rx="6"/><rect class="sep" x="562" y="0" width="511.2" height="388.3" rx="6"/></g><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(33 59.3)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M95,0L209,0"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/><path class="edge" d="M393.6,60.7L442.4,13.3"/><path class="edge" d="M393.6,87.3L442.4,134.7"/><path class="edge" d="M456,19L456,129"/><path class="edge" d="M247,296L285,296"/></g><g transform="translate(595 62.8)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/></g></g><g class="sk-node"><g transform="translate(33 59.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="380" cy="74" r="17"/><text class="label" x="380" y="74" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="456" cy="0" r="17"/><text class="label" x="456" y="0" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="456" cy="148" r="17"/><text class="label" x="456" y="148" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="228" cy="296" r="17"/><text class="label" x="228" y="296" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="304" cy="296" r="17"/><text class="label" x="304" y="296" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="456" cy="296" r="17"/><text class="label" x="456" y="296" dy=".35em" text-anchor="middle">k</text></g><g transform="translate(595 62.8)"><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="0" y="0" dy=".35em" text-anchor="middle"> </text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="456" y="296" dy=".35em" text-anchor="middle"> </text></g></g></g><g class="sk-fg"><g transform="translate(33 59.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G</tspan></text></g><g transform="translate(595 62.8)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G'</tspan></text></g></g></svg></figure>

[!תשובה]
לפי ההגדרה שלנו, לא. תנאי 1 מתקיים: $a, b, c, d$ כולם ב־$G$. וגם כל קשת של $G'$ היא קשת של $G$, כלומר אין כאן קשת שהומצאה. אבל תנאי 2 דורש יותר מזה: $a$ ו־$c$ נמצאים ב־$V'$, והקשת $\lbrace a, c \rbrace$ קיימת ב־$G$, ולכן היא **חייבת** להיות ב־$E'$. ב־$G'$ היא חסרה. אי־אפשר לבחור את הקודקודים ואז לוותר על קשת שיש ביניהם. כדי לתקן, צריך להוסיף את $\lbrace a, c \rbrace$.

[!שאלה]
האם $G'$ הוא תת־גרף של $G$?

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="1094" height="476" viewBox="-10 -10 1094 476" role="img" aria-label="row"><g class="sk-under"><rect class="sep" x="0" y="0" width="522" height="455.3" rx="6"/><rect class="sep" x="562" y="0" width="511.2" height="455.3" rx="6"/></g><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(33 92.8)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M95,0L209,0"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/><path class="edge" d="M393.6,60.7L442.4,13.3"/><path class="edge" d="M393.6,87.3L442.4,134.7"/><path class="edge" d="M456,19L456,129"/><path class="edge" d="M247,296L285,296"/></g></g><g class="sk-node"><g transform="translate(33 92.8)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="380" cy="74" r="17"/><text class="label" x="380" y="74" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="456" cy="0" r="17"/><text class="label" x="456" y="0" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="456" cy="148" r="17"/><text class="label" x="456" y="148" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="228" cy="296" r="17"/><text class="label" x="228" y="296" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="304" cy="296" r="17"/><text class="label" x="304" y="296" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="456" cy="296" r="17"/><text class="label" x="456" y="296" dy=".35em" text-anchor="middle">k</text></g><g transform="translate(584.2 59.3)"><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="228" cy="296" r="17"/><text class="label" x="228" y="296" dy=".35em" text-anchor="middle">e</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="456" cy="296" r="17"/><text class="label" x="456" y="296" dy=".35em" text-anchor="middle">k</text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="0" y="0" dy=".35em" text-anchor="middle"> </text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="0" y="370" dy=".35em" text-anchor="middle"> </text></g></g></g><g class="sk-fg"><g transform="translate(33 92.8)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G</tspan></text></g><g transform="translate(584.2 59.3)"><text class="title" text-anchor="start"><tspan x="-6.2" y="-35.1" dy=".35em">G'</tspan></text></g></g></svg></figure>

[!תשובה]
כן! תנאי 1: $a, d, e, k$ כולם ב־$G$. תנאי 2: נחפש ב־$G$ קשתות בין הקודקודים האלה, ואין אף אחת. $a$ ו־$d$ אינם שכנים, ל־$e$ יש שכן אחד, $f$, והוא לא נבחר, ו־$k$ בודד. לכן $E' = \emptyset$, וזה בדיוק מה ש־$G'$ מכיל. שימו לב להבדל מהגרף השלישי: שם חסרה קשת, וזה היה אסור. כאן אין קשתות בכלל, וזה בסדר, כי אין ב־$G$ קשתות שצריך לקחת.

---

> [!הגדרה] הגדרה
> גרף לא מכוון נקרא **קשיר (Connected)** אם בין כל שני קודקודים בגרף יש מסלול.

> [!הגדרה] הגדרה
> יהי $G$ גרף לא מכוון, ויהי $G'$ תת־גרף של $G$. $G'$ ייקרא **רכיב קשירות (Connected Component)** של $G$ אם הוא קשיר ומקסימלי בהכלה.

ובעברית פשוטה: גרף קשיר הוא גרף שבו אפשר להגיע במסלול מכל קודקוד לכל קודקוד. ואם הגרף לא קשיר, מסתכלים על רכיבי הקשירות שלו. כל רכיב הוא מעין "אי" של קודקודים שאפשר לעבור ביניהם, ו"מקסימלי בהכלה" אומר שאי־אפשר להוסיף לו עוד קודקוד בלי לאבד את הקשירות.

עוד הבחנה: כל גרף לא מכוון אפשר לחלק לתתי־גרפים זרים, שהם רכיבי הקשירות שלו. לרוב נתייחס לרכיבי הקשירות כאל קבוצות הקודקודים שמשתייכות אליהם.

> [!טענה] טענה: מספר הקשתות בגרף קשיר
> יהי $G$ גרף לא מכוון קשיר, עם $n$ קודקודים ו־$m$ קשתות.
>
> מתקיים $m \ge n - 1$.

ובעברית פשוטה: כדי שגרף עם $n$ קודקודים יהיה קשיר, צריך בו לפחות $n-1$ קשתות.

בוא נראה דוגמה.

---

נחזור לגרף הלא מכוון שראינו [[graph-concepts/07-basic-definitions#7.2 גרף מכוון וגרף לא מכוון|בפרק 7.2]]:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="358" height="202" viewBox="-217 -27 358 202" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M-127.6,13.3L-176.4,60.7"/><path class="edge" d="M-114,19L-114,55"/><path class="edge" d="M-171,74L-133,74"/><path class="edge" d="M-114,93L-114,129"/><path class="edge" d="M-38,19L-38,55"/><path class="edge" d="M-24.4,13.3L24.4,60.7"/><path class="edge" d="M-19,74L19,74"/><path class="edge" d="M114,19L114,55"/></g><g class="sk-node"><circle class="node" cx="-114" cy="0" r="17"/><text class="label" x="-114" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="-190" cy="74" r="17"/><text class="label" x="-190" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="-114" cy="74" r="17"/><text class="label" x="-114" y="74" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="-114" cy="148" r="17"/><text class="label" x="-114" y="148" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="-38" cy="0" r="17"/><text class="label" x="-38" y="0" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="-38" cy="74" r="17"/><text class="label" x="-38" y="74" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="38" cy="74" r="17"/><text class="label" x="38" y="74" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="114" cy="0" r="17"/><text class="label" x="114" y="0" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="114" cy="74" r="17"/><text class="label" x="114" y="74" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="38" cy="0" r="17"/><text class="label" x="38" y="0" dy=".35em" text-anchor="middle">k</text></g><g class="sk-fg"></g></svg></figure>

[!שאלה]
האם הגרף קשיר? אם לא, כמה רכיבי קשירות יש בו?

[!תשובה]
הגרף לא קשיר: למשל, אין מסלול מ־$a$ ל־$e$. יש בו ארבעה רכיבי קשירות: $\lbrace e, f \rbrace$ הוא רכיב קשירות, כי אפשר להגיע מ־$e$ ל־$f$ ובחזרה. $\lbrace h, i, j \rbrace$ הוא רכיב קשירות, $\lbrace a, b, c, d \rbrace$ הוא רכיב קשירות ו־$\lbrace k \rbrace$ הוא גם רכיב קשירות.

[!שאלה]
האם $k$ הוא בור?

[!תשובה]
שאלה מכשילה! בגרף לא מכוון בכלל לא מוגדרים בור ומקור ([[graph-concepts/07-basic-definitions#7.3 דרגות, מקורות ובורות|ראו פרק 7.3]]). בור ומקור מוגדרים רק בגרפים מכוונים. מה שאפשר להגיד על $k$ הוא שהוא קודקוד בודד: הדרגה שלו היא 0.

---

בשאל שאלה נבדוק האם $G'$ (בירוק) הוא רכיב קשירות של $G$. זכרו שרכיב קשירות צריך לעמוד בשלושה תנאים בבת אחת: להיות תת־גרף של $G$, להיות קשיר, ולהיות מקסימלי בהכלה.

[!שאלה]
האם $G'$ הוא רכיב קשירות של $G$?

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="1094" height="409" viewBox="-10 -10 1094 409" role="img" aria-label="row"><g class="sk-under"><rect class="sep" x="0" y="0" width="522" height="388.3" rx="6"/><rect class="sep" x="562" y="0" width="511.2" height="388.3" rx="6"/></g><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(33 59.3)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M95,0L209,0"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/><path class="edge" d="M393.6,60.7L442.4,13.3"/><path class="edge" d="M393.6,87.3L442.4,134.7"/><path class="edge" d="M456,19L456,129"/><path class="edge" d="M247,296L285,296"/></g><g transform="translate(595 62.8)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M95,0L209,0"/><path class="edge" d="M18.1,68.1L209.9,5.9"/></g></g><g class="sk-node"><g transform="translate(33 59.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="380" cy="74" r="17"/><text class="label" x="380" y="74" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="456" cy="0" r="17"/><text class="label" x="456" y="0" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="456" cy="148" r="17"/><text class="label" x="456" y="148" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="228" cy="296" r="17"/><text class="label" x="228" y="296" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="304" cy="296" r="17"/><text class="label" x="304" y="296" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="456" cy="296" r="17"/><text class="label" x="456" y="296" dy=".35em" text-anchor="middle">k</text></g><g transform="translate(595 62.8)"><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="0" y="0" dy=".35em" text-anchor="middle"> </text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="456" y="296" dy=".35em" text-anchor="middle"> </text></g></g></g><g class="sk-fg"><g transform="translate(33 59.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G</tspan></text></g><g transform="translate(595 62.8)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G'</tspan></text></g></g></svg></figure>

[!תשובה]
לא. $G'$ הוא תת־גרף של $G$ (לקחנו את $a, b, c$ ואת כל הקשתות ביניהם), והוא גם קשיר. אבל הוא לא **מקסימלי בהכלה**: אפשר להוסיף לו את $d$, ו־$d$ מחובר ל־$c$, כך שהגרף שמתקבל, $\lbrace a, b, c, d \rbrace$, עדיין קשיר. כל עוד אפשר להגדיל את הגרף בלי לאבד את הקשירות, הוא עוד לא רכיב.

[!שאלה]
האם $G'$ הוא רכיב קשירות של $G$?

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="1094" height="409" viewBox="-10 -10 1094 409" role="img" aria-label="row"><g class="sk-under"><rect class="sep" x="0" y="0" width="522" height="388.3" rx="6"/><rect class="sep" x="562" y="0" width="511.2" height="388.3" rx="6"/></g><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(33 59.3)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M95,0L209,0"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/><path class="edge" d="M393.6,60.7L442.4,13.3"/><path class="edge" d="M393.6,87.3L442.4,134.7"/><path class="edge" d="M456,19L456,129"/><path class="edge" d="M247,296L285,296"/></g><g transform="translate(595 59.3)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M95,0L209,0"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/><path class="edge" d="M247,296L285,296"/></g></g><g class="sk-node"><g transform="translate(33 59.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="380" cy="74" r="17"/><text class="label" x="380" y="74" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="456" cy="0" r="17"/><text class="label" x="456" y="0" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="456" cy="148" r="17"/><text class="label" x="456" y="148" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="228" cy="296" r="17"/><text class="label" x="228" y="296" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="304" cy="296" r="17"/><text class="label" x="304" y="296" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="456" cy="296" r="17"/><text class="label" x="456" y="296" dy=".35em" text-anchor="middle">k</text></g><g transform="translate(595 59.3)"><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="228" cy="296" r="17"/><text class="label" x="228" y="296" dy=".35em" text-anchor="middle">e</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="304" cy="296" r="17"/><text class="label" x="304" y="296" dy=".35em" text-anchor="middle">f</text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="0" y="0" dy=".35em" text-anchor="middle"> </text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="456" y="296" dy=".35em" text-anchor="middle"> </text></g></g></g><g class="sk-fg"><g transform="translate(33 59.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G</tspan></text></g><g transform="translate(595 59.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G'</tspan></text></g></g></svg></figure>

[!תשובה]
לא. כאן $G'$ הוא גדול ככל האפשר בלי לגעת ב־$h, i, j$ ו־$k$: הוא תת־גרף של $G$ (כל הקשתות של $G$ בין הקודקודים שנבחרו נמצאות בו). אבל הוא **לא קשיר**: אין מסלול מ־$a$ ל־$e$. הוא מורכב משני רכיבי קשירות, $\lbrace a, b, c, d \rbrace$ ו־$\lbrace e, f \rbrace$, שהודבקו בציור אחד. רכיב קשירות הוא "אי" אחד בלבד.

[!שאלה]
האם $G'$ הוא רכיב קשירות של $G$?

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="1094" height="409" viewBox="-10 -10 1094 409" role="img" aria-label="row"><g class="sk-under"><rect class="sep" x="0" y="0" width="522" height="388.3" rx="6"/><rect class="sep" x="562" y="0" width="511.2" height="388.3" rx="6"/></g><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(33 59.3)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M95,0L209,0"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/><path class="edge" d="M393.6,60.7L442.4,13.3"/><path class="edge" d="M393.6,87.3L442.4,134.7"/><path class="edge" d="M456,19L456,129"/><path class="edge" d="M247,296L285,296"/></g><g transform="translate(584.2 62.8)"><path class="edge" d="M393.6,60.7L442.4,13.3"/><path class="edge" d="M393.6,87.3L442.4,134.7"/><path class="edge" d="M456,19L456,129"/></g></g><g class="sk-node"><g transform="translate(33 59.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="380" cy="74" r="17"/><text class="label" x="380" y="74" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="456" cy="0" r="17"/><text class="label" x="456" y="0" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="456" cy="148" r="17"/><text class="label" x="456" y="148" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="228" cy="296" r="17"/><text class="label" x="228" y="296" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="304" cy="296" r="17"/><text class="label" x="304" y="296" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="456" cy="296" r="17"/><text class="label" x="456" y="296" dy=".35em" text-anchor="middle">k</text></g><g transform="translate(584.2 62.8)"><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="380" cy="74" r="17"/><text class="label" x="380" y="74" dy=".35em" text-anchor="middle">i</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="456" cy="0" r="17"/><text class="label" x="456" y="0" dy=".35em" text-anchor="middle">h</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="456" cy="148" r="17"/><text class="label" x="456" y="148" dy=".35em" text-anchor="middle">j</text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="0" y="0" dy=".35em" text-anchor="middle"> </text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="456" y="296" dy=".35em" text-anchor="middle"> </text></g></g></g><g class="sk-fg"><g transform="translate(33 59.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G</tspan></text></g><g transform="translate(584.2 62.8)"><text class="title" text-anchor="start"><tspan x="-6.2" y="-35.1" dy=".35em">G'</tspan></text></g></g></svg></figure>

[!תשובה]
כן. $G'$ הוא תת־גרף של $G$ (כל הקשתות של $G$ בין $h, i, j$ נמצאות בו), והוא קשיר: אפשר להגיע מכל אחד משלושת הקודקודים לכל אחד אחר. והוא מקסימלי בהכלה: אם נוסיף לו קודקוד נוסף של $G$, למשל $c$ או $k$, לא יהיה מסלול מהקודקוד החדש אל $h, i, j$, והגרף יפסיק להיות קשיר.

[!שאלה]
האם $G'$ הוא רכיב קשירות של $G$?

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="1094" height="409" viewBox="-10 -10 1094 409" role="img" aria-label="row"><g class="sk-under"><rect class="sep" x="0" y="0" width="522" height="388.3" rx="6"/><rect class="sep" x="562" y="0" width="511.2" height="388.3" rx="6"/></g><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(33 59.3)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M95,0L209,0"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/><path class="edge" d="M393.6,60.7L442.4,13.3"/><path class="edge" d="M393.6,87.3L442.4,134.7"/><path class="edge" d="M456,19L456,129"/><path class="edge" d="M247,296L285,296"/></g><g transform="translate(595 62.8)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M18.1,68.1L209.9,5.9"/><path class="edge" d="M221.8,18L158.2,204"/></g></g><g class="sk-node"><g transform="translate(33 59.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="380" cy="74" r="17"/><text class="label" x="380" y="74" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="456" cy="0" r="17"/><text class="label" x="456" y="0" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="456" cy="148" r="17"/><text class="label" x="456" y="148" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="228" cy="296" r="17"/><text class="label" x="228" y="296" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="304" cy="296" r="17"/><text class="label" x="304" y="296" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="456" cy="296" r="17"/><text class="label" x="456" y="296" dy=".35em" text-anchor="middle">k</text></g><g transform="translate(595 62.8)"><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">a</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">b</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">c</text></g><g class="kx" style="--accent:#00c65a"><circle class="node filled" cx="152" cy="222" r="17"/><text class="label" x="152" y="222" dy=".35em" text-anchor="middle">d</text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="0" y="0" dy=".35em" text-anchor="middle"> </text></g><g class="kx" style="--accent:#00c65a"><text class="label tc" x="456" y="296" dy=".35em" text-anchor="middle"> </text></g></g></g><g class="sk-fg"><g transform="translate(33 59.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G</tspan></text></g><g transform="translate(595 62.8)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G'</tspan></text></g></g></svg></figure>

[!תשובה]
לא! אומנם $G'$ קשיר (אפשר ללכת $a, b, c, d$), והוא מקסימלי, כי אי־אפשר להוסיף לו קודקוד מהגרף בלי לשבור קשירות. אבל רכיב קשירות הוא קודם כל **תת־גרף** של $G$, ו־$G'$ אינו תת־גרף: $a$ ו־$c$ נמצאים ב־$V'$, והקשת $\lbrace a, c \rbrace$ קיימת ב־$G$ אבל חסרה ב־$G'$. אם נוסיף אותה, נקבל את הרכיב $\lbrace a, b, c, d \rbrace$.

---

זכרו: בגרף מכוון **אין** הגדרה של קשירות. תמחקו את זה מהלקסיקון. על גרף מכוון אני בכלל לא יכולה להגיד "קשיר" או "לא קשיר". מה שאני כן יכולה להגיד על גרף מכוון זה שהוא "קשיר חזק" או "לא קשיר חזק", כפי שנלמד בפרק הבא. 

## 8.5 קשירות חזקה

בפרק הקודם ראינו שקשירות מוגדרת רק בגרף לא מכוון. בפרק הזה נלמד שעל גרף מכוון אפשר להגיד שהוא **קשיר חזק** או **לא קשיר חזק**.

> [!הגדרה] הגדרה
> גרף מכוון נקרא **קשיר חזק (Strongly Connected)** אם לכל זוג קודקודים $u, v \in V$ יש מסלול מכוון מ־$u$ ל־$v$, וגם מסלול מכוון מ־$v$ ל־$u$.

> [!הגדרה] הגדרה
> יהי $G$ גרף מכוון, ויהי $G'$ תת־גרף של $G$. 
> 
> $G'$ ייקרא **רכיב קשירות חזקה (Strongly Connected Component)**, או בקיצור רק"ח, אם הוא קשיר חזק ומקסימלי בהכלה. 

ובעברית פשוטה: קשירות חזקה אומרת שאני יכולה להגיע מכל אחד לכל אחד במסלול מכוון. ושימו לב ל"וגם": לא מספיק שאפשר להגיע מ־$u$ ל־$v$, צריך שאפשר יהיה גם לחזור.

כל גרף מכוון אפשר לחלק לתתי־גרפים זרים, שהם רכיבי הקשירות החזקה שלו.

---

נתון הגרף המכוון הבא:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="206" height="128" viewBox="-27 -27 206 128" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M19,0L51,0"/><path class="head" d="M57,0L49,3.6L49,-3.6Z"/><path class="edge" d="M95,0L127,0"/><path class="head" d="M133,0L125,3.6L125,-3.6Z"/><path class="edge" d="M152,19L152,49"/><path class="head" d="M152,55L148.4,47L155.6,47Z"/><path class="edge" d="M138.4,60.7L93.9,17.4"/><path class="head" d="M89.6,13.3L97.9,16.3L92.8,21.4Z"/></g><g class="sk-node"><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">D</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">C</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">K</text></g><g class="sk-fg"></g></svg></figure>

[!שאלה]
מהם רכיבי הקשירות החזקה בגרף?

[!תשובה]
במקרה הזה, $A$, $B$ ו־$C$ הם רכיב קשירות חזקה: מ־$A$ אני יכולה להגיע גם ל־$B$ וגם ל־$C$, מ־$B$ אני יכולה להגיע גם ל־$C$ וגם ל־$A$, ומ־$C$ אני יכולה להגיע גם ל־$A$ וגם ל־$B$. $D$ הוא רכיב קשירות חזקה בפני עצמו. וגם $K$, שהוא קודקוד בודד, הוא רכיב קשירות חזקה בפני עצמו.

[!שאלה]
למה $\lbrace A, B, C \rbrace$ ו־$D$ לא מהווים רכיב קשירות חזקה אחד?

[!תשובה]
כי מ־$D$ אפשר להגיע ל־$A$, ל־$B$ ול־$C$, אבל מ־$A$, $B$ ו־$C$ אי־אפשר להגיע ל־$D$. ולכן $D$ הוא רכיב קשירות חזקה בפני עצמו, ו־$\lbrace A, B, C \rbrace$ הוא רכיב קשירות חזקה בפני עצמו.

[!שאלה]
מי בגרף הוא מקור, ומי בור?

[!תשובה]
כאן כבר מותר לשאול, כי זה גרף מכוון. $D$ הוא מקור: יוצאות ממנו קשתות, אבל לא נכנסות אליו קשתות. ו־$K$ הוא גם מקור וגם בור, כי לא נכנסת אליו ולא יוצאת ממנו אף קשת. וזה לגיטימי לגמרי.

## 8.6 גרפים מיוחדים

בפרק הזה נלמד על כל מיני גרפים מיוחדים.

> [!הגדרה] הגדרה
> **עץ (Tree):** גרף לא מכוון, קשיר וחסר מעגלים.

> [!הגדרה] הגדרה
> **יער (Forest):** אוסף של עצים, כלומר גרף לא מכוון חסר מעגלים (קשיר או לא).

הנה שלושה גרפים על אותם חמישה קודקודים:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="906" height="229" viewBox="-10 -10 906 229" role="img" aria-label="row"><g class="sk-bg"><g transform="translate(253 43.3)"><path class="hls" stroke-width="13" d="M228,74L152,148L304,148L228,74Z"/></g></g><g class="sk-edge"><g transform="translate(-59 43.3)"><path class="edge" d="M138.4,13.3L89.6,60.7"/><path class="edge" d="M165.6,13.3L214.4,60.7"/><path class="edge" d="M214.4,87.3L165.6,134.7"/><path class="edge" d="M241.6,87.3L290.4,134.7"/></g><g transform="translate(253 43.3)"><path class="edge" d="M138.4,13.3L89.6,60.7"/><path class="edge" d="M165.6,13.3L214.4,60.7"/><path class="edge" d="M214.4,87.3L165.6,134.7"/><path class="edge" d="M241.6,87.3L290.4,134.7"/><path class="edge" d="M171,148L285,148"/></g><g transform="translate(565 43.3)"><path class="edge" d="M138.4,13.3L89.6,60.7"/><path class="edge" d="M214.4,87.3L165.6,134.7"/><path class="edge" d="M241.6,87.3L290.4,134.7"/></g></g><g class="sk-node"><g transform="translate(-59 43.3)"><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">C</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">D</text><circle class="node" cx="304" cy="148" r="17"/><text class="label" x="304" y="148" dy=".35em" text-anchor="middle">E</text></g><g transform="translate(253 43.3)"><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">C</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">D</text><circle class="node" cx="304" cy="148" r="17"/><text class="label" x="304" y="148" dy=".35em" text-anchor="middle">E</text></g><g transform="translate(565 43.3)"><circle class="node" cx="152" cy="0" r="17"/><text class="label" x="152" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">C</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">D</text><circle class="node" cx="304" cy="148" r="17"/><text class="label" x="304" y="148" dy=".35em" text-anchor="middle">E</text></g></g><g class="sk-fg"><g transform="translate(-59 43.3)"><text class="title" direction="rtl" text-anchor="start"><tspan x="321" y="-35.1" dy=".35em">עץ</tspan></text></g><g transform="translate(253 43.3)"><text class="title" direction="rtl" text-anchor="start"><tspan x="321" y="-35.1" dy=".35em">יש מעגל</tspan></text></g><g transform="translate(565 43.3)"><text class="title" direction="rtl" text-anchor="start"><tspan x="321" y="-35.1" dy=".35em">יער</tspan></text></g></g></svg></figure>

נתחיל מהגרף השמאלי: הוא עץ, כי הוא קשיר (מכל קודקוד אפשר להגיע לכל קודקוד), ואין בו אף מעגל. עכשיו בואו נראה מה קורה כששוברים כל אחד משני התנאים. בגרף האמצעי **יש מעגל** הוספתי קשת בין $D$ ל־$E$, והתקבל המעגל $C, D, E$, ולכן זה כבר לא עץ. ובגרף הימני מחקתי את הקשת בין $A$ ל־$C$, והגרף התפצל לשני חלקים, כלומר הוא כבר לא קשיר, ולכן גם הוא לא עץ. כל אחד משני החלקים הוא עץ בפני עצמו, ולכן אוסף שני העצים האלה הוא יער. 

(תכלס' אם רוצים לדייק, אז גם הגרף השמאלי הוא יער, יער שיש בו עץ אחד).

___

> [!הגדרה] הגדרה
> **גרף שלם (Complete Graph)**, שנקרא גם **קליקה (Clique)**: גרף שבו כל זוג קודקודים מחובר בקשת. את הגרף השלם על $n$ קודקודים מסמנים ב־$K_n$. 

לדוגמה, ככה נראה $K_4$, כלומר הגרף השלם על 4 קודקודים:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="130" height="128" viewBox="-27 -27 130 128" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M19,0L57,0"/><path class="edge" d="M13.6,13.3L62.4,60.7"/><path class="edge" d="M0,19L0,55"/><path class="edge" d="M76,19L76,55"/><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M57,74L19,74"/></g><g class="sk-node"><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">2</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">3</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">4</text></g><g class="sk-fg"></g></svg></figure>

כמה קשתות יש ב־$K_n$? כל קודקוד מחובר לכל $n-1$ הקודקודים האחרים, ולכן סך הכול יש $n(n-1)$ "קצוות" של קשתות. אבל כל קשת נספרה פעמיים, פעם מכל אחד משני הקודקודים שהיא מחברת, ולכן מחלקים ב־2:

$$
\frac{n(n-1)}{2} = \binom{n}{2}
$$

אפשר לראות את זה גם ישירות: בגרף שלם יש קשת בכל זוג קודקודים, ויש $\binom{n}{2}$ דרכים לבחור זוג קודקודים. 

וזה בדיוק המקרה שבו החסם [[graph-concepts/07-basic-definitions#7.4 כמה קשתות יכולות להיות בגרף?|מפרק 7.4]] מתקיים בשוויון: בגרף שלם אין אף זוג קודקודים בלי קשת, ולכן אי־אפשר להוסיף לו עוד קשת.

___

> [!הגדרה] הגדרה
> **גרף דו־צדדי (Bipartite Graph):** גרף שבו אפשר לחלק את הקודקודים לשתי קבוצות זרות, כך שכל קשת מחברת קודקוד מקבוצה אחת לקודקוד בקבוצה השנייה.

הנה שני גרפים:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="565" height="266" viewBox="-10 -10 565 266" role="img" aria-label="row"><g class="sk-bg"><g transform="translate(25.2 51.3)"><g class="kx" style="--accent:#3280ff"><rect class="group solid" x="-25" y="-25" width="50" height="198" rx="16"/></g><g class="kx" style="--accent:#fc7100"><rect class="group solid" x="203" y="-25" width="50" height="198" rx="16"/></g></g></g><g class="sk-edge"><g transform="translate(25.2 51.3)"><path class="edge" d="M19,0L209,0"/><path class="edge" d="M18.1,5.9L209.9,68.1"/><path class="edge" d="M19,74L209,74"/><path class="edge" d="M18.1,142.1L209.9,79.9"/><path class="edge" d="M19,148L209,148"/></g><g transform="translate(375.4 98.8)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M89.6,13.3L138.4,60.7"/><path class="edge" d="M19,74L133,74"/></g></g><g class="sk-node"><g transform="translate(25.2 51.3)"><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">A</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="228" cy="0" r="17"/><text class="label" x="228" y="0" dy=".35em" text-anchor="middle">X</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="228" cy="74" r="17"/><text class="label" x="228" y="74" dy=".35em" text-anchor="middle">Y</text></g><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">B</text></g><g class="kx" style="--accent:#3280ff"><circle class="node filled" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">C</text></g><g class="kx" style="--accent:#fc7100"><circle class="node filled" cx="228" cy="148" r="17"/><text class="label" x="228" y="148" dy=".35em" text-anchor="middle">Z</text></g></g><g transform="translate(375.4 98.8)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">P</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">Q</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">R</text></g></g><g class="sk-fg"><g transform="translate(25.2 51.3)"><g class="kx" style="--accent:#3280ff"><text class="note" direction="rtl" text-anchor="middle"><tspan x="0" y="186.5" dy=".35em">קבוצה 1</tspan></text></g><g class="kx" style="--accent:#fc7100"><text class="note" direction="rtl" text-anchor="middle"><tspan x="228" y="186.5" dy=".35em">קבוצה 2</tspan></text></g><text class="title" direction="rtl" text-anchor="start"><tspan x="253.2" y="-43.1" dy=".35em">דו־צדדי</tspan></text></g><g transform="translate(375.4 98.8)"><text class="title" direction="rtl" text-anchor="start"><tspan x="169" y="-35.1" dy=".35em">משולש</tspan></text></g></g></svg></figure>

בגרף הדו־צדדי חילקתי את הקודקודים לשתי קבוצות, $\lbrace A, B, C \rbrace$ בכחול ו־$\lbrace X, Y, Z \rbrace$ בכתום. כל הקשתות עוברות בין כחול לכתום, ואין אף קשת בין שני קודקודים בצבע זהה, ולכן הגרף דו־צדדי. שימו לב שלא חייבות להיות כל הקשתות האפשריות בין שני הצדדים: למשל, אין כאן קשת בין $B$ ל־$X$.

לעומת זאת, משולש הוא לא גרף דו־צדדי. בכל חלוקה של שלושת הקודקודים שלו לשתי קבוצות, שניים מהם נופלים באותה קבוצה, ובין שניים כאלה יש קשת, כי במשולש כל זוג קודקודים מחובר. כלומר תהיה קשת בתוך קבוצה אחת, וזה בדיוק מה שההגדרה אוסרת.

___

ולסיום, עוד הגדרה אחת, והפעם דווקא על גרף **מכוון** (בניגוד לשאר הגרפים של הפרק הזה שהיו לא מכוונים): הגרף ההופכי.

> [!הגדרה] הגדרה
> יהי $G = (V, E)$ גרף מכוון. **הגרף ההופכי (Transpose Graph)** של $G$ הוא הגרף $G^T = (V, E^T)$, כאשר:
>
> $$
> E^T = \lbrace (v, u) \mid (u, v) \in E \rbrace
> $$

ובעברית פשוטה: לוקחים את אותה קבוצה של קודקודים שיש בגרף המקורי, וכל קשת הופכים לה את הכיוון. כל קשת $(A, B)$ הופכת להיות הקשת $(B, A)$ ב־$G^T$. (רושמים אותו כ־$G$ עם $T$ למעלה, כאילו $G$ בחזקת $T$.)

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="432" height="155" viewBox="-10 -10 432 155" role="img" aria-label="row"><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(17 43.3)"><path class="edge" d="M62.4,13.3L17.9,56.6"/><path class="head" d="M13.6,60.7L16.8,52.6L21.9,57.7Z"/><path class="edge" d="M89.6,13.3L134.1,56.6"/><path class="head" d="M138.4,60.7L130.1,57.7L135.2,52.6Z"/><path class="edge" d="M19,74L127,74"/><path class="head" d="M133,74L125,77.6L125,70.4Z"/></g><g transform="translate(243 43.3)"><path class="edge" d="M13.6,60.7L58.1,17.4"/><path class="head" d="M62.4,13.3L59.2,21.4L54.1,16.3Z"/><path class="edge" d="M138.4,60.7L93.9,17.4"/><path class="head" d="M89.6,13.3L97.9,16.3L92.8,21.4Z"/><path class="edge" d="M133,74L25,74"/><path class="head" d="M19,74L27,70.4L27,77.6Z"/></g></g><g class="sk-node"><g transform="translate(17 43.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">C</text></g><g transform="translate(243 43.3)"><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">C</text></g></g><g class="sk-fg"><g transform="translate(17 43.3)"><text class="title" direction="rtl" text-anchor="start"><tspan x="169" y="-35.1" dy=".35em">הגרף G</tspan></text></g><g transform="translate(243 43.3)"><text class="title" direction="rtl" text-anchor="start"><tspan x="169" y="-35.1" dy=".35em">הגרף ההופכי</tspan></text></g></g></svg></figure>

___

> [!אמלק] אמל"ק
> - **מסלול:** סדרת קודקודים שבה כל שני קודקודים עוקבים מחוברים בקשת. האורך שלו הוא מספר הקודקודים פחות 1, ולמסלול תמיד יש כיוון, גם בגרף לא מכוון.
> - **מסלול פשוט:** בלי חזרה על קודקודים. גרף פשוט יכול להכיל מסלולים לא פשוטים.
> - **מעגל:** מסלול שהקודקוד הראשון בו זהה לאחרון (מאורך 1 לפחות בגרף מכוון, ו־3 לפחות בגרף לא מכוון). **מעגל פשוט:** חוץ מהראשון והאחרון, אין חזרות.
> - **גרף מכוון חסר מעגלים:** יכולות להיות בו יותר מ־$n-1$ קשתות.
> - **קשירות:** מוגדרת רק בגרף לא מכוון. גרף קשיר הוא גרף שיש בו מסלול בין כל שני קודקודים, ורכיב קשירות הוא תת־גרף קשיר ומקסימלי בהכלה.
> - **קשירות חזקה:** מוגדרת בגרף מכוון. צריך מסלול מכוון מכל קודקוד לכל קודקוד, בשני הכיוונים. רכיב קשירות חזקה הוא תת־גרף קשיר חזק ומקסימלי בהכלה.
> - **גרפים מיוחדים:** עץ (קשיר וחסר מעגלים), יער (אוסף עצים), גרף שלם (בדיוק $\binom{n}{2}$ קשתות) וגרף דו־צדדי (כל הקשתות בין שני צדדים).
> - **הגרף ההופכי:** בגרף מכוון $G$, הגרף $G^T$ מתקבל מהיפוך הכיוון של כל קשת, כשהקודקודים נשארים אותם קודקודים.
