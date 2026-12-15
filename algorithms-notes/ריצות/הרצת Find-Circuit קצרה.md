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
  step : $L = (3)$\nהתחלה ב־3.
  step : $L = (3, 1)$\nצעד 1: מ־3 ל־1.
    style 3 -> 1 bold color green
  step : $L = (3, 1, 2)$\nצעד 2: מ־1 ל־2.
    style 3 -> 1 -> 2 bold color green
  step : $L = (3, 1, 2, 3)$\nצעד 3: חזרה לנקודת ההתחלה, אבל ל־3 עוד יש קשתות לא מסומנות, ולכן הפונקציה לא נעצרת.
    style 3 -> 1 -> 2 -> 3 bold color green
  step : $L = (3, 1, 2, 3, 4)$\nצעד 4: מ־3 ל־4.
    style 3 -> 1 -> 2 -> 3 -> 4 bold color green
  step : $L = (3, 1, 2, 3, 4, 2)$\nצעד 5: מ־4 ל־2.
    style 3 -> 1 -> 2 -> 3 -> 4 -> 2 bold color green
  step : $L = (3, 1, 2, 3, 4, 2, 5)$\nצעד 6: מ־2 ל־5.
    style 3 -> 1 -> 2 -> 3 -> 4 -> 2 -> 5 bold color green
  step : $L = (3, 1, 2, 3, 4, 2, 5, 3)$\nצעד 7: מ־5 ל־3. עכשיו כל הקשתות של 3 מסומנות, ובדיוק בו הפונקציה נתקעת.\nהפונקציה עברה על 7 קשתות, ונשארו שלוש קשתות לא מסומנות: $\lbrace 4,5 \rbrace$, $\lbrace 4,6 \rbrace$ ו־$\lbrace 5,6 \rbrace$. כלומר, זה מעגל, אבל עוד לא מעגל אוילר.
    style 3 -> 1 -> 2 -> 3 -> 4 -> 2 -> 5 -> 3 bold color green
```
