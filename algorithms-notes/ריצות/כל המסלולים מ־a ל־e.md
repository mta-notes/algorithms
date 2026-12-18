```sketcode
graph
  a -> b : 5
  b -> c : 2
  b -> d : 2.5
  b -> e : 3
  d -> e : 0
  e -> c : 1
  c -> f : 3
  f -> c : 1
  layout grid
    a  b  c
    d  e  f
  step : מ־$a$ ל־$e$ יש שני מסלולים. הראשון: $a, b, e$, ומשקלו:\n ${\color{#fc7100}5}+{\color{#fc7100}3}={\color{#fc7100}8}$
    style a -> b, b -> e bold color orange
  step : השני: $a, b, d, e$, ומשקלו:\n ${\color{#fc7100}5}+{\color{#fc7100}2.5}+{\color{#fc7100}0}={\color{#fc7100}7.5}$\nיש בו יותר קשתות, אבל משקלו קטן יותר.
    style a -> b, b -> d, d -> e bold color orange
  step : הקל ביותר הוא $a, b, d, e$, ולכן:\n $\delta(a,e)={\color{#00c65a}7.5}$
    style a -> b, b -> d, d -> e bold color green
```
