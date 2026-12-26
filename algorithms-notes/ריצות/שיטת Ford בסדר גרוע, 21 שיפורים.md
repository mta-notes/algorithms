```sketchbit
column
  gap 30
  step : האתחול: $d[0]=0$, וכל השאר אינסוף.
    graph
      0 -> 1 : 4
      1 -> 2 : 2
      2 -> 3 : 1
      0 -> 4 : 0
      4 -> 1 : 0
      1 -> 5 : 0
      5 -> 2 : 0
      2 -> 6 : 0
      6 -> 3 : 0
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,0) color orange
      highlight touched color orange
  step : Relax על $(0,1)$: $d[1]=4$.
    graph
      style 0 -> 1 bold color green text-color green
    matrix
      (0,1) = $4$
      remove highlight (0,0)
  step : Relax על $(1,2)$: $d[2]=6$.
    graph
      style 1 -> 2 bold color green text-color green
    matrix
      (0,2) = $6$
  step : Relax על $(2,3)$: $d[3]=7$.
    graph
      style 2 -> 3 bold color green text-color green
    matrix
      (0,3) = $7$
  step : Relax על $(2,6)$: $d[6]=6$.
    graph
      style 2 -> 6 bold color green text-color green
    matrix
      (0,6) = $6$
  step : Relax על $(6,3)$: $d[3]$ יורד מ־$7$ ל־$6$.
    graph
      remove style 0 -> 1, 1 -> 2, 2 -> 3, 2 -> 6
      style 0 -> 1, 1 -> 2, 6 -> 3, 2 -> 6 bold color green text-color green
    matrix
      (0,3) = $6$
  step : Relax על $(1,5)$: $d[5]=4$.
    graph
      style 1 -> 5 bold color green text-color green
    matrix
      (0,5) = $4$
  step : Relax על $(5,2)$: $d[2]$ יורד מ־$6$ ל־$4$.
    graph
      remove style 0 -> 1, 1 -> 2, 6 -> 3, 1 -> 5, 2 -> 6
      style 0 -> 1, 5 -> 2, 6 -> 3, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,2) = $4$
  step : Relax על $(2,3)$: $d[3]$ יורד מ־$6$ ל־$5$.
    graph
      remove style 0 -> 1, 5 -> 2, 6 -> 3, 1 -> 5, 2 -> 6
      style 0 -> 1, 5 -> 2, 2 -> 3, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,3) = $5$
  step : Relax על $(2,6)$: $d[6]$ יורד מ־$6$ ל־$4$.
    matrix
      (0,6) = $4$
  step : Relax על $(6,3)$: $d[3]$ יורד מ־$5$ ל־$4$.
    graph
      remove style 0 -> 1, 5 -> 2, 2 -> 3, 1 -> 5, 2 -> 6
      style 0 -> 1, 5 -> 2, 6 -> 3, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,3) = $4$
  step : Relax על $(0,4)$: $d[4]=0$.
    graph
      style 0 -> 4 bold color green text-color green
    matrix
      (0,4) = $0$
  step : Relax על $(4,1)$: $d[1]$ יורד מ־$4$ ל־$0$.
    graph
      remove style 0 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6
      style 4 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,1) = $0$
  step : Relax על $(1,2)$: $d[2]$ יורד מ־$4$ ל־$2$.
    graph
      remove style 4 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6
      style 4 -> 1, 1 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,2) = $2$
  step : Relax על $(2,3)$: $d[3]$ יורד מ־$4$ ל־$3$.
    graph
      remove style 4 -> 1, 1 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6
      style 4 -> 1, 1 -> 2, 2 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,3) = $3$
  step : Relax על $(2,6)$: $d[6]$ יורד מ־$4$ ל־$2$.
    matrix
      (0,6) = $2$
  step : Relax על $(6,3)$: $d[3]$ יורד מ־$3$ ל־$2$.
    graph
      remove style 4 -> 1, 1 -> 2, 2 -> 3, 0 -> 4, 1 -> 5, 2 -> 6
      style 4 -> 1, 1 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,3) = $2$
  step : Relax על $(1,5)$: $d[5]$ יורד מ־$4$ ל־$0$.
    matrix
      (0,5) = $0$
  step : Relax על $(5,2)$: $d[2]$ יורד מ־$2$ ל־$0$.
    graph
      remove style 4 -> 1, 1 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6
      style 4 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,2) = $0$
  step : Relax על $(2,3)$: $d[3]$ יורד מ־$2$ ל־$1$.
    graph
      remove style 4 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6
      style 4 -> 1, 5 -> 2, 2 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,3) = $1$
  step : Relax על $(2,6)$: $d[6]$ יורד מ־$2$ ל־$0$.
    matrix
      (0,6) = $0$
  step : Relax על $(6,3)$: $d[3]$ יורד מ־$1$ ל־$0$.
    graph
      remove style 4 -> 1, 5 -> 2, 2 -> 3, 0 -> 4, 1 -> 5, 2 -> 6
      style 4 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
    matrix
      (0,3) = $0$
```
