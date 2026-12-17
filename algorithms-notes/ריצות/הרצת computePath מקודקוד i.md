```sketcode
column
  gap 34
  step : מתחילים מ־$u=v=i$, והרשימה $L$ ריקה.
    graph
      s -> a
      s -> b
      s -> c
      a -> e
      a -> f
      b -> g
      e -> h
      f -> i
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      ptr u -> i right
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    matrix
      - s s s a a b e f
      cols [s, a, b, c, e, f, g, h, i]
      rows [p]
      headers plain
      highlight (0,8) color orange
    array
      | _ | : L
  step : מוסיפים את $i$ לראש הרשימה, ועולים להורה: $u=p[i]=f$.
    graph
      s -> a
      s -> b
      s -> c
      a -> e
      a -> f
      b -> g
      e -> h
      f -> i
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style f -> i bold color orange
      style i color orange
      ptr u -> f at 36, -38
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    matrix
      - s s s a a b e f
      cols [s, a, b, c, e, f, g, h, i]
      rows [p]
      headers plain
      highlight (0,5) color orange
    array
      | i | : L
  step : מוסיפים את $f$ לראש הרשימה, ועולים להורה: $u=p[f]=a$.
    graph
      s -> a
      s -> b
      s -> c
      a -> e
      a -> f
      b -> g
      e -> h
      f -> i
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style a -> f, f -> i bold color orange
      style f, i color orange
      ptr u -> a above
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    matrix
      - s s s a a b e f
      cols [s, a, b, c, e, f, g, h, i]
      rows [p]
      headers plain
      highlight (0,1) color orange
    array
      | f | i | : L
  step : מוסיפים את $a$, ו־$u=p[a]=s$.
    graph
      s -> a
      s -> b
      s -> c
      a -> e
      a -> f
      b -> g
      e -> h
      f -> i
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style s -> a, a -> f, f -> i bold color orange
      style a, f, i color orange
      ptr u -> s left
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    matrix
      - s s s a a b e f
      cols [s, a, b, c, e, f, g, h, i]
      rows [p]
      headers plain
      highlight (0,0) color orange
    array
      | a | f | i | : L
  step : מוסיפים את $s$. אין לו הורה (null), ושם עוצרים. הרשימה היא $s,a,f,i$: מסלול באורך 3.
    graph
      s -> a
      s -> b
      s -> c
      a -> e
      a -> f
      b -> g
      e -> h
      f -> i
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style s -> a, a -> f, f -> i bold color orange
      style s, a, f, i color orange
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    matrix
      - s s s a a b e f
      cols [s, a, b, c, e, f, g, h, i]
      rows [p]
      headers plain
    array
      | s | a | f | i | : L
```
