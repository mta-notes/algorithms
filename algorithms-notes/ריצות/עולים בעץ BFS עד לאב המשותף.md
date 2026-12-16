```sketcode
graph
  1 -> 2
  2 -> 3, 4
  3 -> 5, 6
  4 -> 7
  6 -- 7
  style 1 -> 2, 2 -> 3, 2 -> 4, 3 -> 5, 3 -> 6, 4 -> 7 bold color green
  note 1 above : $0$
  note 2 above : $1$
  note 3 above : $2$
  note 4 below : $2$
  note 5 above : $3$
  note 6 above : $3$
  note 7 below : $3$
  layout grid
    1  .  .  5  .
    .  .  3  .  .
    .  2  .  6  .
    .  .  4  .  7
  step : יש צלע $\lbrace 6,7\rbrace$ בין שני קודקודים ברמה 3. נסמן $x=6$, $y=7$, ונעלה מהם בעץ ה־BFS.
    style 6 -- 7 bold color red
    ptr x -> 6 right
    ptr y -> 7 right
  step : צעד אחד בכל פעם, כל אחד אל ההורה שלו: מגיעים ל־3 ול־4, שניהם ברמה 2.
    style 6 -- 7 bold color red
    style 3 -> 6, 4 -> 7 bold color orange
    ptr x -> 3 left
    ptr y -> 4 left
  step : עוד צעד, ושניהם מגיעים ל־2: כאן הם נפגשים לראשונה. זה $w$, ברמה $j=1$.
    style 6 -- 7 bold color red
    style 3 -> 6, 4 -> 7, 2 -> 3, 2 -> 4 bold color orange
    ptr x, y -> 2 left
  step : שני המסלולים בעץ, מ־$w$ ל־$x$ ומ־$w$ ל־$y$, באורך $k-j=2$ כל אחד. ביחד עם הצלע $\lbrace x,y\rbrace$ הם מעגל באורך $2(k-j)+1=5$, אי־זוגי.
    style 6 -- 7 bold color orange
    style 3 -> 6, 4 -> 7, 2 -> 3, 2 -> 4 bold color orange
    style 2, 3, 4, 6, 7 opaque color orange
    note 2 left : $w$
```
