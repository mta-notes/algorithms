---
title: "מעגל ומסלול המילטון"
group: "אוילר והמילטון"
topic: 5
aliases: ["euler-circuit/20-hamiltonian-cycle"]
---

## 18.1 מה זה מעגל המילטון?

> [!הגדרה] מעגל המילטון
> **מעגל המילטון (Hamiltonian Cycle):** מעגל שמבקר בכל הקודקודים של הגרף, ובכל קודקוד בדיוק פעם אחת (חוץ מקודקוד ההתחלה).

> [!הגדרה] מסלול המילטון
> **מסלול המילטון (Hamiltonian Path):** מסלול שמבקר בכל הקודקודים של הגרף, ובכל קודקוד בדיוק פעם אחת.

ובעברית פשוטה: אוילר מתעניין בקשתות, והמילטון בקודקודים. מעגל המילטון לא רוצה לבקר בכל הקשתות: מבחינתו, אם הוא לא מבקר בכל הקשתות, זה בסדר גמור. אבל הוא כן רוצה לבקר בכל הקודקודים, כל אחד בדיוק פעם אחת.

זה עלול לבלבל בהתחלה, אז אני מדגישה:

> [!מלכודת] מלכודת
> אוילר והמילטון נשמעים דומים, אבל הם הפוכים לגמרי. 
> - **אוילר:** כל **קשת** פעם אחת.
> - **המילטון:** כל **קודקוד** פעם אחת.

> [!פלשבק] פלשבק
> [[graph-concepts/08-paths-cycles-connectivity#8.6 גרפים מיוחדים|גרף שלם]] הוא גרף שבו כל זוג קודקודים מחובר בקשת. את הגרף השלם על $n$ קודקודים מסמנים ב־$K_n$, ויש בו $\binom{n}{2}$ קשתות.

[!שאלה]
האם ב־$K_4$ יש מעגל אוילר?

[!תשובה]
לא. מעגל אוילר חייב לעבור על כל הקשתות, ולפי [[euler-and-hamilton/16-euler-circuit#16.2 המשפט|המשפט מפרק 16.2]], גרף לא מכוון וקשיר הוא אוילריאני רק אם הדרגות של כל הקודקודים שלו זוגיות. ב־$K_4$ כל קודקוד מחובר לשלושת האחרים, ולכן הדרגה של כל אחד מארבעת הקודקודים היא 3, וזה מספר אי־זוגי. אז $K_4$ לא אוילריאני.

[!שאלה]
האם ב־$K_4$ יש מסלול אוילר?

[!תשובה]
גם לא. לפי [[euler-and-hamilton/17-euler-path#17.1 מה זה מסלול אוילר?|המשפט מפרק 17.1]], בגרף לא מכוון וקשיר יש מסלול אוילר רק אם יש בו 0 או 2 קודקודים בעלי דרגה אי־זוגית. ב־$K_4$ יש 4 כאלה, וארבעה זה לא 0 ולא 2. מסלול אכן סולח לנו על שני קודקודים אי־זוגיים, הקודקוד שבו מתחילים והקודקוד שבו מסיימים, אבל ארבעה זה כבר יותר מדי.

[!שאלה]
האם ב־$K_4$ יש מעגל המילטון?

[!תשובה]
כן! הנה דוגמה למעגל: מתחילים ב־$A$, עוברים ל־$B$, משם ל־$D$, אחר כך ל־$C$, וחוזרים ל־$A$. 

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="130" height="128" viewBox="-27 -27 130 128" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M19,0L57,0"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M0,19L0,55"/></g><path class="edge" d="M13.6,13.3L62.4,60.7"/><path class="edge" d="M62.4,13.3L13.6,60.7"/><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M76,19L76,55"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M19,74L57,74"/></g></g><g class="sk-node"><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">C</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">D</text></g><g class="sk-fg"></g></svg></figure>

ביקרנו בכל ארבעת הקודקודים, כל אחד בדיוק פעם אחת (חוץ מ־$A$, שבו התחלנו וסיימנו). מתוך 6 הקשתות של $K_4$ השתמשנו ב־4, ולא נגענו בקשתות $\lbrace A,D \rbrace$ ו־$\lbrace B,C \rbrace$. וזה בסדר גמור, כי מעגל המילטון לא חייב לעבור על כל הקשתות.

[!שאלה]
האם ב־$K_4$ יש מסלול המילטון?

[!תשובה]
כן. מה שענינו בשאלה הקודמת נכון גם כאן, כי כל מעגל הוא גם מסלול. אבל אם אתם רוצים לגוון, הנה סתם מסלול אחר:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="130" height="128" viewBox="-27 -27 130 128" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M19,0L57,0"/></g><path class="edge" d="M0,19L0,55"/><path class="edge" d="M13.6,13.3L62.4,60.7"/><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M62.4,13.3L13.6,60.7"/></g><path class="edge" d="M76,19L76,55"/><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M19,74L57,74"/></g></g><g class="sk-node"><circle class="node" cx="0" cy="0" r="17"/><text class="label" x="0" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">C</text><circle class="node" cx="76" cy="74" r="17"/><text class="label" x="76" y="74" dy=".35em" text-anchor="middle">D</text></g><g class="sk-fg"></g></svg></figure>

המסלול $(A, B, C, D)$ מבקר בכל ארבעת הקודקודים בדיוק פעם אחת, מתחיל ב־$A$ ונגמר ב־$D$.

---

עוד דוגמה: הגרף של הדודקאהדרון (20 קודקודים ו־30 קשתות), עם מעגל המילטון שבו בכתום. המעגל עובר בכל 20 הקודקודים בדיוק פעם אחת, ובוודאי לא בכל 30 הקשתות.

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="441" height="419" viewBox="-0.3 -8.5 441 419" role="img" aria-label="graph"><g class="sk-bg"></g><g class="sk-edge"><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M225.3,163.8L271.7,197.2"/></g><path class="edge" d="M214.7,163.8L168.3,197.2"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M225.6,156.7L290.4,118.3"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M275,207.2L257,262.8"/></g><path class="edge" d="M281.9,205.3L339.1,255.7"/><path class="edge" d="M248.5,269L191.5,269"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M252.4,275L222.6,344"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M183,262.8L165,207.2"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M178.5,268.3L102.5,260.7"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M161.6,194.7L145.4,121.3"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M226.2,92L289.8,113"/></g><path class="edge" d="M213.8,92L150.2,113"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M220,83.5L220,36.5"/></g><path class="edge" d="M299.9,120.2L340.1,174.8"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M344,186.5L344,253.5"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M350.2,177.9L394.8,163.1"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M340.1,265.2L299.9,319.8"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M289.8,327L226.2,348"/></g><path class="edge" d="M299.8,330.2L328.2,368.8"/><path class="edge" d="M213.8,348L150.2,327"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M140.1,319.8L99.9,265.2"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M140.2,330.2L111.8,368.8"/></g><path class="edge" d="M96,253.5L96,186.5"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M99.9,174.8L140.1,120.2"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M89.8,177.9L45.2,163.1"/></g><path class="edge" d="M225.3,33.8L395.7,157.2"/><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M214.7,33.8L44.3,157.2"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M399,167.2L334,367.8"/></g><g class="kx" style="--accent:#fc7100"><path class="edge bold col" d="M325.5,374L114.5,374"/></g><path class="edge" d="M106,367.8L41,167.2"/></g><g class="sk-node"><circle class="dot pt" cx="220" cy="160" r="4.5"/><text class="label" x="203.8" y="143.8" dy=".35em" text-anchor="middle">i0</text><circle class="dot pt" cx="277" cy="201" r="4.5"/><text class="label" x="293.2" y="184.8" dy=".35em" text-anchor="middle">i1</text><circle class="dot pt" cx="163" cy="201" r="4.5"/><text class="label" x="144.1" y="201" dy=".35em" text-anchor="middle">i4</text><circle class="dot pt" cx="296" cy="115" r="4.5"/><text class="label" x="312.2" y="98.8" dy=".35em" text-anchor="middle">m1</text><circle class="dot pt" cx="255" cy="269" r="4.5"/><text class="label" x="273.9" y="269" dy=".35em" text-anchor="middle">i2</text><circle class="dot pt" cx="344" cy="260" r="4.5"/><text class="label" x="362.9" y="260" dy=".35em" text-anchor="middle">m3</text><circle class="dot pt" cx="185" cy="269" r="4.5"/><text class="label" x="185" y="287.5" dy=".35em" text-anchor="middle">i3</text><circle class="dot pt" cx="220" cy="350" r="4.5"/><text class="label" x="220" y="368.5" dy=".35em" text-anchor="middle">m5</text><circle class="dot pt" cx="96" cy="260" r="4.5"/><text class="label" x="77.1" y="260" dy=".35em" text-anchor="middle">m7</text><circle class="dot pt" cx="144" cy="115" r="4.5"/><text class="label" x="127.8" y="98.8" dy=".35em" text-anchor="middle">m9</text><circle class="dot pt" cx="220" cy="90" r="4.5"/><text class="label" x="220" y="108.5" dy=".35em" text-anchor="middle">m0</text><circle class="dot pt" cx="220" cy="30" r="4.5"/><text class="label" x="220" y="11.5" dy=".35em" text-anchor="middle">o0</text><circle class="dot pt" cx="344" cy="180" r="4.5"/><text class="label" x="325.1" y="180" dy=".35em" text-anchor="middle">m2</text><circle class="dot pt" cx="401" cy="161" r="4.5"/><text class="label" x="419.9" y="161" dy=".35em" text-anchor="middle">o1</text><circle class="dot pt" cx="296" cy="325" r="4.5"/><text class="label" x="279.8" y="308.8" dy=".35em" text-anchor="middle">m4</text><circle class="dot pt" cx="332" cy="374" r="4.5"/><text class="label" x="348.2" y="390.2" dy=".35em" text-anchor="middle">o2</text><circle class="dot pt" cx="144" cy="325" r="4.5"/><text class="label" x="160.2" y="308.8" dy=".35em" text-anchor="middle">m6</text><circle class="dot pt" cx="108" cy="374" r="4.5"/><text class="label" x="91.8" y="390.2" dy=".35em" text-anchor="middle">o3</text><circle class="dot pt" cx="96" cy="180" r="4.5"/><text class="label" x="114.9" y="180" dy=".35em" text-anchor="middle">m8</text><circle class="dot pt" cx="39" cy="161" r="4.5"/><text class="label" x="20.1" y="161" dy=".35em" text-anchor="middle">o4</text></g><g class="sk-fg"></g></svg></figure>

אז זה מעגל המילטון. עכשיו אפשר לשאול את השאלה המעניינת באמת: איך מוצאים מעגל כזה בגרף כללי? התשובה קצת מפתיעה, ונראה אותה בפרק הבא.

## 18.2 בעיות שקשות מדי למחשב

מעגל המילטון הוא בעיה שהיא, מה שנקרא באופן לא פורמלי, "יותר מדי קשה למחשב". שמעתם על זה, שיש בעיות שהן יותר מדי קשות למחשב? או שעד היום הייתם באשליה שמחשב יכול לפתור כל בעיה שהיא?

יש בעיות שאם מישהו ירד מהשמיים ויראה לי פתרון שלהן, אני אוכל לבדוק אם הוא משקר לי או לא בזמן סביר, מה שנקרא פולינומיאלי. מעגל המילטון היא אחת מהן. אם מישהו ייתן לי גרף ויגיד: "כן, יש פה מעגל המילטון, תראי: את מתחילה בקודקוד הזה, עוברת לזה, עוברת לזה...", אני יכולה לבדוק אם באמת עברתי בכל הקודקודים, וזה אפילו ליניארי. 

אבל אם מישהו ייתן לי גרף כלשהו ולא יגיד לי עליו כלום, כלום, כלום (ואני מדגישה את ה"כלום", כי יש סיטואציות, אולי תראו אותן בשיעורי הבית, שבהן אומרים לכם משהו על הגרף, ואז הבעיה כן פתירה בזמן פולינומיאלי סביר), ושואלים אותי: "האם הגרף המילטוני, כן או לא?", אז כרגע אין אלגוריתם ידוע שפותר את הבעיה הזו בזמן פולינומיאלי.

יש אלגוריתם אקספוננציאלי, וזה ברור וקל: עוברים על כל האפשרויות של כל המעגלים הפוטנציאליים, ובודקים אחד־אחד אם זה מעגל תקין או מעגל עם קשתות מומצאות. אבל אלגוריתם אקספוננציאלי לא מעניין אותי, נכון?

ומצד שני, אין גם חסם תחתון. אתם זוכרים את בעיית המיון במודל ההשוואות: ראינו שאפשר לפתור אותה בזמן $n \log n$, למשל במיון מיזוג, וראינו, על ידי עץ הכרעה, שבלתי אפשרי לפתור אותה במודל ההשוואות בזמן טוב יותר מ־$n \log n$. וזו הוכחה לא פשוטה. אבל היא נתנה לפחות שקט נפשי למדענים: אם מישהו יבקש מאיתנו לשבור את הראש ולבזבז את מיטב זמננו ומוחנו על אלגוריתם שממיין במודל ההשוואות בזמן טוב יותר מ־$n \log n$, לשם לא נלך. על זה לא נבזבז את הזמן שלנו, כי כבר נתנו לנו חסם תחתון. לא נדפוק את הראש בקיר על משהו בלתי אפשרי. ולמרבה הצער, במקרה של המילטון אין חסם תחתון. זה לא שמישהו בא ואומר: "עזבו, חבל לכם על הזמן, אי־אפשר לפתור את הבעיה הזו בזמן פולינומיאלי, קיים חסם תחתון אקספוננציאלי". לא, אין חסם תחתון.

___

מעגל המילטון רחוק מלהיות לבד בעולם הזה. הצטברה במרוצת השנים קבוצה עצומה של בעיות כאלה, נניח כמו בעיית הסוכן הנוסע (שאם היא מעניינת אתכם, תוכלו לקרוא עליה עוד [כאן](https://he.wikipedia.org/wiki/בעיית_הסוכן_הנוסע)).

יש בין כל הבעיות האלה רדוקציות, ולכן המילה רדוקציה כל כך חשובה. מכל אחת מהבעיות בקבוצה הזו, שנקראת **NP־שלמות (NP-Complete)**, יש רדוקציה לכל אחת מהאחרות. ומה זה אומר? פתרת אחת, פתרת את כולן. ואם עד היום לא פתרו אפילו אחת מהן, סביר להניח שאין פתרון (פולינומיאלי, שוב: בזמן אקספוננציאלי אפשר לפתור את זה בלי בעיה).

> [!טענה] טענה: מעגל המילטון הוא NP־שלם
> תהי בעיית מעגל המילטון: בהינתן גרף $G$, האם יש בו מעגל המילטון?
>
> זו בעיה NP־שלמה.

ובעברית פשוטה: קל לבדוק פתרון, קשה למצוא פתרון. פרטים נוספים נלמד בקורס חישוביות וסיבוכיות, יהיה כיף. 

> [!אמלק] אמל"ק
> - **מעגל / מסלול המילטון:** מעגל / מסלול שמבקר בכל **קודקוד** בדיוק פעם אחת. בניגוד לאוילר, לא חייבים לעבור על כל הקשתות.
> - **קל לבדוק, קשה למצוא:** בהינתן מעגל, בודקים בזמן ליניארי שהוא מעגל המילטון. אבל למצוא אחד בגרף כללי אין אלגוריתם פולינומיאלי ידוע. יש רק אלגוריתם אקספוננציאלי, שעובר על כל האפשרויות.
> - **אין חסם תחתון:** בניגוד למיון במודל ההשוואות, אף אחד לא הוכיח שאי־אפשר לפתור את הבעיה בזמן פולינומיאלי.
> - **NP־שלמות:** קבוצה גדולה של בעיות שיש רדוקציה מכל אחת מהן לכל האחרות. פותרים אחת, פותרים את כולן, ואם עד היום אף אחת לא נפתרה, סביר שאין פתרון.
