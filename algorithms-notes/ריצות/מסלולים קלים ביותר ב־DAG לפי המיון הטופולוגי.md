```sketchbit
column
  gap 30
  step : הקודקודים מסודרים לפי המיון הטופולוגי: $s, a, d, e, b, f$. כל הקשתות הולכות ימינה.
    graph
      s -> a : 6
      s -> d : 1
      a -> e : 2
      a -> b : 2
      d -> e : 1
      e -> b : 1
      e -> f : 3
      route s -> d bend -45
      route a -> e bend 45
      route a -> b bend -75
      route e -> f bend 45
      style all inline
      ring s color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      - - - - - -
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
      highlight touched color orange
  step : תורו של $s$. Relax על $(s,a)$:\n $0+6=6<\infty$\nמשפר: $d[a]=6$, $p[a]=s$.
    graph
      style s -> a bold color green text-color green
    matrix
      (d,a) = $6$
      (p,a) = s
      remove highlight (0,0)
      remove highlight (1,0)
  step : תורו של $s$. Relax על $(s,d)$:\n $0+1=1<\infty$\nמשפר: $d[d]=1$, $p[d]=s$.
    graph
      style s -> d bold color green text-color green
    matrix
      (d,d) = $1$
      (p,d) = s
  step : תורו של $a$. Relax על $(a,e)$:\n $6+2=8<\infty$\nמשפר: $d[e]=8$, $p[e]=a$.
    graph
      remove ring s
      style a -> e bold color green text-color green
      ring a color orange
    matrix
      (d,e) = $8$
      (p,e) = a
  step : תורו של $a$. Relax על $(a,b)$:\n $6+2=8<\infty$\nמשפר: $d[b]=8$, $p[b]=a$.
    graph
      style a -> b bold color green text-color green
    matrix
      (d,b) = $8$
      (p,b) = a
  step : תורו של $d$. Relax על $(d,e)$:\n $1+1=2<8$\nמשפר: $d[e]=2$, $p[e]=d$.
    graph
      remove style s -> a, s -> d, a -> e, a -> b
      remove ring a
      style s -> a, s -> d, d -> e, a -> b bold color green text-color green
      ring d color orange
    matrix
      (d,e) = $2$
      (p,e) = d
  step : תורו של $e$. Relax על $(e,b)$:\n $2+1=3<8$\nמשפר: $d[b]=3$, $p[b]=e$.
    graph
      remove style s -> a, s -> d, d -> e, a -> b
      remove ring d
      style s -> a, s -> d, d -> e, e -> b bold color green text-color green
      ring e color orange
    matrix
      (d,b) = $3$
      (p,b) = e
  step : תורו של $e$. Relax על $(e,f)$:\n $2+3=5<\infty$\nמשפר: $d[f]=5$, $p[f]=e$.
    graph
      style e -> f bold color green text-color green
    matrix
      (d,f) = $5$
      (p,f) = e
  step : תורו של $b$. לא יוצאות ממנו קשתות.
    graph
      remove ring e
      ring b color orange
  step : תורו של $f$. לא יוצאות ממנו קשתות.
    graph
      remove ring b
      ring f color orange
  step : מעבר אחד, וכולם מסודרים. $\delta(s,f)=5$, דרך $s, d, e, f$.
    graph
      remove ring f
      style s, a, d, e, b, f color green
```
