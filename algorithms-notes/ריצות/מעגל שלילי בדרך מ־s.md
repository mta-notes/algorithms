```sketcode
graph
  s -> d : 7
  s -> c : 3
  c -> a : 2
  a -> b : 2
  b -> c : -10
  label b -> c at -11, -11
  layout grid
    .  s  .
    d  .  c
    .  b  a
  step : ל־$c$ אפשר להגיע ישר מ־$s$:\n ${\color{#00c65a}3}$
    style s -> c bold color green
  step : מ־$c$ יוצא מעגל: $c, a, b, c$. המשקל שלו הוא:\n ${\color{#fb2c36}2}+{\color{#fb2c36}2}-{\color{#fb2c36}10}={\color{#fb2c36}-6}$\nאז הוא מעגל שלילי.
    style s -> c bold color green
    style c -> a -> b -> c bold color red
  step : אחרי סיבוב אחד הגענו ל־$c$ במשקל:\n ${\color{#00c65a}3}-{\color{#fb2c36}6}=-3$\nאחרי שניים, ב־$-9$. אחרי שלושה, ב־$-15$.
    style s -> c bold color green
    style c -> a, a -> b, b -> c bold color red
    style c color red
  step : לכן אין מסלול קל ביותר מ־$s$ ל־$a$, ל־$b$ ול־$c$: על הדרך אליהם יש מעגל שלילי.
    style s -> c bold color green
    style c -> a, a -> b, b -> c bold color red
    style a, b, c color red
  step : אבל המעגל לא נמצא על אף מסלול מ־$s$ ל־$d$, ולכן:\n $\delta(s,d)={\color{#00c65a}7}$\nכרגיל.
    style s -> d bold color green
    style s, d color green
```
