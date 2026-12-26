```sketchbit
column
  gap 30
  step : הסדר הרע: $(b,v)$, $(a,b)$, $(s,a)$.
    graph
      s -> a : 1
      a -> b : 0
      b -> v : 3
      layout grid
        s  a  b  v
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
      highlight touched color orange
  step : איטרציה 1: $(b,v)$ ו־$(a,b)$ לא עושות כלום. אינסוף מול אינסוף.
    graph
      style b -> v, a -> b dashed color red text-color red
    matrix
      remove highlight (0,0)
      remove highlight (1,0)
  step : איטרציה 1: Relax על $(s,a)$:\n $0+1=1<\infty$\nמשפר: $d[a]=1$, $p[a]=s$. רק $a$ מסודר.
    graph
      remove style b -> v, a -> b
      style s -> a bold color green text-color green
    matrix
      (d,a) = $1$
      (p,a) = s
  step : איטרציה 2: $(b,v)$ עוד לא עושה כלום.
    graph
      style b -> v dashed color red text-color red
  step : איטרציה 2: Relax על $(a,b)$:\n $1+0=1<\infty$\nמשפר: $d[b]=1$, $p[b]=a$. גם $b$ מסודר.
    graph
      remove style b -> v
      style a -> b bold color green text-color green
    matrix
      (d,b) = $1$
      (p,b) = a
  step : איטרציה 3: Relax על $(b,v)$:\n $1+3=4<\infty$\nמשפר: $d[v]=4$, $p[v]=b$. ורק עכשיו $v$ מסודר.
    graph
      style b -> v bold color green text-color green
    matrix
      (d,v) = $4$
      (p,v) = b
```
