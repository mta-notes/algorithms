```sketcode
graph
  v -- a, b, c, e
  a -- b
  c -- d
  d -- e
  layout grid
    a  .  c  .
    .  v  .  d
    b  .  e  .
  step : נריץ את Find-Circuit מ־v. היא יוצאת קודם למשולש: $v \to a \to b \to v$. היא שוב ב־$v$, אבל ל־$v$ עוד נשארו שתי קשתות לא מסומנות, ולכן היא לא נעצרת.
    style v color orange
    style v -- a, a -- b, b -- v bold color green
    title : $L = (v, a, b, v)$
  step : היא ממשיכה לריבוע: $v \to c \to d \to e \to v$. עכשיו כל הקשתות של $v$ מסומנות, ורק עכשיו היא נעצרת.
    style v color orange
    style v -- a, a -- b, b -- v, v -- c, c -- d, d -- e, e -- v bold color green
    title : $L = (v, a, b, v, c, d, e, v)$
```
