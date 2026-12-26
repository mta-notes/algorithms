```sketchbit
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
      highlight touched color orange
  step : תורו של $s$. Relax על $(s,a)$:\n $0+5=5<\infty$\nמשפר: $d[a]=5$, $p[a]=s$.
    graph
      style s -> a bold color green text-color green
    matrix
      (d,a) = $5$
      (p,a) = s
      remove highlight (0,0)
      remove highlight (1,0)
  step : תורו של $s$. Relax על $(s,b)$:\n $0+6=6<\infty$\nמשפר: $d[b]=6$, $p[b]=s$.
    graph
      style s -> b bold color green text-color green
    matrix
      (d,b) = $6$
      (p,b) = s
  step : תורו של $b$. Relax על $(b,a)$:\n $6-2=4<5$\nמשפר: $d[a]=4$, $p[a]=b$.
    graph
      remove style s -> a, s -> b
      remove ring s
      style b -> a, s -> b bold color green text-color green
      ring b color orange
    matrix
      (d,a) = $4$
      (p,a) = b
  step : תורו של $b$. Relax על $(b,c)$:\n $6-3=3<\infty$\nמשפר: $d[c]=3$, $p[c]=b$.
    graph
      style b -> c bold color green text-color green
    matrix
      (d,c) = $3$
      (p,c) = b
  step : תורו של $a$. Relax על $(a,c)$:\n $4-4=0<3$\nמשפר: $d[c]=0$, $p[c]=a$.
    graph
      remove style b -> a, s -> b, b -> c
      remove ring b
      style b -> a, s -> b, a -> c bold color green text-color green
      ring a color orange
    matrix
      (d,c) = $0$
      (p,c) = a
  step : תורו של $c$. לא יוצאות ממנו קשתות.
    graph
      remove ring a
      ring c color orange
  step : סיימנו. $\delta(s,b)=6$, $\delta(s,a)=4$, $\delta(s,c)=0$, והעץ יצא שרשרת.
    graph
      remove ring c
      style s, a, b, c color green
```
