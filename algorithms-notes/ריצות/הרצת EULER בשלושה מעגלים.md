```sketcode
graph
  1 -- 2, 3
  2 -- 3, 4, 5
  3 -- 4, 5
  4 -- 5, 6
  5 -- 6
  annotations after
  layout grid
    .  1  .
    2  .  3
    4  .  5
    .  6  .
  step : $L = (1)$\nFind-Circuit הראשונה, מ־1.\nמתחילים מקודקוד 1, והטבעת המקווקווה מסמנת אותו כקודקוד שבו המעגל מתחיל.
    style 1 color blue
    ring 1 color blue
  step : $L = (1, 2)$\nבונים רשימה מקושרת. 1 הולך ל־2 (זה מקרי לגמרי, הוא יכול היה ללכת גם ל־3, אבל זו דוגמת הרצה). אחרי שהלכתי ל־2, אני מסמנת את הצלע $\lbrace 1,2 \rbrace$, כי אסור לי ללכת בה פעם נוספת.
    style 1 -> 2 bold color blue
    style 2 color blue
    ring 1 color blue
  step : $L = (1, 2, 3)$\nל־2 יש עכשיו את האפשרויות הבאות: הוא יכול ללכת ל־3, ל־4 או ל־5. ל־1 הוא לא יכול ללכת, כי בצלע $\lbrace 1,2 \rbrace$ כבר הלכו. נניח סתם שרירותית שהוא הולך ל־3.
    style 1 -> 2 bold color blue/40
    style 2 -> 3 bold color blue
    style 3 color blue
    ring 1 color blue
  step : $L = (1, 2, 3, 1)$\n3 יכול ללכת ל־4, ל־5 או ל־1. נניח שהוא הולך ל־1.\nוהנה, נתקענו! מ־1 אין יותר לאן לזוז, כי שתי הצלעות שלו, $\lbrace 1,2 \rbrace$ ו־$\lbrace 1,3 \rbrace$, מסומנות. וזה לא מקרי: כמו שטענתי, ונוכיח בפרק הבא, Find-Circuit נתקעת רק בקודקוד שממנו התחילה, ולכן כשנתקענו, סגרנו מעגל. יש לי את המעגל $(1, 2, 3, 1)$, כתוב כרשימה מקושרת.
    style 1 -> 2, 2 -> 3 bold color blue/40
    style 3 -> 1 bold color blue
    style 1 color blue
  step : $L = (1, 2, 3, 1)$\nסיימנו הרצה אחת של Find-Circuit. עכשיו מחפשים קודקוד עם צלעות לא מסומנות.\nנעבור על המעגל שהרגע קיבלנו, ונבדוק מאיזה קודקוד עדיין יוצאות צלעות לא מסומנות. אני מתחילה ב־1: כל הצלעות שלו מסומנות, ממנו לא תצמח עוד אוזן. ממשיכה ל־2: בהתחלה היו לו 4 צלעות, בשתיים השתמשתי, ונותרו לו שתיים לא מסומנות, $\lbrace 2,4 \rbrace$ ו־$\lbrace 2,5 \rbrace$.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 color orange
    ring 2 color orange
  step : $L = (1, 2, 3, 1)$, אוזן: $(2, 4)$\nאז מריצים Find-Circuit בפעם השנייה, מ־2. 2 יכול ללכת ל־4 או ל־5 (לא ל־3 ולא ל־1, כי בצלעות האלה כבר צעדנו). נניח שהוא הולך ל־4, ומסמנים.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4 bold color orange
    style 4 color orange
    ring 2 color orange
  step : $L = (1, 2, 3, 1)$, אוזן: $(2, 4, 3)$\nמ־4 יש לי ברירה: אני יכולה ללכת ל־3, ל־5 או ל־6. נניח שאני הולכת ל־3.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4 bold color orange/40
    style 4 -> 3 bold color orange
    style 3 color orange
    ring 2 color orange
  step : $L = (1, 2, 3, 1)$, אוזן: $(2, 4, 3, 5)$\n3 מסתכל מסביב: בצלעות $\lbrace 1,3 \rbrace$ ו־$\lbrace 2,3 \rbrace$ כבר הלכתי, ובצלע $\lbrace 3,4 \rbrace$ הרגע הלכתי, ואין לו ברירה אלא ללכת ל־5.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4, 4 -> 3 bold color orange/40
    style 3 -> 5 bold color orange
    style 5 color orange
    ring 2 color orange
  step : $L = (1, 2, 3, 1)$, אוזן: $(2, 4, 3, 5, 2)$\n5 יכול ללכת ל־4, ל־6 או ל־2. נניח שהוא הולך ל־2, ושוב, נתקעתי: כל הצלעות של 2 מסומנות. המעגל השני הוא $(2, 4, 3, 5, 2)$.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4, 4 -> 3, 3 -> 5 bold color orange/40
    style 5 -> 2 bold color orange
    style 2 color orange
  step : $L = (1, 2, 4, 3, 5, 2, 3, 1)$\nלפני שמחפשים את האוזן הבאה, קודם מדביקים את האוזן שמצאנו, כמו שתיארתי בפרק הקודם. המעגל החדש מתחיל ונגמר ב־2, ולכן הוא מחליף את ה־2 במעגל הראשון: אני הולכת לפי $(1, 2, 3, 1)$, ובמקום ה־2 אני עושה קודם את כל הסיבוב החדש, מ־2 ועד שאני חוזרת ל־2, ורק אחר כך ממשיכה ל־3 ול־1:\n$(1, {\color{#e67e22}2, 4, 3, 5, 2}, 3, 1)$
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4, 4 -> 3, 3 -> 5, 5 -> 2 bold color orange/40
  step : $L = (1, 2, 4, 3, 5, 2, 3, 1)$\nממשיכים לחפש. 2 כבר גמור. ב־4 יש עוד צלעות לא מסומנות, $\lbrace 4,5 \rbrace$ ו־$\lbrace 4,6 \rbrace$. מצוין.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4, 4 -> 3, 3 -> 5, 5 -> 2 bold color orange/40
    style 4 color green
    ring 4 color green
  step : $L = (1, 2, 4, 3, 5, 2, 3, 1)$, אוזן: $(4, 6)$\nנפעיל את Find-Circuit בפעם השלישית, מ־4. 4 לא יכול ללכת ל־3 או ל־2, כי אלה צלעות מסומנות. הוא יכול ללכת ל־5 או ל־6. נניח שהוא הולך ל־6.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4, 4 -> 3, 3 -> 5, 5 -> 2 bold color orange/40
    style 4 -> 6 bold color green
    style 6 color green
    ring 4 color green
  step : $L = (1, 2, 4, 3, 5, 2, 3, 1)$, אוזן: $(4, 6, 5)$\nל־6 נותרה רק הצלע ל־5, אז הוא הולך ל־5.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4, 4 -> 3, 3 -> 5, 5 -> 2 bold color orange/40
    style 4 -> 6 bold color green/40
    style 6 -> 5 bold color green
    style 5 color green
    ring 4 color green
  step : $L = (1, 2, 4, 3, 5, 2, 3, 1)$, אוזן: $(4, 6, 5, 4)$\n5 מסתכל: הכול מסומן, ונותרה רק הצלע $\lbrace 5,4 \rbrace$. חזרתי ל־4, נתקעתי, וכמובן נתקעתי דווקא ב־4. המעגל השלישי הוא $(4, 6, 5, 4)$.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4, 4 -> 3, 3 -> 5, 5 -> 2 bold color orange/40
    style 4 -> 6, 6 -> 5 bold color green/40
    style 5 -> 4 bold color green
    style 4 color green
  step : $L = (1, 2, 4, 6, 5, 4, 3, 5, 2, 3, 1)$\nגם את המעגל הזה מדביקים. הוא מתחיל ונגמר ב־4, ולכן הוא מחליף את ה־4 ברשימה $L$: כשאני מגיעה ל־4, אני עושה קודם את הסיבוב 6, 5, 4, ורק אז ממשיכה ל־3:\n$(1, 2, {\color{#27ae60}4, 6, 5, 4}, 3, 5, 2, 3, 1)$
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4, 4 -> 3, 3 -> 5, 5 -> 2 bold color orange/40
    style 4 -> 6, 6 -> 5, 5 -> 4 bold color green/40
  step : $L = (1, 2, 4, 6, 5, 4, 3, 5, 2, 3, 1)$\nסיום. האלגוריתם ימשיך ויבדוק את שאר הקודקודים ברשימה, יראה שלכולם כל הצלעות מסומנות, ויבין שסיים.
    style 1 -> 2, 2 -> 3, 3 -> 1 bold color blue/40
    style 2 -> 4, 4 -> 3, 3 -> 5, 5 -> 2 bold color orange/40
    style 4 -> 6, 6 -> 5, 5 -> 4 bold color green/40
```
