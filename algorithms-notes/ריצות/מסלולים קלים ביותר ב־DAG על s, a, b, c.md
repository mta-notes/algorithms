```sketcode
column
  gap 30
  step : המיון הטופולוגי: $s, b, a, c$. אחריו האתחול.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      ring s color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : תורו של $s$. Relax על $(s,a)$: $0+5=5<\infty$. משפר: $d[a]=5$, $p[a]=s$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style s -> a bold color green
      ring s color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $5$ $\infty$ $\infty$
      - s - -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : תורו של $s$. Relax על $(s,b)$: $0+6=6<\infty$. משפר: $d[b]=6$, $p[b]=s$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style s -> a, s -> b bold color green
      ring s color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $5$ $6$ $\infty$
      - s s -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : תורו של $b$. Relax על $(b,a)$: $6-2=4<5$. משפר: $d[a]=4$, $p[a]=b$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b bold color green
      ring b color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $\infty$
      - b s -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : תורו של $b$. Relax על $(b,c)$: $6-3=3<\infty$. משפר: $d[c]=3$, $p[c]=b$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b, b -> c bold color green
      ring b color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $3$
      - b s b
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : תורו של $a$. Relax על $(a,c)$: $4-4=0<3$. משפר: $d[c]=0$, $p[c]=a$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b, a -> c bold color green
      ring a color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $0$
      - b s a
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : תורו של $c$. לא יוצאות ממנו קשתות.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b, a -> c bold color green
      ring c color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $0$
      - b s a
      cols [s, a, b, c]
      rows [d, p]
      headers plain
  step : סיימנו. $\delta(s,b)=6$, $\delta(s,a)=4$, $\delta(s,c)=0$, והעץ יצא שרשרת.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b, a -> c bold color green
      style s, a, b, c color green
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $0$
      - b s a
      cols [s, a, b, c]
      rows [d, p]
      headers plain
```
