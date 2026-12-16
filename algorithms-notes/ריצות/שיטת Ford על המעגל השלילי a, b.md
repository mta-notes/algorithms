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
  step : Relax על $(s,a)$: $0+0=0<\infty$. משפר: $d[a]=0$, $p[a]=s$.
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
  step : Relax על $(a,b)$: $0+1=1<\infty$. משפר: $d[b]=1$, $p[b]=a$.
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
  step : Relax על $(b,a)$: $1-2=-1<0$. משפר: $d[a]=-1$, $p[a]=b$.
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
  step : Relax על $(a,b)$: $-1+1=0<1$. משפר: $d[b]=0$, $p[b]=a$.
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
  step : Relax על $(b,a)$: $0-2=-2<-1$. משפר: $d[a]=-2$, $p[a]=b$.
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
  step : Relax על $(a,b)$: $-2+1=-1<0$. משפר: $d[b]=-1$, $p[b]=a$.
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
  step : כל סיבוב במעגל משפר את $a$ ואת $b$ בעוד $1$, ותמיד נשארת עליו קשת משפרת.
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
