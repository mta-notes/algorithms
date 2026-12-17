```sketcode
column
  gap 34
  step : אותו גרף, עם עוד שתי קשתות אל $s$, מ־6 ומ־8. מריצים BFS מ־$s$, ולפני הבדיקה אם השכן אינסוף שואלים: האם השכן הוא $s$ עצמו?
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 2
      1 -> 4
      1 -> 5
      2 -> 5
      2 -> 6
      3 -> 6
      4 -> 5
      4 -> 7
      5 -> 6
      5 -> 8
      6 -> 8
      7 -> 5
      7 -> 8
      6 -> s
      8 -> s
      style s color orange
      note s at -36, 0 : $0$
      note 1 at 0, -35 : $\infty$
      note 2 at -27, -25 : $\infty$
      note 3 at 0, 36 : $\infty$
      note 4 at 0, -35 : $\infty$
      note 5 at 30, 26 : $\infty$
      note 6 at 0, 36 : $\infty$
      note 7 at 0, -35 : $\infty$
      note 8 at 36, 0 : $\infty$
      ring s color orange
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    queue
      [s]
      title : התור Q
  step : $s$ מגלה את 1, 2 ו־3.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 2
      1 -> 4
      1 -> 5
      2 -> 5
      2 -> 6
      3 -> 6
      4 -> 5
      4 -> 7
      5 -> 6
      5 -> 8
      6 -> 8
      7 -> 5
      7 -> 8
      6 -> s
      8 -> s
      style s, 1, 2, 3 color orange
      style s -> 1, s -> 2, s -> 3 bold color green
      ring s color orange
      note s at -36, 0 : $0$
      note 1 at 0, -35 : $1$
      note 2 at -27, -25 : $1$
      note 3 at 0, 36 : $1$
      note 4 at 0, -35 : $\infty$
      note 5 at 30, 26 : $\infty$
      note 6 at 0, 36 : $\infty$
      note 7 at 0, -35 : $\infty$
      note 8 at 36, 0 : $\infty$
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    queue
      [1, 2, 3]
      title : התור Q
  step : 1, 2 ו־3 יוצאים מהתור ומגלים את 4, 5 ו־6. אף אחד מהם לא רואה את $s$ כשכן.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 2
      1 -> 4
      1 -> 5
      2 -> 5
      2 -> 6
      3 -> 6
      4 -> 5
      4 -> 7
      5 -> 6
      5 -> 8
      6 -> 8
      7 -> 5
      7 -> 8
      6 -> s
      8 -> s
      style s, 1, 2, 3, 4, 5, 6 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6 bold color green
      ring 1, 2, 3 color orange
      note s at -36, 0 : $0$
      note 1 at 0, -35 : $1$
      note 2 at -27, -25 : $1$
      note 3 at 0, 36 : $1$
      note 4 at 0, -35 : $2$
      note 5 at 30, 26 : $2$
      note 6 at 0, 36 : $2$
      note 7 at 0, -35 : $\infty$
      note 8 at 36, 0 : $\infty$
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    queue
      [4, 5, 6]
      title : התור Q
  step : 4 ו־5 יוצאים, ומגלים את 7 ו־8. גם הם לא רואים את $s$.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 2
      1 -> 4
      1 -> 5
      2 -> 5
      2 -> 6
      3 -> 6
      4 -> 5
      4 -> 7
      5 -> 6
      5 -> 8
      6 -> 8
      7 -> 5
      7 -> 8
      6 -> s
      8 -> s
      style s, 1, 2, 3, 4, 5, 6, 7, 8 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6, 4 -> 7, 5 -> 8 bold color green
      ring 4, 5 color orange
      note s at -36, 0 : $0$
      note 1 at 0, -35 : $1$
      note 2 at -27, -25 : $1$
      note 3 at 0, 36 : $1$
      note 4 at 0, -35 : $2$
      note 5 at 30, 26 : $2$
      note 6 at 0, 36 : $2$
      note 7 at 0, -35 : $3$
      note 8 at 36, 0 : $3$
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    queue
      [6, 7, 8]
      title : התור Q
  step : 6 יוצא מהתור, ורואה את $s$ כשכן: נסגר מעגל, ועוצרים. האורך שלו הוא $d[6]+1=3$.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 2
      1 -> 4
      1 -> 5
      2 -> 5
      2 -> 6
      3 -> 6
      4 -> 5
      4 -> 7
      5 -> 6
      5 -> 8
      6 -> 8
      7 -> 5
      7 -> 8
      6 -> s
      8 -> s
      style s, 1, 2, 3, 4, 5, 6, 7, 8 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6, 4 -> 7, 5 -> 8 bold color green
      style s -> 2, 2 -> 6, 6 -> s bold color red
      ring 6 color orange
      note s at -36, 0 : $0$
      note 1 at 0, -35 : $1$
      note 2 at -27, -25 : $1$
      note 3 at 0, 36 : $1$
      note 4 at 0, -35 : $2$
      note 5 at 30, 26 : $2$
      note 6 at 0, 36 : $2$
      note 7 at 0, -35 : $3$
      note 8 at 36, 0 : $3$
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    queue
      [7, 8]
      title : התור Q
  step : גם 8 היה רואה את $s$, אבל ה־$d$ של 6 קטן יותר, ולכן מגיעים ל־6 לפני 8. המעגל דרך 8 באורך 4, והוא לא קצר יותר.
    graph
      s -> 1
      s -> 2
      s -> 3
      1 -> 2
      1 -> 4
      1 -> 5
      2 -> 5
      2 -> 6
      3 -> 6
      4 -> 5
      4 -> 7
      5 -> 6
      5 -> 8
      6 -> 8
      7 -> 5
      7 -> 8
      6 -> s
      8 -> s
      style s, 1, 2, 3, 4, 5, 6, 7, 8 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6, 4 -> 7, 5 -> 8 bold color green
      style s -> 2, 2 -> 6, 6 -> s bold color red
      style 8 -> s dashed color purple
      ring 8 color orange
      note s at -36, 0 : $0$
      note 1 at 0, -35 : $1$
      note 2 at -27, -25 : $1$
      note 3 at 0, 36 : $1$
      note 4 at 0, -35 : $2$
      note 5 at 30, 26 : $2$
      note 6 at 0, 36 : $2$
      note 7 at 0, -35 : $3$
      note 8 at 36, 0 : $3$
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    queue
      [7, 8]
      title : התור Q
```
