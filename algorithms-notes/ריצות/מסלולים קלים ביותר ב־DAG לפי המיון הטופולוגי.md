```sketcode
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
  step : תורו של $s$. Relax על $(s,a)$:\n $0+{\color{#00c65a}6}={\color{#00c65a}6}<\infty$\nמשפר: $d[a]=6$, $p[a]=s$.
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
      style s -> a bold color green
      ring s color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $\infty$ $\infty$ $\infty$ $\infty$
      - s - - - -
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : תורו של $s$. Relax על $(s,d)$:\n $0+{\color{#00c65a}1}={\color{#00c65a}1}<\infty$\nמשפר: $d[d]=1$, $p[d]=s$.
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
      style s -> a, s -> d bold color green
      ring s color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $1$ $\infty$ $\infty$ $\infty$
      - s s - - -
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : תורו של $a$. Relax על $(a,e)$:\n $6+{\color{#00c65a}2}={\color{#00c65a}8}<\infty$\nמשפר: $d[e]=8$, $p[e]=a$.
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
      style s -> a, s -> d, a -> e bold color green
      ring a color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $1$ $8$ $\infty$ $\infty$
      - s s a - -
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : תורו של $a$. Relax על $(a,b)$:\n $6+{\color{#00c65a}2}={\color{#00c65a}8}<\infty$\nמשפר: $d[b]=8$, $p[b]=a$.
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
      style s -> a, s -> d, a -> e, a -> b bold color green
      ring a color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $1$ $8$ $8$ $\infty$
      - s s a a -
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
      highlight (0,4) color orange
      highlight (1,4) color orange
  step : תורו של $d$. Relax על $(d,e)$:\n $1+{\color{#00c65a}1}={\color{#00c65a}2}<8$\nמשפר: $d[e]=2$, $p[e]=d$.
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
      style s -> a, s -> d, d -> e, a -> b bold color green
      ring d color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $1$ $2$ $8$ $\infty$
      - s s d a -
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : תורו של $e$. Relax על $(e,b)$:\n $2+{\color{#00c65a}1}={\color{#00c65a}3}<8$\nמשפר: $d[b]=3$, $p[b]=e$.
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
      style s -> a, s -> d, d -> e, e -> b bold color green
      ring e color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $1$ $2$ $3$ $\infty$
      - s s d e -
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
      highlight (0,4) color orange
      highlight (1,4) color orange
  step : תורו של $e$. Relax על $(e,f)$:\n $2+{\color{#00c65a}3}={\color{#00c65a}5}<\infty$\nמשפר: $d[f]=5$, $p[f]=e$.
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
      style s -> a, s -> d, d -> e, e -> b, e -> f bold color green
      ring e color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $1$ $2$ $3$ $5$
      - s s d e e
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
      highlight (0,5) color orange
      highlight (1,5) color orange
  step : תורו של $b$. לא יוצאות ממנו קשתות.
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
      style s -> a, s -> d, d -> e, e -> b, e -> f bold color green
      ring b color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $1$ $2$ $3$ $5$
      - s s d e e
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
  step : תורו של $f$. לא יוצאות ממנו קשתות.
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
      style s -> a, s -> d, d -> e, e -> b, e -> f bold color green
      ring f color orange
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $1$ $2$ $3$ $5$
      - s s d e e
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
  step : מעבר אחד, וכולם מסודרים. $\delta(s,f)=5$, דרך $s, d, e, f$.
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
      style s -> a, s -> d, d -> e, e -> b, e -> f bold color green
      style s, a, d, e, b, f color green
      layout grid
        s  a  d  e  b  f
    matrix
      $0$ $6$ $1$ $2$ $3$ $5$
      - s s d e e
      cols [s, a, d, e, b, f]
      rows [d, p]
      headers plain
```
