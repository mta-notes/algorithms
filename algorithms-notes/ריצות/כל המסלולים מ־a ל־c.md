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
  step : נעבור על כל המסלולים מ־$a$ ל־$c$. הראשון: $a, b, c$, ומשקלו:\n ${\color{#fc7100}5}+{\color{#fc7100}2}={\color{#fc7100}7}$
    style a -> b, b -> c bold color orange
  step : השני: $a, b, e, c$, ומשקלו:\n ${\color{#fc7100}5}+{\color{#fc7100}3}+{\color{#fc7100}1}={\color{#fc7100}9}$
    style a -> b, b -> e, e -> c bold color orange
  step : השלישי: $a, b, d, e, c$, ומשקלו:\n ${\color{#fc7100}5}+{\color{#fc7100}2.5}+{\color{#fc7100}0}+{\color{#fc7100}1}={\color{#fc7100}8.5}$
    style a -> b, b -> d, d -> e, e -> c bold color orange
  step : אפשר גם להסתובב במעגל $c, f$, אבל כל סיבוב מוסיף:\n ${\color{#fb2c36}3}+{\color{#fb2c36}1}={\color{#fb2c36}4}$\nלמשל $a, b, c, f, c$ שוקל:\n ${\color{#fc7100}7}+{\color{#fb2c36}4}=11$\nובלי משקלים שליליים סיבוב כזה אף פעם לא יקל.
    style a -> b, b -> c bold color orange
    style c -> f, f -> c bold color red
  step : הקל ביותר הוא $a, b, c$, ולכן:\n $\delta(a,c)={\color{#00c65a}7}$
    style a -> b, b -> c bold color green
```
