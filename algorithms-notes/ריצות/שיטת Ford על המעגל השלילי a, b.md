```sketcode
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, ואין הורים.
    graph
      s -> a : 0
      a -> b : 1
      b -> a : -2
      layout grid
        s  .  a  .  b
    matrix
      $0$ $\infty$ $\infty$
      - - -
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(s,a)$:\n $0+{\color{#00c65a}0}={\color{#00c65a}0}<\infty$\nמשפר: $d[a]=0$, $p[a]=s$.
    graph
      s -> a : 0
      a -> b : 1
      b -> a : -2
      style s -> a bold color green
      layout grid
        s  .  a  .  b
    matrix
      $0$ $0$ $\infty$
      - s -
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\n $0+{\color{#00c65a}1}={\color{#00c65a}1}<\infty$\nמשפר: $d[b]=1$, $p[b]=a$.
    graph
      s -> a : 0
      a -> b : 1
      b -> a : -2
      style s -> a, a -> b bold color green
      layout grid
        s  .  a  .  b
    matrix
      $0$ $0$ $1$
      - s a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,a)$:\n $1-{\color{#00c65a}2}={\color{#00c65a}-1}<0$\nמשפר: $d[a]=-1$, $p[a]=b$.
    graph
      s -> a : 0
      a -> b : 1
      b -> a : -2
      style b -> a, a -> b bold color green
      layout grid
        s  .  a  .  b
    matrix
      $0$ $-1$ $1$
      - b a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\n $-1+{\color{#00c65a}1}={\color{#00c65a}0}<1$\nמשפר: $d[b]=0$, $p[b]=a$.
    graph
      s -> a : 0
      a -> b : 1
      b -> a : -2
      style b -> a, a -> b bold color green
      layout grid
        s  .  a  .  b
    matrix
      $0$ $-1$ $0$
      - b a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,a)$:\n $0-{\color{#00c65a}2}={\color{#00c65a}-2}<-1$\nמשפר: $d[a]=-2$, $p[a]=b$.
    graph
      s -> a : 0
      a -> b : 1
      b -> a : -2
      style b -> a, a -> b bold color green
      layout grid
        s  .  a  .  b
    matrix
      $0$ $-2$ $0$
      - b a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\n $-2+{\color{#00c65a}1}={\color{#00c65a}-1}<0$\nמשפר: $d[b]=-1$, $p[b]=a$.
    graph
      s -> a : 0
      a -> b : 1
      b -> a : -2
      style b -> a, a -> b bold color green
      layout grid
        s  .  a  .  b
    matrix
      $0$ $-2$ $-1$
      - b a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : כל סיבוב במעגל משפר את $a$ ואת $b$ בעוד ${\color{#00c65a}1}$, ותמיד נשארת עליו קשת משפרת.
    graph
      s -> a : 0
      a -> b : 1
      b -> a : -2
      style b -> a, a -> b bold color green
      style a, b color red
      layout grid
        s  .  a  .  b
    matrix
      $0$ $-2$ $-1$
      - b a
      cols [s, a, b]
      rows [d, p]
      headers plain
```
