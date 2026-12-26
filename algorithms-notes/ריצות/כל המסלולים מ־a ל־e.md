```sketchbit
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
  step : מ־$a$ ל־$e$ יש שני מסלולים. הראשון: $a, b, e$, ומשקלו:\n $5+3=8$
    style a -> b, b -> e bold color orange text-color orange once
  step : השני: $a, b, d, e$, ומשקלו:\n $5+2.5+0=7.5$\nיש בו יותר קשתות, אבל משקלו קטן יותר.
    style a -> b, b -> d, d -> e bold color orange text-color orange
  step : הקל ביותר הוא $a, b, d, e$, ולכן:\n $\delta(a,e)=7.5$
    style a -> b, b -> d, d -> e bold color green text-color green
```
