```sketcode
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, ואין הורים.
    graph
      s -> a : 3
      a -> b : 2
      b -> v : 8
      s -> b : 4
      layout grid
        .  a  .  .
        s  .  b  v
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(s,a)$:\n $0+{\color{#00c65a}3}={\color{#00c65a}3}<\infty$\nמשפר: $d[a]=3$, $p[a]=s$.
    graph
      s -> a : 3
      a -> b : 2
      b -> v : 8
      s -> b : 4
      style s -> a bold color green
      layout grid
        .  a  .  .
        s  .  b  v
    matrix
      $0$ $3$ $\infty$ $\infty$
      - s - -
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\n $3+{\color{#00c65a}2}={\color{#00c65a}5}<\infty$\nמשפר: $d[b]=5$, $p[b]=a$.
    graph
      s -> a : 3
      a -> b : 2
      b -> v : 8
      s -> b : 4
      style s -> a, a -> b bold color green
      layout grid
        .  a  .  .
        s  .  b  v
    matrix
      $0$ $3$ $5$ $\infty$
      - s a -
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,v)$:\n $5+{\color{#00c65a}8}={\color{#00c65a}13}<\infty$\nמשפר: $d[v]=13$, $p[v]=b$. המסלול לפי ההורים, $s, a, b, v$, שוקל בדיוק ${\color{#00c65a}13}$.
    graph
      s -> a : 3
      a -> b : 2
      b -> v : 8
      s -> b : 4
      style s -> a, a -> b, b -> v bold color green
      layout grid
        .  a  .  .
        s  .  b  v
    matrix
      $0$ $3$ $5$ $13$
      - s a b
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : Relax על $(s,b)$:\n $0+{\color{#00c65a}4}={\color{#00c65a}4}<5$\nמשפר: $d[b]=4$, $p[b]=s$. עכשיו המסלול לפי ההורים הוא $s, b, v$, והוא שוקל ${\color{#00c65a}12}$, אבל $d[v]$ עדיין $13$.
    graph
      s -> a : 3
      a -> b : 2
      b -> v : 8
      s -> b : 4
      style s -> a, s -> b, b -> v bold color green
      layout grid
        .  a  .  .
        s  .  b  v
    matrix
      $0$ $3$ $4$ $13$
      - s s b
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,v)$:\n $4+{\color{#00c65a}8}={\color{#00c65a}12}<13$\nמשפר: $d[v]=12$, $p[v]=b$. $d[v]$ שוב שווה למשקל של המסלול.
    graph
      s -> a : 3
      a -> b : 2
      b -> v : 8
      s -> b : 4
      style s -> a, s -> b, b -> v bold color green
      layout grid
        .  a  .  .
        s  .  b  v
    matrix
      $0$ $3$ $4$ $12$
      - s s b
      cols [s, a, b, v]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
```
