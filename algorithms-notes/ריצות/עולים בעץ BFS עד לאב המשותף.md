```sketcode
graph
  a -> b
  b -> c, e
  c -> f, g
  e -> h
  g -- h
  style a -> b, b -> c, b -> e, c -> f, c -> g, e -> h bold color green
  note a above : $0$
  note b above : $1$
  note c above : $2$
  note e below : $2$
  note f above : $3$
  note g above : $3$
  note h below : $3$
  layout grid
    a  .  .  f  .
    .  .  c  .  .
    .  b  .  g  .
    .  .  e  .  h
  step : יש צלע $\lbrace g,h\rbrace$ בין שני קודקודים ברמה 3. נסמן $x=g$, $y=h$, ונעלה מהם בעץ ה־BFS.
    style g -- h bold color red
    ptr x -> g right
    ptr y -> h right
  step : צעד אחד בכל פעם, כל אחד אל ההורה שלו: מגיעים ל־$c$ ול־$e$, שניהם ברמה 2.
    style g -- h bold color red
    style c -> g, e -> h bold color orange
    ptr x -> c left
    ptr y -> e left
  step : עוד צעד, ושניהם מגיעים ל־$b$: כאן הם נפגשים לראשונה. זה $w$, ברמה $j=1$.
    style g -- h bold color red
    style c -> g, e -> h, b -> c, b -> e bold color orange
    ptr x, y -> b left
  step : שני המסלולים בעץ, מ־$w$ ל־$x$ ומ־$w$ ל־$y$, באורך $k-j=2$ כל אחד. ביחד עם הצלע $\lbrace x,y\rbrace$ הם מעגל באורך $2(k-j)+1=5$, אי־זוגי.
    style g -- h bold color orange
    style c -> g, e -> h, b -> c, b -> e bold color orange
    style b, c, e, g, h opaque color orange
    note b left : $w$
```
