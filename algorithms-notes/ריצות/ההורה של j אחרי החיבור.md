```sketchbit
graph
  i -> 11
  11 -> 8
  8 -> j
  i -> 3
  3 -> 14
  14 -> 5
  5 -> 7
  7 -> j
  layout grid
    .  .  11  .  .  8  .
    i  .  .   .  .  .  j
    .  3  .  14  5  7  .
  step : עד סוף איטרציה 13 המסלול עבר דרך 11 ו־8, ולכן $p[i,j]=8$.
    style i -> 11, 11 -> 8, 8 -> j bold color green once
    style 8 color green once
  step : באיטרציה 14 מותר גם דרך 14. החיבור של $i$ עד 14 ושל 14 עד $j$ טוב יותר.
    ring 14 color orange once
    style i -> 3, 3 -> 14 bold color blue once
    style 14 -> 5, 5 -> 7, 7 -> j bold color orange once
  step : ההורה של $j$ הוא עכשיו ההורה שלו במסלול מ־14: $p[i,j]=p[14,j]=7$.
    style i -> 3, 3 -> 14, 14 -> 5, 5 -> 7, 7 -> j bold color green
    style 7 color green
```
