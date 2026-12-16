```sketcode
column
  gap 34
  step : מתחילים מ־$u=v=8$, והרשימה $L$ ריקה.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 4
      1 -> 5
      2 -> 6
      4 -> 7
      5 -> 8
      ptr u -> 8 right
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    matrix
      null s s s 1 1 2 4 5
      cols [s, 1, 2, 3, 4, 5, 6, 7, 8]
      rows [p]
      headers plain
      highlight (0,8) color orange
    array
      | _ | : L
  step : מוסיפים את 8 לראש הרשימה, ועולים להורה: $u=p[8]=5$.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 4
      1 -> 5
      2 -> 6
      4 -> 7
      5 -> 8
      style 5 -> 8 bold color orange
      style 8 color orange
      ptr u -> 5 at 36, -38
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    matrix
      null s s s 1 1 2 4 5
      cols [s, 1, 2, 3, 4, 5, 6, 7, 8]
      rows [p]
      headers plain
      highlight (0,5) color orange
    array
      | 8 | : L
  step : מוסיפים את 5 לראש הרשימה, ועולים להורה: $u=p[5]=1$.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 4
      1 -> 5
      2 -> 6
      4 -> 7
      5 -> 8
      style 1 -> 5, 5 -> 8 bold color orange
      style 5, 8 color orange
      ptr u -> 1 above
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    matrix
      null s s s 1 1 2 4 5
      cols [s, 1, 2, 3, 4, 5, 6, 7, 8]
      rows [p]
      headers plain
      highlight (0,1) color orange
    array
      | 5 | 8 | : L
  step : מוסיפים את 1, ו־$u=p[1]=s$.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 4
      1 -> 5
      2 -> 6
      4 -> 7
      5 -> 8
      style s -> 1, 1 -> 5, 5 -> 8 bold color orange
      style 1, 5, 8 color orange
      ptr u -> s left
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    matrix
      null s s s 1 1 2 4 5
      cols [s, 1, 2, 3, 4, 5, 6, 7, 8]
      rows [p]
      headers plain
      highlight (0,0) color orange
    array
      | 1 | 5 | 8 | : L
  step : מוסיפים את $s$. ההורה שלו הוא null, ושם עוצרים. הרשימה היא $s,1,5,8$: מסלול באורך 3.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 4
      1 -> 5
      2 -> 6
      4 -> 7
      5 -> 8
      style s -> 1, 1 -> 5, 5 -> 8 bold color orange
      style s, 1, 5, 8 color orange
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    matrix
      null s s s 1 1 2 4 5
      cols [s, 1, 2, 3, 4, 5, 6, 7, 8]
      rows [p]
      headers plain
    array
      | s | 1 | 5 | 8 | : L
```
