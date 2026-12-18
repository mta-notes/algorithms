```sketcode
graph
  a -> b : 5
  b -> c : 2
  b -> d : 2.5
  b -> e : -1
  d -> e : 0
  e -> c : 1
  c -> f : 3
  f -> c : -4
  layout grid
    a  b  c
    d  e  f
  step : מ־$c$ ל־$c$ יש מסלול שלא זז בכלל, ומשקלו $0$.
    style c color orange
  step : אבל אפשר גם לצאת מ־$c$ ולחזור אליו דרך המעגל $c, f, c$, ומשקלו:\n $3-4=-1$\nכלומר פחות מ־$0$.
    style c -> f, f -> c bold color red text-color red
    style c, f color red
  step : עוד סיבוב: $-2$. עוד סיבוב: $-3$. כל סיבוב מוריד עוד $1$, בלי סוף, ולכן גם $\delta(c,c)$ לא מוגדר, ובניגוד ל־$\delta(a,a)$ הוא לא $0$.
    style c -> f, f -> c bold color red text-color red
    style c, f color red
```
