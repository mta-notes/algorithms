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
  step : עכשיו $w(b,e)=-1$, ולכן המסלול $a, b, e$ שוקל:\n $5-1=4$\nפחות מ־$7.5$, ולכן:\n $\delta(a,e)=4$
    style a -> b, b -> e bold color green text-color green
  step : מ־$a$ ל־$c$: המסלול $a, b, e, c$ שוקל:\n $5-1+1=5$\nאבל לא חייבים לעצור.
    style a -> b, b -> e, e -> c bold color orange text-color orange
  step : מ־$c$ יוצא מעגל, $c, f, c$, ששוקל:\n $3-4=-1$\nסיבוב אחד, והמסלול ל־$c$ שוקל $4$.
    style a -> b, b -> e, e -> c bold color orange text-color orange
    style c -> f, f -> c bold color red text-color red
  step : עוד סיבוב: $3$. עוד סיבוב: $2$. כל סיבוב מוריד עוד $1$, בלי סוף, ולכן אין מסלול קל ביותר מ־$a$ ל־$c$.
    style a -> b, b -> e, e -> c bold color orange text-color orange
    style c -> f, f -> c bold color red text-color red
    style c, f color red
  step : גם מ־$c$ לעצמו כדאי להסתובב עוד ועוד, אז גם $\delta(c,c)$ לא מוגדר. לעומת זאת:\n $\delta(a,a)=0$\nאין מעגל שעובר ב־$a$.
    style c -> f, f -> c bold color red text-color red
    style c, f color red
    style a color green
```
