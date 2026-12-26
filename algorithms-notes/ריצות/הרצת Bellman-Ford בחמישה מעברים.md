```sketchbit
column
  gap 30
  step : האתחול. סדר הקשתות בכל מעבר: $(b,e)$, $(a,b)$, $(d,a)$, $(c,d)$, $(s,c)$, $(s,a)$, $(d,e)$, $(b,d)$.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      - - - - - -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : מעבר 1: $(b,e)$, $(a,b)$, $(d,a)$, $(c,d)$ לא משפרות.
    graph
      style b -> e, a -> b, d -> a, c -> d dashed color red text-color red
    matrix
      remove highlight (0,0)
      remove highlight (1,0)
  step : מעבר 1: $(s,c)$ משפרת:\n $0+2=2<\infty$
    graph
      remove style b -> e, a -> b, d -> a, c -> d
      style s -> c bold color green text-color green
    matrix
      (d,c) = $2$
      (p,c) = s
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : מעבר 1: $(s,a)$ משפרת:\n $0+6=6<\infty$
    graph
      style s -> a bold color green text-color green
    matrix
      (d,a) = $6$
      (p,a) = s
      remove highlight (0,3)
      remove highlight (1,3)
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : מעבר 1: $(d,e)$, $(b,d)$ לא משפרות. סוף המעבר.
    graph
      style d -> e, b -> d dashed color red text-color red
    matrix
      remove highlight (0,1)
      remove highlight (1,1)
  step : מעבר 2: $(b,e)$ לא משפרת.
    graph
      remove style d -> e, b -> d
      style b -> e dashed color red text-color red
  step : מעבר 2: $(a,b)$ משפרת:\n $6-2=4<\infty$
    graph
      remove style b -> e
      style a -> b bold color green text-color green
    matrix
      (d,b) = $4$
      (p,b) = a
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : מעבר 2: $(d,a)$ לא משפרת.
    graph
      style d -> a dashed color red text-color red
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
  step : מעבר 2: $(c,d)$ משפרת:\n $2+3=5<\infty$
    graph
      remove style d -> a
      style c -> d bold color green text-color green
    matrix
      (d,d) = $5$
      (p,d) = c
      highlight (0,4) color orange
      highlight (1,4) color orange
  step : מעבר 2: $(s,c)$, $(s,a)$ לא משפרות.
    graph
      remove style s -> a, a -> b, s -> c, c -> d
      style a -> b, c -> d bold color green text-color green
      style s -> c, s -> a dashed color red text-color red
    matrix
      remove highlight (0,4)
      remove highlight (1,4)
  step : מעבר 2: $(d,e)$ משפרת:\n $5+2=7<\infty$
    graph
      remove style s -> c, s -> a
      style s -> a, s -> c, d -> e bold color green text-color green
    matrix
      (d,e) = $7$
      (p,e) = d
      highlight (0,5) color orange
      highlight (1,5) color orange
  step : מעבר 2: $(b,d)$ לא משפרת. סוף המעבר.
    graph
      style b -> d dashed color red text-color red
    matrix
      remove highlight (0,5)
      remove highlight (1,5)
  step : מעבר 3: $(b,e)$ משפרת:\n $4+1=5<7$
    graph
      remove style s -> a, a -> b, s -> c, c -> d, d -> e
      remove style b -> d
      style s -> a, a -> b, s -> c, c -> d, b -> e bold color green text-color green
    matrix
      (d,e) = $5$
      (p,e) = b
      highlight (0,5) color orange
      highlight (1,5) color orange
  step : מעבר 3: $(a,b)$ לא משפרת.
    graph
      remove style s -> a, a -> b, s -> c, c -> d, b -> e
      style s -> a, s -> c, c -> d, b -> e bold color green text-color green
      style a -> b dashed color red text-color red
    matrix
      remove highlight (0,5)
      remove highlight (1,5)
  step : מעבר 3: $(d,a)$ משפרת:\n $5-1=4<6$
    graph
      remove style s -> a, s -> c, c -> d, b -> e
      remove style a -> b
      style d -> a, a -> b, s -> c, c -> d, b -> e bold color green text-color green
    matrix
      (d,a) = $4$
      (p,a) = d
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : מעבר 3: $(c,d)$, $(s,c)$, $(s,a)$, $(d,e)$, $(b,d)$ לא משפרות. סוף המעבר.
    graph
      remove style d -> a, a -> b, s -> c, c -> d, b -> e
      style d -> a, a -> b, b -> e bold color green text-color green
      style c -> d, s -> c, s -> a, d -> e, b -> d dashed color red text-color red
    matrix
      remove highlight (0,1)
      remove highlight (1,1)
  step : מעבר 4: $(b,e)$ לא משפרת.
    graph
      remove style d -> a, a -> b, b -> e
      remove style c -> d, s -> c, s -> a, d -> e, b -> d
      style d -> a, a -> b, s -> c, c -> d bold color green text-color green
      style b -> e dashed color red text-color red
  step : מעבר 4: $(a,b)$ משפרת:\n $4-2=2<4$
    graph
      remove style b -> e
      style b -> e bold color green text-color green
    matrix
      (d,b) = $2$
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : מעבר 4: $(d,a)$, $(c,d)$, $(s,c)$, $(s,a)$, $(d,e)$, $(b,d)$ לא משפרות. סוף המעבר.
    graph
      remove style d -> a, a -> b, s -> c, c -> d, b -> e
      style a -> b, b -> e bold color green text-color green
      style d -> a, c -> d, s -> c, s -> a, d -> e, b -> d dashed color red text-color red
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
  step : מעבר 5: $(b,e)$ משפרת:\n $2+1=3<5$
    graph
      remove style d -> a, c -> d, s -> c, s -> a, d -> e, b -> d
      style d -> a, s -> c, c -> d bold color green text-color green
    matrix
      (d,e) = $3$
      highlight (0,5) color orange
      highlight (1,5) color orange
  step : מעבר 5: $(a,b)$, $(d,a)$, $(c,d)$, $(s,c)$, $(s,a)$, $(d,e)$, $(b,d)$ לא משפרות. סוף המעבר.
    graph
      remove style d -> a, a -> b, s -> c, c -> d, b -> e
      style b -> e bold color green text-color green
      style a -> b, d -> a, c -> d, s -> c, s -> a, d -> e, b -> d dashed color red text-color red
    matrix
      remove highlight (0,5)
      remove highlight (1,5)
  step : המעבר האחרון, הבדיקה: אף קשת לא משפרת, ולכן אין מעגל שלילי. $\delta(s,e)=3$.
    graph
      remove style a -> b, d -> a, c -> d, s -> c, s -> a, d -> e, b -> d
      style d -> a, a -> b, s -> c, c -> d bold color green text-color green
      style s, a, b, c, d, e color green
```
