```sketcode
graph
  1 -- 2
  1 -- 4
  1 -- 5
  2 -- 3
  2 -- 4
  3 -- 4
  3 -- 6
  5 -- 7
  6 -- 7
  6 -- 8
  7 -- 8
  layout grid
    .  .  5  .
    1  2  .  7
    4  3  6  8
  step : אני מתחילה ב־4, והוא מאפיר. הראשון ברשימה שלו הוא 2. הוא לבן, אז נהפוך אותו לאפור ונסמן את הקשת ביניהם כקשת מכוונת $4 \to 2$ בתור קשת עץ.
    remove 2 -- 4
    4 -> 2
    style 1, 3, 5, 6, 7, 8 opaque color white
    style 4, 2 opaque color neutral-500
    style 4 -> 2 bold color green
  step : אנחנו ב־2. הראשון ברשימה שלו הוא 4, אבל הצלע $\lbrace 4,2 \rbrace$ כבר סווגה, ולכן אני לא נוגעת בה. הבא ברשימה הוא 3. קודקוד 3 הוא לבן, ולכן נצייר קשת עץ $2 \to 3$.
    remove 2 -- 3
    2 -> 3
    style 1, 5, 6, 7, 8 opaque color white
    style 4, 2, 3 opaque color neutral-500
    style 4 -> 2, 2 -> 3 bold color green
  step : 3 מאפיר. הראשון ברשימת השכנים של 3 הוא 2, אבל הקודקוד הזה כבר טופל, כי הצלע $\lbrace 2,3 \rbrace$ סווגה, ולכן הבא ברשימה של 3 הוא 4. איזה צבע יש כעת ל־4? אפור. 4 הוא אבא של 2, ו־2 הוא אבא של 3, ואני רואה את 4 אפור: הוא באמת סבא שלי. אז הקשת הזו מכוונת מ־3 ל־4, והיא קשת חוזרת.
    remove 3 -- 4
    3 -> 4
    style 1, 5, 6, 7, 8 opaque color white
    style 4, 2, 3 opaque color neutral-500
    style 4 -> 2, 2 -> 3 bold color green
    style 3 -> 4 dashed color red
  step : אנחנו עדיין ב־3. נמשיך לקודקוד הבא ברשימה שלו, 6. קודקוד 6 לבן, ולכן הקשת $3 \to 6$ היא קשת עץ.
    remove 3 -- 6
    3 -> 6
    style 1, 5, 7, 8 opaque color white
    style 4, 2, 3, 6 opaque color neutral-500
    style 4 -> 2, 2 -> 3, 3 -> 6 bold color green
    style 3 -> 4 dashed color red
  step : עכשיו 6 מאפיר. הצלע אל 3 כבר טופלה, הבא ברשימה של 6 הוא 7. 7 לבן: קשת עץ $6 \to 7$.
    remove 6 -- 7
    6 -> 7
    style 1, 5, 8 opaque color white
    style 4, 2, 3, 6, 7 opaque color neutral-500
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7 bold color green
    style 3 -> 4 dashed color red
  step : 7 מאפיר. הקשת אל 6 כבר טופלה, הבא ברשימה של 7 הוא 8, שהוא לבן: קשת עץ $7 \to 8$.
    remove 7 -- 8
    7 -> 8
    style 1, 5 opaque color white
    style 4, 2, 3, 6, 7, 8 opaque color neutral-500
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 8 bold color green
    style 3 -> 4 dashed color red
  step : 8 מאפיר ומסתכל על הראשון ברשימה שלו, 6. 6 כעת אפור, הוא באמת סבא שלו, ולכן הוא מסווג את הקשת כקשת חוזרת $8 \to 6$.
    remove 6 -- 8
    8 -> 6
    style 1, 5 opaque color white
    style 4, 2, 3, 6, 7, 8 opaque color neutral-500
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 8 bold color green
    style 3 -> 4, 8 -> 6 dashed color red
  step : השכן הנוסף של 8 הוא 7, והצלע הזו כבר טופלה. אין ל־8 עוד שכנים, והוא משחיר. הרקורסיה חוזרת ל־7, הבא ברשימה של 7 הוא 5, והוא עדיין לבן: קשת עץ $7 \to 5$.
    remove 5 -- 7
    7 -> 5
    style 1 opaque color white
    style 4, 2, 3, 6, 7, 5 opaque color neutral-500
    style 8 opaque color black
    style 7 -> 8 bold color green/40
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 5 bold color green
    style 3 -> 4, 8 -> 6 dashed color red
  step : 5 מאפיר. הצלע אל 7 כבר טופלה, הבא ברשימה של 5 הוא 1, שעדיין לבן: קשת עץ $5 \to 1$.
    remove 1 -- 5
    5 -> 1
    style 4, 2, 3, 6, 7, 5, 1 opaque color neutral-500
    style 8 opaque color black
    style 7 -> 8 bold color green/40
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 5, 5 -> 1 bold color green
    style 3 -> 4, 8 -> 6 dashed color red
  step : 1 מאפיר. הצלע אל 5 כבר טופלה. הבא ברשימה של 1 הוא 4: הוא אפור, והוא באמת אב קדמון של 1. אז מ־1 ל־4 זו קשת חוזרת.
    remove 1 -- 4
    1 -> 4
    style 4, 2, 3, 6, 7, 5, 1 opaque color neutral-500
    style 8 opaque color black
    style 7 -> 8 bold color green/40
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 5, 5 -> 1 bold color green
    style 3 -> 4, 8 -> 6, 1 -> 4 dashed color red
  step : והאחרון ברשימה של 1 הוא 2. גם הוא אפור וגם הוא אב קדמון, ולכן גם מ־1 ל־2 זו קשת חוזרת.
    remove 1 -- 2
    1 -> 2
    style 4, 2, 3, 6, 7, 5, 1 opaque color neutral-500
    style 8 opaque color black
    style 7 -> 8 bold color green/40
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 5, 5 -> 1 bold color green
    style 3 -> 4, 8 -> 6, 1 -> 4, 1 -> 2 dashed color red
  step : אחר כך 1 משחיר, והרקורסיה חוזרת ל־5, ל־7, ל־6, ל־3, ל־2, וחוזרת ל־4, שהוא השורש של כל הסיפור שלנו. בדרך, כל אחד מהם עובר על השכנים שנשארו לו, מגלה שכל הצלעות האלה כבר טופלו, ומשחיר.
    style 1, 2, 3, 4, 5, 6, 7, 8 opaque color black
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 8, 7 -> 5, 5 -> 1 bold color green/40
    style 3 -> 4, 8 -> 6, 1 -> 4, 1 -> 2 dashed color red
```
