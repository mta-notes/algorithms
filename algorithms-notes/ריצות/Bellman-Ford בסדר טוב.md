```sketcode
column
  gap 30
  step : הסדר הטוב: $(s,a)$, $(a,b)$, $(b,v)$.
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
  step : איטרציה 1: Relax על $(s,a)$:\n $0+{\color{#00c65a}1}={\color{#00c65a}1}<\infty$\nמשפר: $d[a]=1$, $p[a]=s$.
    graph
      s -> a : 1
      a -> b : 0
      b -> v : 3
      style s -> a bold color green
      layout grid
        s  a  b  v
    matrix
      $0$ $1$ $\infty$ $\infty$
      - s - -
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : איטרציה 1: Relax על $(a,b)$:\n $1+{\color{#00c65a}0}={\color{#00c65a}1}<\infty$\nמשפר: $d[b]=1$, $p[b]=a$.
    graph
      s -> a : 1
      a -> b : 0
      b -> v : 3
      style s -> a, a -> b bold color green
      layout grid
        s  a  b  v
    matrix
      $0$ $1$ $1$ $\infty$
      - s a -
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : איטרציה 1: Relax על $(b,v)$:\n $1+{\color{#00c65a}3}={\color{#00c65a}4}<\infty$\nמשפר: $d[v]=4$, $p[v]=b$.
    graph
      s -> a : 1
      a -> b : 0
      b -> v : 3
      style s -> a, a -> b, b -> v bold color green
      layout grid
        s  a  b  v
    matrix
      $0$ $1$ $1$ $4$
      - s a b
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : כבר בסוף האיטרציה הראשונה כולם מסודרים. השנייה והשלישית מיותרות.
    graph
      s -> a : 1
      a -> b : 0
      b -> v : 3
      style s -> a, a -> b, b -> v bold color green
      style s, a, b, v color green
      layout grid
        s  a  b  v
    matrix
      $0$ $1$ $1$ $4$
      - s a b
      cols [s, a, b, v]
      rows [d, p]
      headers plain
```
