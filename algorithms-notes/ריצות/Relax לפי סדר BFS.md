```sketcode
column
  gap 30
  step : האתחול. ב־BFS מ־$s$: רמה 0 היא $s$, רמה 1 היא $a$ ו־$b$, רמה 2 היא $v$.
    graph
      s -> a : 5
      s -> b : 1
      b -> a : 2
      a -> v : 7
      ring s color orange
      layout grid
        .  a  .
        s  .  v
        .  b  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : רמה 0: Relax על $(s,a)$:\n $0+{\color{#00c65a}5}={\color{#00c65a}5}<\infty$\nמשפר: $d[a]=5$, $p[a]=s$. אבל $a$ עוד לא מסודר.
    graph
      s -> a : 5
      s -> b : 1
      b -> a : 2
      a -> v : 7
      style s -> a bold color green
      ring s color orange
      layout grid
        .  a  .
        s  .  v
        .  b  .
    matrix
      $0$ $5$ $\infty$ $\infty$
      - s - -
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : רמה 0: Relax על $(s,b)$:\n $0+{\color{#00c65a}1}={\color{#00c65a}1}<\infty$\nמשפר: $d[b]=1$, $p[b]=s$.
    graph
      s -> a : 5
      s -> b : 1
      b -> a : 2
      a -> v : 7
      style s -> a, s -> b bold color green
      ring s color orange
      layout grid
        .  a  .
        s  .  v
        .  b  .
    matrix
      $0$ $5$ $1$ $\infty$
      - s s -
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : רמה 1: Relax על $(a,v)$:\n $5+{\color{#00c65a}7}={\color{#00c65a}12}<\infty$\nמשפר: $d[v]=12$, $p[v]=a$. הקדים את זמנו.
    graph
      s -> a : 5
      s -> b : 1
      b -> a : 2
      a -> v : 7
      style s -> a, s -> b, a -> v bold color green
      ring a color orange
      layout grid
        .  a  .
        s  .  v
        .  b  .
    matrix
      $0$ $5$ $1$ $12$
      - s s a
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : רמה 1: Relax על $(b,a)$:\n $1+{\color{#00c65a}2}={\color{#00c65a}3}<5$\nמשפר: $d[a]=3$, $p[a]=b$. עכשיו $a$ מסודר, אבל מאוחר מדי.
    graph
      s -> a : 5
      s -> b : 1
      b -> a : 2
      a -> v : 7
      style b -> a, s -> b, a -> v bold color green
      ring b color orange
      layout grid
        .  a  .
        s  .  v
        .  b  .
    matrix
      $0$ $3$ $1$ $12$
      - b s a
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : נגמרו הקשתות. $d[v]={\color{#fb2c36}12}$, אבל המסלול $s, b, a, v$ שוקל:\n ${\color{#00c65a}1}+{\color{#00c65a}2}+{\color{#00c65a}7}={\color{#00c65a}10}$
    graph
      s -> a : 5
      s -> b : 1
      b -> a : 2
      a -> v : 7
      style b -> a, s -> b, a -> v bold color green
      style v color red
      layout grid
        .  a  .
        s  .  v
        .  b  .
    matrix
      $0$ $3$ $1$ $12$
      - b s a
      cols [s, a, b, v]
      rows [d, p]
      headers plain
```
