```sketcode
column
  gap 30
  step : האתחול, $\delta_0$: 0 על האלכסון, המשקל של כל קשת, ואינסוף בשאר.
    graph
      1 -> 2 : 8
      1 -> 3 : 5
      2 -> 1 : 3
      3 -> 2 : 2
      layout grid
        .  1  .
        2  .  3
    row
      gap 40
      matrix
        $0$ $8$ $5$
        $3$ $0$ $\infty$
        $\infty$ $2$ $0$
        cols, rows [1, 2, 3]
        headers plain
        title : d
      matrix
        - 1 1
        2 - -
        - 3 -
        cols, rows [1, 2, 3]
        headers plain
        title : p
  step : $k=1$. $d[2,3]$:\n $d[2,1]+d[1,3]={\color{#3280ff}3}+{\color{#3280ff}5}={\color{#fc7100}8}<\infty$\nמשפר, ו־$p[2,3]=p[1,3]=1$.
    graph
      1 -> 2 : 8
      1 -> 3 : 5
      2 -> 1 : 3
      3 -> 2 : 2
      style 1 color green
      layout grid
        .  1  .
        2  .  3
    row
      gap 40
      matrix
        $0$ $8$ $5$
        $3$ $0$ $8$
        $\infty$ $2$ $0$
        cols, rows [1, 2, 3]
        headers plain
        title : d
        highlight (1,2) color orange
        highlight (1,0) color blue
        highlight (0,2) color blue
      matrix
        - 1 1
        2 - 1
        - 3 -
        cols, rows [1, 2, 3]
        headers plain
        title : p
        highlight (1,2) color orange
  step : $k=1$. $d[3,2]$:\n $d[3,1]+d[1,2]=\infty$\nלא משפר.
    graph
      1 -> 2 : 8
      1 -> 3 : 5
      2 -> 1 : 3
      3 -> 2 : 2
      style 1 color green
      layout grid
        .  1  .
        2  .  3
    row
      gap 40
      matrix
        $0$ $8$ $5$
        $3$ $0$ $8$
        $\infty$ $2$ $0$
        cols, rows [1, 2, 3]
        headers plain
        title : d
        highlight (2,0) color blue
        highlight (0,1) color blue
      matrix
        - 1 1
        2 - 1
        - 3 -
        cols, rows [1, 2, 3]
        headers plain
        title : p
  step : $k=2$. $d[1,3]$:\n $d[1,2]+d[2,3]={\color{#3280ff}8}+{\color{#3280ff}8}=16\ge 5$\nלא משפר.
    graph
      1 -> 2 : 8
      1 -> 3 : 5
      2 -> 1 : 3
      3 -> 2 : 2
      style 1, 2 color green
      layout grid
        .  1  .
        2  .  3
    row
      gap 40
      matrix
        $0$ $8$ $5$
        $3$ $0$ $8$
        $\infty$ $2$ $0$
        cols, rows [1, 2, 3]
        headers plain
        title : d
        highlight (0,1) color blue
        highlight (1,2) color blue
      matrix
        - 1 1
        2 - 1
        - 3 -
        cols, rows [1, 2, 3]
        headers plain
        title : p
  step : $k=2$. $d[3,1]$:\n $d[3,2]+d[2,1]={\color{#3280ff}2}+{\color{#3280ff}3}={\color{#fc7100}5}<\infty$\nמשפר, ו־$p[3,1]=p[2,1]=2$.
    graph
      1 -> 2 : 8
      1 -> 3 : 5
      2 -> 1 : 3
      3 -> 2 : 2
      style 1, 2 color green
      layout grid
        .  1  .
        2  .  3
    row
      gap 40
      matrix
        $0$ $8$ $5$
        $3$ $0$ $8$
        $5$ $2$ $0$
        cols, rows [1, 2, 3]
        headers plain
        title : d
        highlight (2,0) color orange
        highlight (2,1) color blue
        highlight (1,0) color blue
      matrix
        - 1 1
        2 - 1
        2 3 -
        cols, rows [1, 2, 3]
        headers plain
        title : p
        highlight (2,0) color orange
  step : $k=3$. $d[1,2]$:\n $d[1,3]+d[3,2]={\color{#3280ff}5}+{\color{#3280ff}2}={\color{#fc7100}7}<8$\nמשפר, ו־$p[1,2]=p[3,2]=3$.
    graph
      1 -> 2 : 8
      1 -> 3 : 5
      2 -> 1 : 3
      3 -> 2 : 2
      style 1, 2, 3 color green
      layout grid
        .  1  .
        2  .  3
    row
      gap 40
      matrix
        $0$ $7$ $5$
        $3$ $0$ $8$
        $5$ $2$ $0$
        cols, rows [1, 2, 3]
        headers plain
        title : d
        highlight (0,1) color orange
        highlight (0,2) color blue
        highlight (2,1) color blue
      matrix
        - 3 1
        2 - 1
        2 3 -
        cols, rows [1, 2, 3]
        headers plain
        title : p
        highlight (0,1) color orange
  step : $k=3$. $d[2,1]$:\n $d[2,3]+d[3,1]={\color{#3280ff}8}+{\color{#3280ff}5}=13\ge 3$\nלא משפר.
    graph
      1 -> 2 : 8
      1 -> 3 : 5
      2 -> 1 : 3
      3 -> 2 : 2
      style 1, 2, 3 color green
      layout grid
        .  1  .
        2  .  3
    row
      gap 40
      matrix
        $0$ $7$ $5$
        $3$ $0$ $8$
        $5$ $2$ $0$
        cols, rows [1, 2, 3]
        headers plain
        title : d
        highlight (1,2) color blue
        highlight (2,0) color blue
      matrix
        - 3 1
        2 - 1
        2 3 -
        cols, rows [1, 2, 3]
        headers plain
        title : p
  step : סיימנו. $d$ היא המטריצה של כל המרחקים, ו־$p$ נותנת את המסלולים.
    graph
      1 -> 2 : 8
      1 -> 3 : 5
      2 -> 1 : 3
      3 -> 2 : 2
      style 1, 2, 3 color green
      layout grid
        .  1  .
        2  .  3
    row
      gap 40
      matrix
        $0$ $7$ $5$
        $3$ $0$ $8$
        $5$ $2$ $0$
        cols, rows [1, 2, 3]
        headers plain
        title : d
      matrix
        - 3 1
        2 - 1
        2 3 -
        cols, rows [1, 2, 3]
        headers plain
        title : p
```
