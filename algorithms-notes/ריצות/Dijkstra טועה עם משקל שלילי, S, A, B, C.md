```sketcode
column
  gap 30
  step : האתחול: $d[S]=0$, כל השאר אינסוף, וכולם בתור.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [S, A, B, C]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
    queue
      [S:0, A:∞, B:∞, C:∞]
      title : תור הקדימויות Q
  step : $S$ יוצא מהתור, עם $d[S]=0$.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      ring S color orange
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [S, A, B, C]
      rows [d, p]
      headers plain
    queue
      [A:∞, B:∞, C:∞]
      title : תור הקדימויות Q
  step : Relax על $(S,A)$: $0+2=2<\infty$. משפר: $d[A]=2$, $p[A]=S$.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      style S -> A bold color green
      ring S color orange
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $2$ $\infty$ $\infty$
      - S - -
      cols [S, A, B, C]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
    queue
      [A:2, B:∞, C:∞]
      title : תור הקדימויות Q
  step : Relax על $(S,B)$: $0+1=1<\infty$. משפר: $d[B]=1$, $p[B]=S$.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      style S -> A, S -> B bold color green
      ring S color orange
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $2$ $1$ $\infty$
      - S S -
      cols [S, A, B, C]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [B:1, A:2, C:∞]
      title : תור הקדימויות Q
  step : $B$ יוצא מהתור, עם $d[B]=1$. אבל הוא לא מסודר: $\delta(S,B)=2-3=-1$.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      style S -> A, S -> B bold color green
      style S color neutral-500
      ring B color orange
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $2$ $1$ $\infty$
      - S S -
      cols [S, A, B, C]
      rows [d, p]
      headers plain
    queue
      [A:2, C:∞]
      title : תור הקדימויות Q
  step : Relax על $(B,C)$: $1+1=2<\infty$. משפר: $d[C]=2$, $p[C]=B$. ה־Relax הזה הקדים את זמנו.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      style S -> A, S -> B, B -> C bold color green
      style S color neutral-500
      ring B color orange
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $2$ $1$ $2$
      - S S B
      cols [S, A, B, C]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
    queue
      [A:2, C:2]
      title : תור הקדימויות Q
  step : $C$ יוצא מהתור, עם $d[C]=2$.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      style S -> A, S -> B, B -> C bold color green
      style S, B color neutral-500
      ring C color orange
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $2$ $1$ $2$
      - S S B
      cols [S, A, B, C]
      rows [d, p]
      headers plain
    queue
      [A:2]
      title : תור הקדימויות Q
  step : $A$ יוצא מהתור, עם $d[A]=2$.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      style S -> A, S -> B, B -> C bold color green
      style S, B, C color neutral-500
      ring A color orange
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $2$ $1$ $2$
      - S S B
      cols [S, A, B, C]
      rows [d, p]
      headers plain
    queue
      []
      title : תור הקדימויות Q
  step : Relax על $(A,B)$: $2-3=-1<1$. משפר: $d[B]=-1$, $p[B]=A$. $B$ כבר יצא, ול־$C$ זה לא יגיע.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      style S -> A, A -> B, B -> C bold color green
      style S, B, C color neutral-500
      ring A color orange
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $2$ $-1$ $2$
      - S A B
      cols [S, A, B, C]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      []
      title : תור הקדימויות Q
  step : $d[C]=2$, אבל המסלול $S, A, B, C$ שוקל $2-3+1=0$.
    graph
      S -> A : 2
      S -> B : 1
      A -> B : -3
      B -> C : 1
      style S -> A, A -> B, B -> C bold color green
      style C color red
      layout grid
        .  A  .
        S  .  C
        .  B  .
    matrix
      $0$ $2$ $-1$ $2$
      - S A B
      cols [S, A, B, C]
      rows [d, p]
      headers plain
    queue
      []
      title : תור הקדימויות Q
```
