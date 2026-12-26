```sketchbit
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
  step : מ־$a$ ל־$a$ יש מסלול אחד שלא זז בכלל. אין בו קשתות, ולכן משקלו $0$.
    style a color orange
  step : ואין מסלול אחר: אף קשת לא נכנסת ל־$a$, אז אי אפשר לצאת ממנו ולחזור אליו, ובוודאי שאי אפשר להסתובב במעגל שלילי. לכן:\n $\delta(a,a)=0$
    style a color green
```
