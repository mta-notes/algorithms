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
  step : מתחילים ב־4, והוא מאפיר.
    style 1, 2, 3, 5, 6, 7, 8 opaque color white
    style 4 opaque color neutral-500
  step : הראשון ברשימה של 4 הוא 2, והוא לבן: קשת עץ $4 \to 2$, ו־2 מאפיר.
    remove 2 -- 4
    4 -> 2
    style 1, 3, 5, 6, 7, 8 opaque color white
    style 4, 2 opaque color neutral-500
    style 4 -> 2 bold color green
  step : 2 מדלג על 4, כי הצלע $\lbrace 4,2 \rbrace$ כבר סווגה. הבא ברשימה הוא 3, לבן: קשת עץ $2 \to 3$, ו־3 מאפיר.
    remove 2 -- 3
    2 -> 3
    style 1, 5, 6, 7, 8 opaque color white
    style 4, 2, 3 opaque color neutral-500
    style 4 -> 2, 2 -> 3 bold color green
  step : ב־3 הצלע אל 2 כבר סווגה, והבא ברשימה הוא 4, אפור: קשת חוזרת $3 \to 4$.
    remove 3 -- 4
    3 -> 4
    style 1, 5, 6, 7, 8 opaque color white
    style 4, 2, 3 opaque color neutral-500
    style 4 -> 2, 2 -> 3 bold color green
    style 3 -> 4 dashed color red
  step : נמשיך ב־3. הבא ברשימה הוא 6, והוא לבן: קשת עץ $3 \to 6$, ו־6 מאפיר.
    remove 3 -- 6
    3 -> 6
    style 1, 5, 7, 8 opaque color white
    style 4, 2, 3, 6 opaque color neutral-500
    style 4 -> 2, 2 -> 3, 3 -> 6 bold color green
    style 3 -> 4 dashed color red
  step : ב־6 הצלע אל 3 כבר סווגה, והבא ברשימה הוא 7, לבן: קשת עץ $6 \to 7$, ו־7 מאפיר.
    remove 6 -- 7
    6 -> 7
    style 1, 5, 8 opaque color white
    style 4, 2, 3, 6, 7 opaque color neutral-500
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7 bold color green
    style 3 -> 4 dashed color red
  step : ב־7 הצלע אל 6 כבר סווגה, והבא ברשימה הוא 8, לבן: קשת עץ $7 \to 8$, ו־8 מאפיר.
    remove 7 -- 8
    7 -> 8
    style 1, 5 opaque color white
    style 4, 2, 3, 6, 7, 8 opaque color neutral-500
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 8 bold color green
    style 3 -> 4 dashed color red
  step : ב־8 הראשון ברשימה הוא 6, והוא אפור: קשת חוזרת $8 \to 6$.
    remove 6 -- 8
    8 -> 6
    style 1, 5 opaque color white
    style 4, 2, 3, 6, 7, 8 opaque color neutral-500
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 8 bold color green
    style 3 -> 4, 8 -> 6 dashed color red
  step : 8 משחיר, כי הצלע אל 7 כבר סווגה. הרקורסיה חוזרת ל־7, והבא ברשימה שלו הוא 5, לבן: קשת עץ $7 \to 5$, ו־5 מאפיר.
    style 1, 5 opaque color white
    style 4, 2, 3, 6, 7 opaque color neutral-500
    style 8 opaque color black
    style 7 -> 8 bold color green/40
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7 bold color green
    style 3 -> 4, 8 -> 6 dashed color red
    then
    remove 5 -- 7
    7 -> 5
    style 5 opaque color neutral-500
    style 7 -> 5 bold color green
  step : ב־5 הצלע אל 7 כבר סווגה, והבא ברשימה הוא 1, לבן: קשת עץ $5 \to 1$, ו־1 מאפיר.
    remove 1 -- 5
    5 -> 1
    style 4, 2, 3, 6, 7, 5, 1 opaque color neutral-500
    style 8 opaque color black
    style 7 -> 8 bold color green/40
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 5, 5 -> 1 bold color green
    style 3 -> 4, 8 -> 6 dashed color red
  step : ב־1 הצלע אל 5 כבר סווגה, והבא ברשימה הוא 4, אפור: קשת חוזרת $1 \to 4$.
    remove 1 -- 4
    1 -> 4
    style 4, 2, 3, 6, 7, 5, 1 opaque color neutral-500
    style 8 opaque color black
    style 7 -> 8 bold color green/40
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 5, 5 -> 1 bold color green
    style 3 -> 4, 8 -> 6, 1 -> 4 dashed color red
  step : האחרון ברשימה של 1 הוא 2, וגם הוא אפור: קשת חוזרת $1 \to 2$.
    remove 1 -- 2
    1 -> 2
    style 4, 2, 3, 6, 7, 5, 1 opaque color neutral-500
    style 8 opaque color black
    style 7 -> 8 bold color green/40
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 5, 5 -> 1 bold color green
    style 3 -> 4, 8 -> 6, 1 -> 4, 1 -> 2 dashed color red
  step : הרקורסיה חוזרת מ־1 עד 4. בדרך כל קודקוד מוצא שהצלעות שנשארו לו כבר סווגו, ומשחיר, והקשת שהובילה אליו מחווירה.
    style 2, 3, 4, 5, 6, 7 opaque color neutral-500
    style 1, 8 opaque color black
    style 7 -> 8, 5 -> 1 bold color green/40
    style 4 -> 2, 2 -> 3, 3 -> 6, 6 -> 7, 7 -> 5 bold color green
    style 3 -> 4, 8 -> 6, 1 -> 4, 1 -> 2 dashed color red
    then
    style 5 opaque color black
    style 7 -> 5 bold color green/40
    then
    style 7 opaque color black
    style 6 -> 7 bold color green/40
    then
    style 6 opaque color black
    style 3 -> 6 bold color green/40
    then
    style 3 opaque color black
    style 2 -> 3 bold color green/40
    then
    style 2 opaque color black
    style 4 -> 2 bold color green/40
    then
    style 4 opaque color black
```
