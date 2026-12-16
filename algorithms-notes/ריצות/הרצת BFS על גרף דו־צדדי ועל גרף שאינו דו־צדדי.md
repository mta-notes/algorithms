```sketcode
row
  gap 50
  separate line
  step : בשתי הריצות מתחילים מקודקוד 1, שהוא ברמה 0.
    graph
      1 -- 2
      2 -- 3
      2 -- 4
      3 -- 5
      3 -- 6
      6 -- 7
      4 -- 6
      style 1 color orange
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $\infty$
      note 3 at 0, -35 : $\infty$
      note 4 at 0, 36 : $\infty$
      note 5 at 0, -35 : $\infty$
      note 6 at 0, -35 : $\infty$
      note 7 at 0, 36 : $\infty$
      title : גרף דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
    graph
      1 -- 2
      2 -- 3
      2 -- 4
      3 -- 5
      3 -- 6
      4 -- 7
      6 -- 7
      style 1 color orange
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $\infty$
      note 3 at 0, -35 : $\infty$
      note 4 at 0, 36 : $\infty$
      note 5 at 0, -35 : $\infty$
      note 6 at 0, -35 : $\infty$
      note 7 at 0, 36 : $\infty$
      title : גרף שאינו דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
  step : רמה 1: 1 מגלה את 2.
    graph
      1 -> 2
      2 -- 3
      2 -- 4
      3 -- 5
      3 -- 6
      6 -- 7
      4 -- 6
      style 1, 2 color orange
      style 1 -> 2 bold color green
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $\infty$
      note 4 at 0, 36 : $\infty$
      note 5 at 0, -35 : $\infty$
      note 6 at 0, -35 : $\infty$
      note 7 at 0, 36 : $\infty$
      title : גרף דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
    graph
      1 -> 2
      2 -- 3
      2 -- 4
      3 -- 5
      3 -- 6
      4 -- 7
      6 -- 7
      style 1, 2 color orange
      style 1 -> 2 bold color green
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $\infty$
      note 4 at 0, 36 : $\infty$
      note 5 at 0, -35 : $\infty$
      note 6 at 0, -35 : $\infty$
      note 7 at 0, 36 : $\infty$
      title : גרף שאינו דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
  step : רמה 2: 2 מגלה את 3 ואת 4.
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -- 5
      3 -- 6
      6 -- 7
      4 -- 6
      style 1, 2, 3, 4 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4 bold color green
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $\infty$
      note 6 at 0, -35 : $\infty$
      note 7 at 0, 36 : $\infty$
      title : גרף דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -- 5
      3 -- 6
      4 -- 7
      6 -- 7
      style 1, 2, 3, 4 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4 bold color green
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $\infty$
      note 6 at 0, -35 : $\infty$
      note 7 at 0, 36 : $\infty$
      title : גרף שאינו דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
  step : רמה 3: 3 מגלה את 5 ואת 6, ובגרף השני 4 מגלה את 7.
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -> 5
      3 -> 6
      6 -- 7
      4 -- 6
      style 1, 2, 3, 4, 5, 6 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4, 3 -> 5, 3 -> 6 bold color green
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $3$
      note 6 at 0, -35 : $3$
      note 7 at 0, 36 : $\infty$
      title : גרף דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -> 5
      3 -> 6
      4 -> 7
      6 -- 7
      style 1, 2, 3, 4, 5, 6, 7 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4, 3 -> 5, 3 -> 6, 4 -> 7 bold color green
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $3$
      note 6 at 0, -35 : $3$
      note 7 at 0, 36 : $3$
      title : גרף שאינו דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
  step : רמה 4: בגרף הדו־צדדי 6 מגלה את 7. בגרף השני אין יותר מה לגלות.
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -> 5
      3 -> 6
      6 -> 7
      4 -- 6
      style 1, 2, 3, 4, 5, 6, 7 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4, 3 -> 5, 3 -> 6, 6 -> 7 bold color green
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $3$
      note 6 at 0, -35 : $3$
      note 7 at 0, 36 : $4$
      title : גרף דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -> 5
      3 -> 6
      4 -> 7
      6 -- 7
      style 1, 2, 3, 4, 5, 6, 7 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4, 3 -> 5, 3 -> 6, 4 -> 7 bold color green
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $3$
      note 6 at 0, -35 : $3$
      note 7 at 0, 36 : $3$
      title : גרף שאינו דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
  step : עכשיו ההבדל: הצלע $\lbrace 4,6\rbrace$ מחברת את רמה 2 לרמה 3, אבל הצלע $\lbrace 6,7\rbrace$ בגרף השני מחברת שני קודקודים באותה רמה.
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -> 5
      3 -> 6
      6 -> 7
      4 -- 6
      style 1, 2, 3, 4, 5, 6, 7 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4, 3 -> 5, 3 -> 6, 6 -> 7 bold color green
      style 4 -- 6 bold color blue
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $3$
      note 6 at 0, -35 : $3$
      note 7 at 0, 36 : $4$
      title : גרף דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -> 5
      3 -> 6
      4 -> 7
      6 -- 7
      style 1, 2, 3, 4, 5, 6, 7 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4, 3 -> 5, 3 -> 6, 4 -> 7 bold color green
      style 6 -- 7 bold color red
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $3$
      note 6 at 0, -35 : $3$
      note 7 at 0, 36 : $3$
      title : גרף שאינו דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
  step : לכן בגרף הראשון התשובה ״כן״, והצדדים הם הרמות הזוגיות (הצבועות) והאי־זוגיות. בגרף השני התשובה ״לא״.
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -> 5
      3 -> 6
      6 -> 7
      4 -- 6
      style 1, 2, 3, 4, 5, 6, 7 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4, 3 -> 5, 3 -> 6, 6 -> 7 bold color green
      style 4 -- 6 bold color blue
      style 1, 3, 4, 7 opaque color amber
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $3$
      note 6 at 0, -35 : $3$
      note 7 at 0, 36 : $4$
      title : גרף דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
    graph
      1 -> 2
      2 -> 3
      2 -> 4
      3 -> 5
      3 -> 6
      4 -> 7
      6 -- 7
      style 1, 2, 3, 4, 5, 6, 7 color orange
      style 1 -> 2, 2 -> 3, 2 -> 4, 3 -> 5, 3 -> 6, 4 -> 7 bold color green
      style 6 -- 7 bold color red
      note 1 at 0, -35 : $0$
      note 2 at 0, -35 : $1$
      note 3 at 0, -35 : $2$
      note 4 at 0, 36 : $2$
      note 5 at 0, -35 : $3$
      note 6 at 0, -35 : $3$
      note 7 at 0, 36 : $3$
      title : גרף שאינו דו־צדדי
      layout grid
        1  .  .  5  .
        .  .  3  .  .
        .  2  .  6  .
        .  .  4  .  7
```
