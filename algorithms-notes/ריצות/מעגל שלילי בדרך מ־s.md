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
  step : ל־$c$ אפשר להגיע ישר מ־$s$: $3$.
    style s -> c bold color green
  step : מ־$c$ יוצא מעגל: $c, a, b, c$. המשקל שלו הוא $2+2-10=-6$, אז הוא מעגל שלילי.
    style s -> c bold color green
    style c -> a -> b -> c bold color red
  step : אחרי סיבוב אחד הגענו ל־$c$ ב־$3-6=-3$. אחרי שניים, ב־$-9$. אחרי שלושה, ב־$-15$.
    style s -> c bold color green
    style c -> a, a -> b, b -> c bold color red
    style c color red
  step : לכן אין מסלול קל ביותר מ־$s$ ל־$a$, ל־$b$ ול־$c$: על הדרך אליהם יש מעגל שלילי.
    style s -> c bold color green
    style c -> a, a -> b, b -> c bold color red
    style a, b, c color red
  step : אבל המעגל לא נמצא על אף מסלול מ־$s$ ל־$d$, ולכן $\delta(s,d)=7$, כרגיל.
    style s -> d bold color green
    style s, d color green
```
