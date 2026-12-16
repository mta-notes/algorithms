```sketcode
column
  gap 30
  step : $S$ מקבל, מן הסתם, 0, ונכנס לתור. בינתיים כל השאר אינסוף.
    graph
      S -- B
      B -- A
      B -- C
      B -- D
      D -- E
      C -- E
      A -- E
      F
      route A -- E bend -45
      style S color orange
      note S at 0, -35 : $0$
      note B at 0, -35 : $\infty$
      note D at 0, -35 : $\infty$
      note F at 0, -35 : $\infty$
      note A at -36, 0 : $\infty$
      note C at 0, 36 : $\infty$
      note E at 36, 0 : $\infty$
      layout grid
        S  B  D  F
        A  C  E  .
    queue
      [S]
      title : התור Q
      highlight 0 color orange
  step : $S$ יוצא מהתור, מסתכל על השכן שלו, $B$, ונותן לו את הערך 1. $B$ נכנס לתור.
    graph
      S -> B
      B -- A
      B -- C
      B -- D
      D -- E
      C -- E
      A -- E
      F
      route A -- E bend -45
      style S, B color orange
      style S -> B bold color green
      ring S color orange
      note S at 0, -35 : $0$
      note B at 0, -35 : $1$
      note D at 0, -35 : $\infty$
      note F at 0, -35 : $\infty$
      note A at -36, 0 : $\infty$
      note C at 0, 36 : $\infty$
      note E at 36, 0 : $\infty$
      layout grid
        S  B  D  F
        A  C  E  .
    queue
      [B]
      title : התור Q
      highlight 0 color orange
  step : $B$ יוצא. הוא מסתכל גם על $S$ (זה גרף לא מכוון), אבל $S$ כבר 0, ולכן $B$ לא נוגע בו. את $A$, $C$ ו־$D$, שהם אינסוף, הוא כן לוקח, נותן להם את הערך 2, ומכניס אותם לתור.
    graph
      S -> B
      B -> A
      B -> C
      B -> D
      D -- E
      C -- E
      A -- E
      F
      route A -- E bend -45
      style S, B, D, A, C color orange
      style S -> B, B -> A, B -> C, B -> D bold color green
      ring B color orange
      note S at 0, -35 : $0$
      note B at 0, -35 : $1$
      note D at 0, -35 : $2$
      note F at 0, -35 : $\infty$
      note A at -36, 0 : $2$
      note C at 0, 36 : $2$
      note E at 36, 0 : $\infty$
      layout grid
        S  B  D  F
        A  C  E  .
    queue
      [A, C, D]
      title : התור Q
      highlight 0 color orange
      highlight 1 color orange
      highlight 2 color orange
  step : $A$ יוצא. הוא רואה את $B$, שהוא לא אינסוף, ולא נוגע בו. ואז הוא רואה את $E$, מעניק לו את הערך 3, ומכניס אותו לתור.
    graph
      S -> B
      B -> A
      B -> C
      B -> D
      D -- E
      C -- E
      A -> E
      F
      route A -> E bend -45
      style S, B, D, A, C, E color orange
      style S -> B, B -> A, B -> C, B -> D, A -> E bold color green
      ring A color orange
      note S at 0, -35 : $0$
      note B at 0, -35 : $1$
      note D at 0, -35 : $2$
      note F at 0, -35 : $\infty$
      note A at -36, 0 : $2$
      note C at 0, 36 : $2$
      note E at 36, 0 : $3$
      layout grid
        S  B  D  F
        A  C  E  .
    queue
      [C, D, E]
      title : התור Q
      highlight 2 color orange
  step : $C$ יוצא. גם הוא רואה את $E$, אבל כבר הוענק לו הערך 3, ו־$C$ לא ייגע בו.
    graph
      S -> B
      B -> A
      B -> C
      B -> D
      D -- E
      C -- E
      A -> E
      F
      route A -> E bend -45
      style S, B, D, A, C, E color orange
      style S -> B, B -> A, B -> C, B -> D, A -> E bold color green
      style C -- E dashed color red
      ring C color orange
      note S at 0, -35 : $0$
      note B at 0, -35 : $1$
      note D at 0, -35 : $2$
      note F at 0, -35 : $\infty$
      note A at -36, 0 : $2$
      note C at 0, 36 : $2$
      note E at 36, 0 : $3$
      layout grid
        S  B  D  F
        A  C  E  .
    queue
      [D, E]
      title : התור Q
  step : $D$ יוצא, ואותו דבר קורה גם לו: $E$ כבר לא אינסוף.
    graph
      S -> B
      B -> A
      B -> C
      B -> D
      D -- E
      C -- E
      A -> E
      F
      route A -> E bend -45
      style S, B, D, A, C, E color orange
      style S -> B, B -> A, B -> C, B -> D, A -> E bold color green
      style D -- E dashed color red
      ring D color orange
      note S at 0, -35 : $0$
      note B at 0, -35 : $1$
      note D at 0, -35 : $2$
      note F at 0, -35 : $\infty$
      note A at -36, 0 : $2$
      note C at 0, 36 : $2$
      note E at 36, 0 : $3$
      layout grid
        S  B  D  F
        A  C  E  .
    queue
      [E]
      title : התור Q
  step : $E$ יוצא, ואין לו שכנים שהם אינסוף. התור ריק, והאלגוריתם מסתיים.
    graph
      S -> B
      B -> A
      B -> C
      B -> D
      D -- E
      C -- E
      A -> E
      F
      route A -> E bend -45
      style S, B, D, A, C, E color orange
      style S -> B, B -> A, B -> C, B -> D, A -> E bold color green
      ring E color orange
      note S at 0, -35 : $0$
      note B at 0, -35 : $1$
      note D at 0, -35 : $2$
      note F at 0, -35 : $\infty$
      note A at -36, 0 : $2$
      note C at 0, 36 : $2$
      note E at 36, 0 : $3$
      layout grid
        S  B  D  F
        A  C  E  .
    queue
      []
      title : התור Q
  step : ומה עם $F$? אין לו אף צלע, אף אחד לא מגיע אליו, ו־$d[F]$ נשאר אינסוף.
    graph
      S -> B
      B -> A
      B -> C
      B -> D
      D -- E
      C -- E
      A -> E
      F
      route A -> E bend -45
      style S, B, D, A, C, E color orange
      style S -> B, B -> A, B -> C, B -> D, A -> E bold color green
      style F opaque color red
      note S at 0, -35 : $0$
      note B at 0, -35 : $1$
      note D at 0, -35 : $2$
      note F at 0, -35 : $\infty$
      note A at -36, 0 : $2$
      note C at 0, 36 : $2$
      note E at 36, 0 : $3$
      layout grid
        S  B  D  F
        A  C  E  .
    queue
      []
      title : התור Q
```
