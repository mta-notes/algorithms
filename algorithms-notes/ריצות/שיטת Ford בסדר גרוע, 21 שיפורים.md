```sketcode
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
  step : Relax על $(0,1)$: $d[1]=4$.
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
      style 0 -> 1 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,1) color orange
  step : Relax על $(1,2)$: $d[2]=6$.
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
      style 0 -> 1, 1 -> 2 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $6$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,2) color orange
  step : Relax על $(2,3)$: $d[3]=7$.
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
      style 0 -> 1, 1 -> 2, 2 -> 3 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $6$ $7$ $\infty$ $\infty$ $\infty$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,3) color orange
  step : Relax על $(2,6)$: $d[6]=6$.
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
      style 0 -> 1, 1 -> 2, 2 -> 3, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $6$ $7$ $\infty$ $\infty$ $6$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,6) color orange
  step : Relax על $(6,3)$: $d[3]$ יורד מ־$7$ ל־$6$.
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
      style 0 -> 1, 1 -> 2, 6 -> 3, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $6$ $6$ $\infty$ $\infty$ $6$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,3) color orange
  step : Relax על $(1,5)$: $d[5]=4$.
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
      style 0 -> 1, 1 -> 2, 6 -> 3, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $6$ $6$ $\infty$ $4$ $6$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,5) color orange
  step : Relax על $(5,2)$: $d[2]$ יורד מ־$6$ ל־$4$.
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
      style 0 -> 1, 5 -> 2, 6 -> 3, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $4$ $6$ $\infty$ $4$ $6$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,2) color orange
  step : Relax על $(2,3)$: $d[3]$ יורד מ־$6$ ל־$5$.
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
      style 0 -> 1, 5 -> 2, 2 -> 3, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $4$ $5$ $\infty$ $4$ $6$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,3) color orange
  step : Relax על $(2,6)$: $d[6]$ יורד מ־$6$ ל־$4$.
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
      style 0 -> 1, 5 -> 2, 2 -> 3, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $4$ $5$ $\infty$ $4$ $4$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,6) color orange
  step : Relax על $(6,3)$: $d[3]$ יורד מ־$5$ ל־$4$.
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
      style 0 -> 1, 5 -> 2, 6 -> 3, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $4$ $4$ $\infty$ $4$ $4$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,3) color orange
  step : Relax על $(0,4)$: $d[4]=0$.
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
      style 0 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $4$ $4$ $4$ $0$ $4$ $4$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,4) color orange
  step : Relax על $(4,1)$: $d[1]$ יורד מ־$4$ ל־$0$.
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
      style 4 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $4$ $4$ $0$ $4$ $4$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,1) color orange
  step : Relax על $(1,2)$: $d[2]$ יורד מ־$4$ ל־$2$.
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
      style 4 -> 1, 1 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $2$ $4$ $0$ $4$ $4$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,2) color orange
  step : Relax על $(2,3)$: $d[3]$ יורד מ־$4$ ל־$3$.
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
      style 4 -> 1, 1 -> 2, 2 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $2$ $3$ $0$ $4$ $4$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,3) color orange
  step : Relax על $(2,6)$: $d[6]$ יורד מ־$4$ ל־$2$.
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
      style 4 -> 1, 1 -> 2, 2 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $2$ $3$ $0$ $4$ $2$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,6) color orange
  step : Relax על $(6,3)$: $d[3]$ יורד מ־$3$ ל־$2$.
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
      style 4 -> 1, 1 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $2$ $2$ $0$ $4$ $2$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,3) color orange
  step : Relax על $(1,5)$: $d[5]$ יורד מ־$4$ ל־$0$.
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
      style 4 -> 1, 1 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $2$ $2$ $0$ $0$ $2$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,5) color orange
  step : Relax על $(5,2)$: $d[2]$ יורד מ־$2$ ל־$0$.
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
      style 4 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $0$ $2$ $0$ $0$ $2$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,2) color orange
  step : Relax על $(2,3)$: $d[3]$ יורד מ־$2$ ל־$1$.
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
      style 4 -> 1, 5 -> 2, 2 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $0$ $1$ $0$ $0$ $2$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,3) color orange
  step : Relax על $(2,6)$: $d[6]$ יורד מ־$2$ ל־$0$.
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
      style 4 -> 1, 5 -> 2, 2 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $0$ $1$ $0$ $0$ $0$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,6) color orange
  step : Relax על $(6,3)$: $d[3]$ יורד מ־$1$ ל־$0$.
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
      style 4 -> 1, 5 -> 2, 6 -> 3, 0 -> 4, 1 -> 5, 2 -> 6 bold color green text-color green
      layout grid
        0  .  1  .  2  .  3
        .  4  .  5  .  6  .
    matrix
      $0$ $0$ $0$ $0$ $0$ $0$ $0$
      cols [0, 1, 2, 3, 4, 5, 6]
      rows [d]
      headers plain
      highlight (0,3) color orange
```
