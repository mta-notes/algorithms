```sketcode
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
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style b -> e, a -> b, d -> a, c -> d dashed color red text-color red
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
  step : מעבר 1: $(s,c)$ משפרת:\n $0+2=2<\infty$
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> c bold color green text-color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $\infty$ $\infty$ $2$ $\infty$ $\infty$
      - - - s - -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : מעבר 1: $(s,a)$ משפרת:\n $0+6=6<\infty$
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, s -> c bold color green text-color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $\infty$ $2$ $\infty$ $\infty$
      - s - s - -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : מעבר 1: $(d,e)$, $(b,d)$ לא משפרות. סוף המעבר.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, s -> c bold color green text-color green
      style d -> e, b -> d dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $\infty$ $2$ $\infty$ $\infty$
      - s - s - -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : מעבר 2: $(b,e)$ לא משפרת.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, s -> c bold color green text-color green
      style b -> e dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $\infty$ $2$ $\infty$ $\infty$
      - s - s - -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : מעבר 2: $(a,b)$ משפרת:\n $6-2=4<\infty$
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, a -> b, s -> c bold color green text-color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $4$ $2$ $\infty$ $\infty$
      - s a s - -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : מעבר 2: $(d,a)$ לא משפרת.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, a -> b, s -> c bold color green text-color green
      style d -> a dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $4$ $2$ $\infty$ $\infty$
      - s a s - -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : מעבר 2: $(c,d)$ משפרת:\n $2+3=5<\infty$
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, a -> b, s -> c, c -> d bold color green text-color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $4$ $2$ $5$ $\infty$
      - s a s c -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,4) color orange
      highlight (1,4) color orange
  step : מעבר 2: $(s,c)$, $(s,a)$ לא משפרות.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style a -> b, c -> d bold color green text-color green
      style s -> c, s -> a dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $4$ $2$ $5$ $\infty$
      - s a s c -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : מעבר 2: $(d,e)$ משפרת:\n $5+2=7<\infty$
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, a -> b, s -> c, c -> d, d -> e bold color green text-color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $4$ $2$ $5$ $7$
      - s a s c d
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,5) color orange
      highlight (1,5) color orange
  step : מעבר 2: $(b,d)$ לא משפרת. סוף המעבר.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, a -> b, s -> c, c -> d, d -> e bold color green text-color green
      style b -> d dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $4$ $2$ $5$ $7$
      - s a s c d
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : מעבר 3: $(b,e)$ משפרת:\n $4+1=5<7$
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, a -> b, s -> c, c -> d, b -> e bold color green text-color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $4$ $2$ $5$ $5$
      - s a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,5) color orange
      highlight (1,5) color orange
  step : מעבר 3: $(a,b)$ לא משפרת.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style s -> a, s -> c, c -> d, b -> e bold color green text-color green
      style a -> b dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $6$ $4$ $2$ $5$ $5$
      - s a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : מעבר 3: $(d,a)$ משפרת:\n $5-1=4<6$
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style d -> a, a -> b, s -> c, c -> d, b -> e bold color green text-color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $4$ $4$ $2$ $5$ $5$
      - d a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : מעבר 3: $(c,d)$, $(s,c)$, $(s,a)$, $(d,e)$, $(b,d)$ לא משפרות. סוף המעבר.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style d -> a, a -> b, b -> e bold color green text-color green
      style c -> d, s -> c, s -> a, d -> e, b -> d dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $4$ $4$ $2$ $5$ $5$
      - d a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : מעבר 4: $(b,e)$ לא משפרת.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style d -> a, a -> b, s -> c, c -> d bold color green text-color green
      style b -> e dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $4$ $4$ $2$ $5$ $5$
      - d a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : מעבר 4: $(a,b)$ משפרת:\n $4-2=2<4$
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style d -> a, a -> b, s -> c, c -> d, b -> e bold color green text-color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $4$ $2$ $2$ $5$ $5$
      - d a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : מעבר 4: $(d,a)$, $(c,d)$, $(s,c)$, $(s,a)$, $(d,e)$, $(b,d)$ לא משפרות. סוף המעבר.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style a -> b, b -> e bold color green text-color green
      style d -> a, c -> d, s -> c, s -> a, d -> e, b -> d dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $4$ $2$ $2$ $5$ $5$
      - d a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : מעבר 5: $(b,e)$ משפרת:\n $2+1=3<5$
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style d -> a, a -> b, s -> c, c -> d, b -> e bold color green text-color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $4$ $2$ $2$ $5$ $3$
      - d a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,5) color orange
      highlight (1,5) color orange
  step : מעבר 5: $(a,b)$, $(d,a)$, $(c,d)$, $(s,c)$, $(s,a)$, $(d,e)$, $(b,d)$ לא משפרות. סוף המעבר.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style b -> e bold color green text-color green
      style a -> b, d -> a, c -> d, s -> c, s -> a, d -> e, b -> d dashed color red text-color red
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $4$ $2$ $2$ $5$ $3$
      - d a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
  step : המעבר האחרון, הבדיקה: אף קשת לא משפרת, ולכן אין מעגל שלילי. $\delta(s,e)=3$.
    graph
      s -> a : 6
      a -> b : -2
      s -> c : 2
      c -> d : 3
      d -> a : -1
      b -> d : 4
      b -> e : 1
      d -> e : 2
      style d -> a, a -> b, s -> c, c -> d, b -> e bold color green text-color green
      style s, a, b, c, d, e color green
      layout grid
        s  .  a  .  b
        .  .  .  .  .
        c  .  d  .  e
    matrix
      $0$ $4$ $2$ $2$ $5$ $3$
      - d a s c b
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
```
