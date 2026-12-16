```sketcode
row
  gap 60
  step : $s$ מקבל 0 ונכנס למחסנית.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $\infty$
      note b at 0, 36 : $\infty$
      note c at 0, 36 : $\infty$
      note x at 0, -35 : $\infty$
      layout grid
        .  a  .  x
        s  .  .  .
        .  b  c  .
    stack
      [s]
      title : המחסנית
  step : $s$ יוצא, ומכניס למחסנית את $a$ ואחריו את $b$. שניהם מקבלים 1.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b color orange
      style s -> a, s -> b bold color green
      ring s color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at 0, 36 : $1$
      note c at 0, 36 : $\infty$
      note x at 0, -35 : $\infty$
      layout grid
        .  a  .  x
        s  .  .  .
        .  b  c  .
    stack
      [a, b]
      title : המחסנית
  step : $b$ נמצא בראש המחסנית, ולכן הוא יוצא ראשון, ונותן ל־$c$ את הערך 2.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b, c color orange
      style s -> a, s -> b, b -> c bold color green
      ring b color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at 0, 36 : $1$
      note c at 0, 36 : $2$
      note x at 0, -35 : $\infty$
      layout grid
        .  a  .  x
        s  .  .  .
        .  b  c  .
    stack
      [a, c]
      title : המחסנית
  step : $c$ יוצא, ונותן ל־$x$ את הערך 3.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b, c, x color orange
      style s -> a, s -> b, b -> c, c -> x bold color green
      ring c color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at 0, 36 : $1$
      note c at 0, 36 : $2$
      note x at 0, -35 : $3$
      layout grid
        .  a  .  x
        s  .  .  .
        .  b  c  .
    stack
      [a, x]
      title : המחסנית
  step : $x$ יוצא, ואין לו שכנים.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b, c, x color orange
      style s -> a, s -> b, b -> c, c -> x bold color green
      ring x color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at 0, 36 : $1$
      note c at 0, 36 : $2$
      note x at 0, -35 : $3$
      layout grid
        .  a  .  x
        s  .  .  .
        .  b  c  .
    stack
      [a]
      title : המחסנית
  step : רק עכשיו $a$ יוצא. הוא רואה את $x$, שכבר לא אינסוף, ולא נוגע בו. לכן $d[x]=3$, למרות ש־$\delta(s,x)=2$.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b, c color orange
      style x opaque color red
      style s -> a, s -> b, b -> c, c -> x bold color green
      style a -> x dashed color red
      ring a color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at 0, 36 : $1$
      note c at 0, 36 : $2$
      note x at 0, -35 : $3$
      layout grid
        .  a  .  x
        s  .  .  .
        .  b  c  .
    stack
      []
      title : המחסנית
```
