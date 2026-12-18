```sketcode
graph
  s -> a : 1
  a -> b : 2
  b -> s : -10
  layout grid
    .  a  .
    s  .  b
  step : הולכים ישר מ־$s$ ל־$a$:\n ${\color{#00c65a}1}$
    style s -> a bold color green
  step : ממשיכים מסביב וחוזרים ל־$s$:\n ${\color{#00c65a}1}+{\color{#00c65a}2}-{\color{#00c65a}10}={\color{#00c65a}-7}$
    style s -> a -> b -> s bold color green
  step : ושוב ל־$a$:\n ${\color{#00c65a}-7}+{\color{#fc7100}1}=-6$\nסיבוב אחד, וירדנו מ־$1$ ל־$-6$.
    style a -> b -> s bold color green/40
    style s -> a bold color orange
    style a color orange
  step : עוד סיבוב: ${\color{#fb2c36}-13}$. ועוד סיבוב: ${\color{#fb2c36}-20}$. כל סיבוב מוריד ${\color{#fb2c36}7}$, ואף מסלול הוא לא הכי קל.
    style s -> a, a -> b, b -> s bold color red
    style s, a, b color red
```
