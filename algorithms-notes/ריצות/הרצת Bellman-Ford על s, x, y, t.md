```sketcode
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, ואין הורים.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, x, y, t]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : איטרציה 1: Relax על $(s,x)$:\n $0+5=5<\infty$\nמשפר: $d[x]=5$, $p[x]=s$.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style s -> x bold color green text-color green
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $5$ $\infty$ $\infty$
      - s - -
      cols [s, x, y, t]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : איטרציה 1: Relax על $(x,s)$:\n $5-2=3\ge 0$\nלא משפר.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style s -> x bold color green text-color green
      style x -> s dashed color red text-color red
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $5$ $\infty$ $\infty$
      - s - -
      cols [s, x, y, t]
      rows [d, p]
      headers plain
  step : איטרציה 1: Relax על $(s,y)$:\n $0+8=8<\infty$\nמשפר: $d[y]=8$, $p[y]=s$.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style s -> x, s -> y bold color green text-color green
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $5$ $8$ $\infty$
      - s s -
      cols [s, x, y, t]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : איטרציה 1: Relax על $(y,t)$:\n $8+1=9<\infty$\nמשפר: $d[t]=9$, $p[t]=y$.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style s -> x, s -> y, y -> t bold color green text-color green
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $5$ $8$ $9$
      - s s y
      cols [s, x, y, t]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : איטרציה 1: Relax על $(t,x)$:\n $9+7=16\ge 5$\nלא משפר.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style s -> x, s -> y, y -> t bold color green text-color green
      style t -> x dashed color red text-color red
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $5$ $8$ $9$
      - s s y
      cols [s, x, y, t]
      rows [d, p]
      headers plain
  step : איטרציה 1: Relax על $(s,t)$:\n $0-4=-4<9$\nמשפר: $d[t]=-4$, $p[t]=s$.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style s -> x, s -> y, s -> t bold color green text-color green
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $5$ $8$ $-4$
      - s s s
      cols [s, x, y, t]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : איטרציה 1: Relax על $(y,x)$:\n $8-3=5\ge 5$\nלא משפר.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style s -> x, s -> y, s -> t bold color green text-color green
      style y -> x dashed color red text-color red
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $5$ $8$ $-4$
      - s s s
      cols [s, x, y, t]
      rows [d, p]
      headers plain
  step : איטרציה 2: $(s,x)$, $(x,s)$, $(s,y)$, $(y,t)$ לא משפרות.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style s -> t bold color green text-color green
      style s -> x, x -> s, s -> y, y -> t dashed color red text-color red
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $5$ $8$ $-4$
      - s s s
      cols [s, x, y, t]
      rows [d, p]
      headers plain
  step : איטרציה 2: Relax על $(t,x)$:\n $-4+7=3<5$\nמשפר: $d[x]=3$, $p[x]=t$.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style t -> x, s -> y, s -> t bold color green text-color green
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $3$ $8$ $-4$
      - t s s
      cols [s, x, y, t]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : איטרציה 2: $(s,t)$, $(y,x)$ לא משפרות.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style t -> x, s -> y bold color green text-color green
      style s -> t, y -> x dashed color red text-color red
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $3$ $8$ $-4$
      - t s s
      cols [s, x, y, t]
      rows [d, p]
      headers plain
  step : איטרציה 3: אף קשת לא משפרת.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style s -> x, x -> s, s -> y, y -> t, t -> x, s -> t, y -> x dashed color red text-color red
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $3$ $8$ $-4$
      - t s s
      cols [s, x, y, t]
      rows [d, p]
      headers plain
  step : המעבר האחרון, הבדיקה: אף קשת לא משפרת. אין מעגל שלילי, ואלה ה־$\delta$־ות.
    graph
      s -> x : 5
      x -> s : -2
      s -> y : 8
      y -> t : 1
      t -> x : 7
      s -> t : -4
      y -> x : -3
      style t -> x, s -> y, s -> t bold color green text-color green
      style s, x, y, t color green
      layout grid
        x  .  .  .  t
        .  .  .  .  .
        .  .  s  .  .
        .  .  .  .  .
        .  .  y  .  .
    matrix
      $0$ $3$ $8$ $-4$
      - t s s
      cols [s, x, y, t]
      rows [d, p]
      headers plain
```
