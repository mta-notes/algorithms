```sketcode
column
  gap 30
  step : $S$ מקבל 0, ונכנס לתור. בינתיים כל השאר אינסוף.
    graph
      B -- S
      A -- B
      C -- B
      D -- B
      D -- E
      C -- E
      E -- A
      F
      route E -- A bend 45
      style S color orange
      ring S color orange
      layout grid
        S  B  D  F
        A  C  E  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [S, A, B, C, D, E, F]
      rows [$d$]
      headers plain
      highlight (0,0) color orange
    queue
      [S]
      title : התור Q
      highlight 0 color orange
  step : $S$ יוצא מהתור, מסתכל על השכן שלו, $B$, והמספר עולה מ־0 ל־1: $d[B]=d[S]+1=1$. $B$ נכנס לתור.
    graph
      S -> B
      A -- B
      C -- B
      D -- B
      D -- E
      C -- E
      E -- A
      F
      route E -- A bend 45
      style S, B color orange
      style S -> B bold color green
      ring S color orange
      layout grid
        S  B  D  F
        A  C  E  .
    matrix
      $0$ $\infty$ $1$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [S, A, B, C, D, E, F]
      rows [$d$]
      headers plain
      highlight (0,2) color orange
    queue
      [B]
      title : התור Q
      highlight 0 color orange
  step : $B$ יוצא. הוא מסתכל גם על $S$ (זה גרף לא מכוון), אבל $S$ כבר 0, ולכן $B$ לא נוגע בו. את $A$, $C$ ו־$D$, שהם אינסוף, הוא כן לוקח, והמספר עולה מ־1 ל־2: $d[A]=d[C]=d[D]=d[B]+1=2$. שלושתם נכנסים לתור.
    graph
      S -> B
      B -> A
      B -> C
      B -> D
      D -- E
      C -- E
      E -- A
      F
      route E -- A bend 45
      style S, B, D, A, C color orange
      style S -> B, B -> A, B -> C, B -> D bold color green
      ring B color orange
      layout grid
        S  B  D  F
        A  C  E  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $\infty$ $\infty$
      cols [S, A, B, C, D, E, F]
      rows [$d$]
      headers plain
      highlight (0,0) color red
      highlight (0,1) color orange
      highlight (0,3) color orange
      highlight (0,4) color orange
    queue
      [A, C, D]
      title : התור Q
      highlight 0 color orange
      highlight 1 color orange
      highlight 2 color orange
  step : $A$ יוצא. הוא רואה את $B$, שהוא לא אינסוף, ולא נוגע בו. ואז הוא רואה את $E$, והמספר עולה מ־2 ל־3: $d[E]=d[A]+1=3$. $E$ נכנס לתור.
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
      layout grid
        S  B  D  F
        A  C  E  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [S, A, B, C, D, E, F]
      rows [$d$]
      headers plain
      highlight (0,2) color red
      highlight (0,5) color orange
    queue
      [C, D, E]
      title : התור Q
      highlight 2 color orange
  step : $C$ יוצא. הוא מסתכל גם על $B$ וגם על $E$, אבל שניהם לא אינסוף כי כבר ביקרו בהם, ולכן $C$ לא יעשה להם כלום.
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
      layout grid
        S  B  D  F
        A  C  E  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [S, A, B, C, D, E, F]
      rows [$d$]
      headers plain
      highlight (0,2) color red
      highlight (0,5) color red
    queue
      [D, E]
      title : התור Q
  step : $D$ יוצא, ואותו דבר קורה גם לו: הוא מסתכל גם על $B$ וגם על $E$, אבל שניהם כבר לא אינסוף.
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
      layout grid
        S  B  D  F
        A  C  E  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [S, A, B, C, D, E, F]
      rows [$d$]
      headers plain
      highlight (0,2) color red
      highlight (0,5) color red
    queue
      [E]
      title : התור Q
  step : $E$ יוצא. הוא מסתכל על $C$ , על $D$ ועל $A$, אבל אין לו שכנים שהם אינסוף. התור ריק, והאלגוריתם מסתיים.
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
      layout grid
        S  B  D  F
        A  C  E  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [S, A, B, C, D, E, F]
      rows [$d$]
      headers plain
      highlight (0,1) color red
      highlight (0,3) color red
      highlight (0,4) color red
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
      layout grid
        S  B  D  F
        A  C  E  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [S, A, B, C, D, E, F]
      rows [$d$]
      headers plain
      highlight (0,6) color red
    queue
      []
      title : התור Q
```
