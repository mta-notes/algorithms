```sketcode
column
  gap 34
  step : קשת שנכנסת גם לעץ וגם לגרף תיצבע בירוק, וקשת שנכנסת רק לגרף תיצבע בסגול. בהתחלה רק $s$ בתור.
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
  step : $s$ רואה את 1, 2 ו־3, שהם אינסוף. כולם הבנים שלו, והקשתות נכנסות גם לעץ וגם לגרף.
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
  step : 1 מגלה את 4 ו־5. את 2 הוא לא מוסיף: $d[2]=1$, ולא $d[1]+1=2$.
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
      style s, 1, 2, 3, 4, 5 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5 bold color green
      style 1 -> 2 dashed color red
      ring 1 color orange
      note s at -36, 0 : $0$
      note 1 at 0, -35 : $1$
      note 2 at -27, -25 : $1$
      note 3 at 0, 36 : $1$
      note 4 at 0, -35 : $2$
      note 5 at 30, 26 : $2$
      note 6 at 0, 36 : $\infty$
      note 7 at 0, -35 : $\infty$
      note 8 at 36, 0 : $\infty$
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    queue
      [2, 3, 4, 5]
      title : התור Q
  step : 2 רואה ש־5 לא אינסוף, אבל $d[5]=d[2]+1$, ולכן הקשת נכנסת לגרף בלבד: ל־5 כבר יש הורה. את 6 הוא מגלה.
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
      style s, 1, 2, 3, 4, 5, 6 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6 bold color green
      style 2 -> 5 bold color purple
      ring 2 color orange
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
      [3, 4, 5, 6]
      title : התור Q
  step : 3 רואה את 6 ברמה העוקבת שלו, אבל 2 הקדים אותו. הקשת נכנסת לגרף בלבד.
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
      style s, 1, 2, 3, 4, 5, 6 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6 bold color green
      style 2 -> 5, 3 -> 6 bold color purple
      ring 3 color orange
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
  step : 4 מגלה את 7. את 5 הוא לא מוסיף: 4 ו־5 באותה רמה.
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
      style s, 1, 2, 3, 4, 5, 6, 7 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6, 4 -> 7 bold color green
      style 2 -> 5, 3 -> 6 bold color purple
      style 4 -> 5 dashed color red
      ring 4 color orange
      note s at -36, 0 : $0$
      note 1 at 0, -35 : $1$
      note 2 at -27, -25 : $1$
      note 3 at 0, 36 : $1$
      note 4 at 0, -35 : $2$
      note 5 at 30, 26 : $2$
      note 6 at 0, 36 : $2$
      note 7 at 0, -35 : $3$
      note 8 at 36, 0 : $\infty$
      layout grid
        .  1  4  7
        s  2  5  8
        .  3  6  .
    queue
      [5, 6, 7]
      title : התור Q
  step : 5 מגלה את 8. את 6 הוא לא מוסיף: 5 ו־6 באותה רמה.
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
      style s, 1, 2, 3, 4, 5, 6, 7, 8 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6, 4 -> 7, 5 -> 8 bold color green
      style 2 -> 5, 3 -> 6 bold color purple
      style 5 -> 6 dashed color red
      ring 5 color orange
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
  step : 6 רואה את 8, שהוא לא אינסוף, אבל $d[8]=d[6]+1$. הקשת נכנסת לגרף בלבד.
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
      style s, 1, 2, 3, 4, 5, 6, 7, 8 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6, 4 -> 7, 5 -> 8 bold color green
      style 2 -> 5, 3 -> 6, 6 -> 8 bold color purple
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
  step : 7 רואה את 5 ואת 8. אף אחד מהם לא ברמה העוקבת שלו, ולכן שום קשת לא נוספת.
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
      style s, 1, 2, 3, 4, 5, 6, 7, 8 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6, 4 -> 7, 5 -> 8 bold color green
      style 2 -> 5, 3 -> 6, 6 -> 8 bold color purple
      style 7 -> 5, 7 -> 8 dashed color red
      ring 7 color orange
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
      [8]
      title : התור Q
  step : ל־8 אין שכנים, והתור התרוקן. כל הקשתות הצבועות, הירוקות והסגולות, הן גרף המק״בים. הירוקות לבדן הן העץ.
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
      style s, 1, 2, 3, 4, 5, 6, 7, 8 color orange
      style s -> 1, s -> 2, s -> 3, 1 -> 4, 1 -> 5, 2 -> 6, 4 -> 7, 5 -> 8 bold color green
      style 2 -> 5, 3 -> 6, 6 -> 8 bold color purple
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
      []
      title : התור Q
```
