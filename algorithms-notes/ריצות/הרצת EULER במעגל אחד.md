```sketcode
graph
  1 -- 2, 3
  2 -- 3, 4, 5
  3 -- 4, 5
  4 -- 5, 6
  5 -- 6
  layout grid
    .  1  .
    2  .  3
    4  .  5
    .  6  .
  step : בואו נתאר הרצה נחמדה שבה Find-Circuit הראשונה תמצא את מעגל אוילר בשלמותו.
    style 1 -- 2 bold color blue
    style 2 color blue
    title : (1, 2)
    ring 1 color blue
  step
    style 1 -- 2 bold color blue/40
    style 2 -- 4 bold color blue
    style 4 color blue
    title : (1, 2, 4)
    ring 1 color blue
  step
    style 1 -- 2, 2 -- 4 bold color blue/40
    style 4 -- 6 bold color blue
    style 6 color blue
    title : (1, 2, 4, 6)
    ring 1 color blue
  step
    style 1 -- 2, 2 -- 4, 4 -- 6 bold color blue/40
    style 6 -- 5 bold color blue
    style 5 color blue
    title : (1, 2, 4, 6, 5)
    ring 1 color blue
  step
    style 1 -- 2, 2 -- 4, 4 -- 6, 6 -- 5 bold color blue/40
    style 5 -- 4 bold color blue
    style 4 color blue
    title : (1, 2, 4, 6, 5, 4)
    ring 1 color blue
  step
    style 1 -- 2, 2 -- 4, 4 -- 6, 6 -- 5, 5 -- 4 bold color blue/40
    style 4 -- 3 bold color blue
    style 3 color blue
    title : (1, 2, 4, 6, 5, 4, 3)
    ring 1 color blue
  step
    style 1 -- 2, 2 -- 4, 4 -- 6, 6 -- 5, 5 -- 4, 4 -- 3 bold color blue/40
    style 3 -- 5 bold color blue
    style 5 color blue
    title : (1, 2, 4, 6, 5, 4, 3, 5)
    ring 1 color blue
  step
    style 1 -- 2, 2 -- 4, 4 -- 6, 6 -- 5, 5 -- 4, 4 -- 3, 3 -- 5 bold color blue/40
    style 5 -- 2 bold color blue
    style 2 color blue
    title : (1, 2, 4, 6, 5, 4, 3, 5, 2)
    ring 1 color blue
  step
    style 1 -- 2, 2 -- 4, 4 -- 6, 6 -- 5, 5 -- 4, 4 -- 3, 3 -- 5, 5 -- 2 bold color blue/40
    style 2 -- 3 bold color blue
    style 3 color blue
    title : (1, 2, 4, 6, 5, 4, 3, 5, 2, 3)
    ring 1 color blue
  step : הרשימה שמקבלים:\n$(1, 2, 4, 6, 5, 4, 3, 5, 2, 3, 1)$\nזו רשימה שעוברת על כל 10 הצלעות, כל אחת בדיוק פעם אחת, כלומר מעגל אוילר שיצא בקריאה אחת ל־Find-Circuit. ב־1 אני נתקעת (שתי הצלעות שלו מסומנות), ובאף קודקוד ברשימה לא נשארה צלע לא מסומנת. אז אין שום אוזן להדביק, ו־EULER מחזיר את הרשימה כמו שהיא. (זה אותו מעגל בדיוק שיצא לנו בהרצה הקודמת, רק שהפעם הוא הגיע בבת אחת ולא בשלושה חלקים. וכמובן שיכול להיות גם סדר שונה לחלוטין, שגם הוא יצא בהרצה אחת.)
    style 1 -- 2, 2 -- 4, 4 -- 6, 6 -- 5, 5 -- 4, 4 -- 3, 3 -- 5, 5 -- 2, 2 -- 3 bold color blue/40
    style 3 -- 1 bold color blue
    style 1 color blue
    title : (1, 2, 4, 6, 5, 4, 3, 5, 2, 3, 1)
    ring 1 color blue
```
