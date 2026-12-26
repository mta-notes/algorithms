```sketchbit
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
      highlight touched color orange
  step : איטרציה 1: Relax על $(s,x)$:\n $0+5=5<\infty$\nמשפר: $d[x]=5$, $p[x]=s$.
    graph
      style s -> x bold color green text-color green
    matrix
      (d,x) = $5$
      (p,x) = s
      remove highlight (0,0)
      remove highlight (1,0)
  step : איטרציה 1: Relax על $(x,s)$:\n $5-2=3\ge 0$\nלא משפר.
    graph
      style x -> s dashed color red text-color red
  step : איטרציה 1: Relax על $(s,y)$:\n $0+8=8<\infty$\nמשפר: $d[y]=8$, $p[y]=s$.
    graph
      remove style x -> s
      style s -> y bold color green text-color green
    matrix
      (d,y) = $8$
      (p,y) = s
  step : איטרציה 1: Relax על $(y,t)$:\n $8+1=9<\infty$\nמשפר: $d[t]=9$, $p[t]=y$.
    graph
      style y -> t bold color green text-color green
    matrix
      (d,t) = $9$
      (p,t) = y
  step : איטרציה 1: Relax על $(t,x)$:\n $9+7=16\ge 5$\nלא משפר.
    graph
      style t -> x dashed color red text-color red
  step : איטרציה 1: Relax על $(s,t)$:\n $0-4=-4<9$\nמשפר: $d[t]=-4$, $p[t]=s$.
    graph
      remove style s -> x, s -> y, y -> t
      remove style t -> x
      style s -> x, s -> y, s -> t bold color green text-color green
    matrix
      (d,t) = $-4$
      (p,t) = s
  step : איטרציה 1: Relax על $(y,x)$:\n $8-3=5\ge 5$\nלא משפר.
    graph
      style y -> x dashed color red text-color red
  step : איטרציה 2: $(s,x)$, $(x,s)$, $(s,y)$, $(y,t)$ לא משפרות.
    graph
      remove style s -> x, s -> y, s -> t
      remove style y -> x
      style s -> t bold color green text-color green
      style s -> x, x -> s, s -> y, y -> t dashed color red text-color red
  step : איטרציה 2: Relax על $(t,x)$:\n $-4+7=3<5$\nמשפר: $d[x]=3$, $p[x]=t$.
    graph
      remove style s -> x, x -> s, s -> y, y -> t
      style t -> x, s -> y bold color green text-color green
    matrix
      (d,x) = $3$
      (p,x) = t
  step : איטרציה 2: $(s,t)$, $(y,x)$ לא משפרות.
    graph
      remove style t -> x, s -> y, s -> t
      style t -> x, s -> y bold color green text-color green
      style s -> t, y -> x dashed color red text-color red
  step : איטרציה 3: אף קשת לא משפרת.
    graph
      remove style t -> x, s -> y
      style s -> x, x -> s, s -> y, y -> t, t -> x dashed color red text-color red
  step : המעבר האחרון, הבדיקה: אף קשת לא משפרת. אין מעגל שלילי, ואלה ה־$\delta$־ות.
    graph
      remove style s -> x, x -> s, s -> y, y -> t, t -> x, s -> t, y -> x
      style t -> x, s -> y, s -> t bold color green text-color green
      style s, x, y, t color green
```
