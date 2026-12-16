```sketcode
graph
  s -> a : 1
  a -> b : 2
  b -> s : -10
  layout grid
    .  a  .
    s  .  b
  step : הולכים ישר מ־$s$ ל־$a$: $1$.
    style s -> a bold color green
  step : ממשיכים מסביב וחוזרים ל־$s$: $1+2-10=-7$.
    style s -> a -> b -> s bold color green
  step : ושוב ל־$a$: $-7+1=-6$. סיבוב אחד, וירדנו מ־$1$ ל־$-6$.
    style a -> b -> s bold color green/40
    style s -> a bold color orange
    style a color orange
  step : עוד סיבוב: $-13$. ועוד סיבוב: $-20$. כל סיבוב מוריד $7$, ואף מסלול הוא לא הכי קל.
    style s -> a, a -> b, b -> s bold color red
    style s, a, b color red
```
