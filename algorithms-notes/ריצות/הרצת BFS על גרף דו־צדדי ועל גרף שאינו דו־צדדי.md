```sketchbit
row
  gap 50
  separate line
  step : בשתי הריצות מתחילים מקודקוד $a$, שהוא ברמה 0.
    graph G1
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
    graph G2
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
    G1
      a -> b
      style b color orange
      style a -> b bold color green
      note b at 0, -35 : $1$
    G2
      a -> b
      style b color orange
      style a -> b bold color green
      note b at 0, -35 : $1$
  step : רמה 2: $b$ מגלה את $c$ ואת $e$.
    G1
      b -> c
      b -> e
      style c, e color orange
      style b -> c, b -> e bold color green
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
    G2
      b -> c
      b -> e
      style c, e color orange
      style b -> c, b -> e bold color green
      note c at 0, -35 : $2$
      note e at 0, 36 : $2$
  step : רמה 3: $c$ מגלה את $f$ ואת $g$, ובגרף השני $e$ מגלה את $h$.
    G1
      c -> f
      c -> g
      style f, g color orange
      style c -> f, c -> g bold color green
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
    G2
      c -> f
      c -> g
      e -> h
      style f, g, h color orange
      style c -> f, c -> g, e -> h bold color green
      note f at 0, -35 : $3$
      note g at 0, -35 : $3$
      note h at 0, 36 : $3$
  step : רמה 4: בגרף הדו־צדדי $g$ מגלה את $h$. בגרף השני אין יותר מה לגלות.
    G1
      g -> h
      style h color orange
      style g -> h bold color green
      note h at 0, 36 : $4$
  step : עכשיו ההבדל: הצלע $\lbrace e,g\rbrace$ מחברת את רמה 2 לרמה 3, אבל הצלע $\lbrace g,h\rbrace$ בגרף השני מחברת שני קודקודים באותה רמה.
    G1
      style e -- g bold color blue
    G2
      style g -- h bold color red
  step : לכן בגרף הראשון התשובה ״כן״, והצדדים הם הרמות הזוגיות (הצבועות) והאי־זוגיות. בגרף השני התשובה ״לא״.
    G1
      style a, c, e, h opaque color amber
```
