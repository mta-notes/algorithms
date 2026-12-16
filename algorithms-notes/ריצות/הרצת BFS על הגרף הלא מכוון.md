```sketcode
row
  gap 60
  step : $S$ מקבל, מן הסתם, 0. בינתיים כל השאר אינסוף.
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
    array
      | S | : $L[0]$
      | _ | : $L[1]$
      | _ | : $L[2]$
      | _ | : $L[3]$
      | _ | : $L[4]$
  step : $S$ מסתכל על השכן שלו, $B$, ונותן לו את הערך 1.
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
    array
      | S | : $L[0]$
      | B | : $L[1]$
      | _ | : $L[2]$
      | _ | : $L[3]$
      | _ | : $L[4]$
  step : $B$ מסתכל גם על $S$ (זה גרף לא מכוון), אבל $S$ כבר 0, ולכן $B$ לא נוגע בו. את $A$, $C$ ו־$D$, שהם אינסוף, הוא כן לוקח, ונותן להם את הערך 2.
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
    array
      | S | : $L[0]$
      | B | : $L[1]$
      | A | C | D | : $L[2]$
      | _ | : $L[3]$
      | _ | : $L[4]$
  step : $A$ רואה את $B$, שהוא לא אינסוף, ולא נוגע בו. ואז הוא רואה את $E$, ומעניק לו את הערך 3.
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
    array
      | S | : $L[0]$
      | B | : $L[1]$
      | A | C | D | : $L[2]$
      | E | : $L[3]$
      | _ | : $L[4]$
  step : גם $C$ ו־$D$ רואים את $E$, אבל כבר הוענק לו הערך 3, והם לא ייגעו בו.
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
      style D -- E dashed color red
      ring C, D color orange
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
    array
      | S | : $L[0]$
      | B | : $L[1]$
      | A | C | D | : $L[2]$
      | E | : $L[3]$
      | _ | : $L[4]$
  step : ברמה 3 יש רק את $E$, ואין לו שכנים שהם אינסוף. $L[4]$ נשארת ריקה, והאלגוריתם מסתיים.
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
    array
      | S | : $L[0]$
      | B | : $L[1]$
      | A | C | D | : $L[2]$
      | E | : $L[3]$
      | _ | : $L[4]$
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
    array
      | S | : $L[0]$
      | B | : $L[1]$
      | A | C | D | : $L[2]$
      | E | : $L[3]$
      | _ | : $L[4]$
```
