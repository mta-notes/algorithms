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
  step : נעבור על כל המסלולים מ־$a$ ל־$c$. הראשון: $a, b, c$, ומשקלו:\n $5+2=7$
    style a -> b, b -> c bold color orange text-color orange once
  step : השני: $a, b, e, c$, ומשקלו:\n $5+3+1=9$
    style a -> b, b -> e, e -> c bold color orange text-color orange once
  step : השלישי: $a, b, d, e, c$, ומשקלו:\n $5+2.5+0+1=8.5$
    style a -> b, b -> d, d -> e, e -> c bold color orange text-color orange once
  step : אפשר גם להסתובב במעגל $c, f$, אבל כל סיבוב מוסיף:\n $3+1=4$\nלמשל $a, b, c, f, c$ שוקל:\n $7+4=11$\nובלי משקלים שליליים סיבוב כזה אף פעם לא יקל.
    style a -> b, b -> c bold color orange text-color orange
    style c -> f, f -> c bold color red text-color red once
  step : הקל ביותר הוא $a, b, c$, ולכן:\n $\delta(a,c)=7$
    style a -> b, b -> c bold color green text-color green
```
