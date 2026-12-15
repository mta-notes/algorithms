```sketcode
graph
  v -- a, b, c, e
  a -- b
  c -- d
  d -- e
  style v color orange
  layout grid
    a  .  c  .
    .  v  .  d
    b  .  e  .
  step : זה הגרף לפני הריצה, ועדיין לא סימנו אף קשת. נריץ את Find-Circuit מ־$v$.
  step : היא יוצאת קודם למשולש: $v \to a \to b \to v$. היא שוב ב־$v$, אבל ל־$v$ עוד נשארו שתי קשתות לא מסומנות, ולכן היא לא נעצרת.
    style v -> a -> b -> v bold color green
  step : היא ממשיכה לריבוע: $v \to c \to d \to e \to v$. עכשיו כל הקשתות של $v$ מסומנות, ורק עכשיו היא נעצרת.
    style v -> a -> b -> v -> c -> d -> e -> v bold color green
```
