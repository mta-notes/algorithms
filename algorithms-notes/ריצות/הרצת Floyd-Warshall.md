```sketchbit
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
      matrix M1
        $0$ $8$ $5$
        $3$ $0$ $\infty$
        $\infty$ $2$ $0$
        cols, rows [1, 2, 3]
        headers plain
        title : d
        highlight touched color orange
      matrix M2
        - 1 1
        2 - -
        - 3 -
        cols, rows [1, 2, 3]
        headers plain
        title : p
        highlight touched color orange
  step : $k=1$. $d[2,3]$:\n $d[2,1]+d[1,3]=3+5=8<\infty$\nמשפר, ו־$p[2,3]=p[1,3]=1$.
    graph
      style 1 color green
    M1
      (1,2) = $8$
      highlight (1,0) color blue
      highlight (0,2) color blue
    M2
      (1,2) = 1
  step : $k=1$. $d[3,2]$:\n $d[3,1]+d[1,2]=\infty$\nלא משפר.
    M1
      remove highlight (1,0)
      remove highlight (0,2)
      highlight (2,0) color blue
      highlight (0,1) color blue
  step : $k=2$. $d[1,3]$:\n $d[1,2]+d[2,3]=8+8=16\ge 5$\nלא משפר.
    graph
      style 2 color green
    M1
      remove highlight (2,0)
      highlight (1,2) color blue
  step : $k=2$. $d[3,1]$:\n $d[3,2]+d[2,1]=2+3=5<\infty$\nמשפר, ו־$p[3,1]=p[2,1]=2$.
    M1
      (2,0) = $5$
      remove highlight (0,1)
      remove highlight (1,2)
      highlight (2,1) color blue
      highlight (1,0) color blue
    M2
      (2,0) = 2
  step : $k=3$. $d[1,2]$:\n $d[1,3]+d[3,2]=5+2=7<8$\nמשפר, ו־$p[1,2]=p[3,2]=3$.
    graph
      style 3 color green
    M1
      (0,1) = $7$
      remove highlight (1,0)
      highlight (0,2) color blue
    M2
      (0,1) = 3
  step : $k=3$. $d[2,1]$:\n $d[2,3]+d[3,1]=8+5=13\ge 3$\nלא משפר.
    M1
      remove highlight (0,2)
      remove highlight (2,1)
      highlight (1,2) color blue
      highlight (2,0) color blue
  step : סיימנו. $d$ היא המטריצה של כל המרחקים, ו־$p$ נותנת את המסלולים.
    M1
      remove highlight (1,2)
      remove highlight (2,0)
```
