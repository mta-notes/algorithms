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
  step : מ־$a$ ל־$e$ אפשר ללכת במסלול $a, b, e$: $5+3=8$.
    style a -> b, b -> e bold color orange
  step : אבל $a, b, d, e$ קל יותר, למרות שיש בו יותר קשתות: $5+2.5+0=7.5$. לכן $\delta(a,e)=7.5$.
    style a -> b, b -> d, d -> e bold color green
  step : מ־$a$ ל־$c$: המסלול $a, b, c$ שוקל $5+2=7$, והמסלול דרך $e$ שוקל $7.5+1=8.5$. לכן $\delta(a,c)=7$.
    style a -> b, b -> c bold color green
  step : מ־$a$ לעצמו לא צריך לעבור באף קשת: $\delta(a,a)=0$.
    style a color green
```
