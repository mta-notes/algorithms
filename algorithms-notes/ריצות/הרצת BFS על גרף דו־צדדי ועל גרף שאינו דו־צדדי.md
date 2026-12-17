```sketcode
row
  gap 50
  separate line
  step : בשתי הריצות מתחילים מקודקוד $a$, שהוא ברמה 0.
    graph
      a -- b
      b -- c
      b -- e
      c -- f
      c -- g
      g -- h
      e -- g
      style a color orange
      note a at 0, -35 : $0$
      note b at 0, -35 : $\infty$
      note c at 0, -35 : $\infty$
      note e at 0, 36 : $\infty$
      note f at 0, -35 : $\infty$
      note g at 0, -35 : $\infty$
      note h at 0, 36 : $\infty$
      title : גרף דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
    graph
      a -- b
      b -- c
      b -- e
      c -- f
      c -- g
      e -- h
      g -- h
      style a color orange
      note a at 0, -35 : $0$
      note b at 0, -35 : $\infty$
      note c at 0, -35 : $\infty$
      note e at 0, 36 : $\infty$
      note f at 0, -35 : $\infty$
      note g at 0, -35 : $\infty$
      note h at 0, 36 : $\infty$
      title : גרף שאינו דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
  step : רמה 1: $a$ מגלה את $b$.
    graph
      a -> b
      b -- c
      b -- e
      c -- f
      c -- g
      g -- h
      e -- g
      style a, b color orange
      style a -> b bold color green
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $\infty$
      note e at 0, 36 : $\infty$
      note f at 0, -35 : $\infty$
      note g at 0, -35 : $\infty$
      note h at 0, 36 : $\infty$
      title : גרף דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
    graph
      a -> b
      b -- c
      b -- e
      c -- f
      c -- g
      e -- h
      g -- h
      style a, b color orange
      style a -> b bold color green
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $\infty$
      note e at 0, 36 : $\infty$
      note f at 0, -35 : $\infty$
      note g at 0, -35 : $\infty$
      note h at 0, 36 : $\infty$
      title : גרף שאינו דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
  step : רמה 2: $b$ מגלה את $c$ ואת $e$.
    graph
      a -> b
      b -> c
      b -> e
      c -- f
      c -- g
      g -- h
      e -- g
      style a, b, c, e color orange
      style a -> b, b -> c, b -> e bold color green
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $\infty$
      note g at 0, -35 : $\infty$
      note h at 0, 36 : $\infty$
      title : גרף דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
    graph
      a -> b
      b -> c
      b -> e
      c -- f
      c -- g
      e -- h
      g -- h
      style a, b, c, e color orange
      style a -> b, b -> c, b -> e bold color green
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $\infty$
      note g at 0, -35 : $\infty$
      note h at 0, 36 : $\infty$
      title : גרף שאינו דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
  step : רמה 3: $c$ מגלה את $f$ ואת $g$, ובגרף השני $e$ מגלה את $h$.
    graph
      a -> b
      b -> c
      b -> e
      c -> f
      c -> g
      g -- h
      e -- g
      style a, b, c, e, f, g color orange
      style a -> b, b -> c, b -> e, c -> f, c -> g bold color green
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
      note h at 0, 36 : $\infty$
      title : גרף דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
    graph
      a -> b
      b -> c
      b -> e
      c -> f
      c -> g
      e -> h
      g -- h
      style a, b, c, e, f, g, h color orange
      style a -> b, b -> c, b -> e, c -> f, c -> g, e -> h bold color green
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
      note h at 0, 36 : $3$
      title : גרף שאינו דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
  step : רמה 4: בגרף הדו־צדדי $g$ מגלה את $h$. בגרף השני אין יותר מה לגלות.
    graph
      a -> b
      b -> c
      b -> e
      c -> f
      c -> g
      g -> h
      e -- g
      style a, b, c, e, f, g, h color orange
      style a -> b, b -> c, b -> e, c -> f, c -> g, g -> h bold color green
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
      note h at 0, 36 : $4$
      title : גרף דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
    graph
      a -> b
      b -> c
      b -> e
      c -> f
      c -> g
      e -> h
      g -- h
      style a, b, c, e, f, g, h color orange
      style a -> b, b -> c, b -> e, c -> f, c -> g, e -> h bold color green
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
      note h at 0, 36 : $3$
      title : גרף שאינו דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
  step : עכשיו ההבדל: הצלע $\lbrace e,g\rbrace$ מחברת את רמה 2 לרמה 3, אבל הצלע $\lbrace g,h\rbrace$ בגרף השני מחברת שני קודקודים באותה רמה.
    graph
      a -> b
      b -> c
      b -> e
      c -> f
      c -> g
      g -> h
      e -- g
      style a, b, c, e, f, g, h color orange
      style a -> b, b -> c, b -> e, c -> f, c -> g, g -> h bold color green
      style e -- g bold color blue
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
      note h at 0, 36 : $4$
      title : גרף דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
    graph
      a -> b
      b -> c
      b -> e
      c -> f
      c -> g
      e -> h
      g -- h
      style a, b, c, e, f, g, h color orange
      style a -> b, b -> c, b -> e, c -> f, c -> g, e -> h bold color green
      style g -- h bold color red
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
      note h at 0, 36 : $3$
      title : גרף שאינו דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
  step : לכן בגרף הראשון התשובה ״כן״, והצדדים הם הרמות הזוגיות (הצבועות) והאי־זוגיות. בגרף השני התשובה ״לא״.
    graph
      a -> b
      b -> c
      b -> e
      c -> f
      c -> g
      g -> h
      e -- g
      style a, b, c, e, f, g, h color orange
      style a -> b, b -> c, b -> e, c -> f, c -> g, g -> h bold color green
      style e -- g bold color blue
      style a, c, e, h opaque color amber
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
      note h at 0, 36 : $4$
      title : גרף דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
    graph
      a -> b
      b -> c
      b -> e
      c -> f
      c -> g
      e -> h
      g -- h
      style a, b, c, e, f, g, h color orange
      style a -> b, b -> c, b -> e, c -> f, c -> g, e -> h bold color green
      style g -- h bold color red
      note a at 0, -35 : $0$
      note b at 0, -35 : $1$
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
      note h at 0, 36 : $3$
      title : גרף שאינו דו־צדדי
      layout grid
        a  .  .  f  .
        .  .  c  .  .
        .  b  .  g  .
        .  .  e  .  h
```
