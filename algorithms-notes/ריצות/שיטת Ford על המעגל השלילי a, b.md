```sketchbit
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
  step : Relax על $(s,a)$:\n $0+0=0<\infty$\nמשפר: $d[a]=0$, $p[a]=s$.
    graph
      style s -> a bold color green text-color green
    matrix
      (d,a) = $0$
      (p,a) = s
      remove highlight (0,0)
      remove highlight (1,0)
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\n $0+1=1<\infty$\nמשפר: $d[b]=1$, $p[b]=a$.
    graph
      style a -> b bold color green text-color green
    matrix
      (d,b) = $1$
      (p,b) = a
      remove highlight (0,1)
      remove highlight (1,1)
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,a)$:\n $1-2=-1<0$\nמשפר: $d[a]=-1$, $p[a]=b$.
    graph
      remove style s -> a, a -> b
      style b -> a, a -> b bold color green text-color green
    matrix
      (d,a) = $-1$
      (p,a) = b
      remove highlight (0,2)
      remove highlight (1,2)
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\n $-1+1=0<1$\nמשפר: $d[b]=0$, $p[b]=a$.
    matrix
      (d,b) = $0$
      remove highlight (0,1)
      remove highlight (1,1)
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,a)$:\n $0-2=-2<-1$\nמשפר: $d[a]=-2$, $p[a]=b$.
    matrix
      (d,a) = $-2$
      remove highlight (0,2)
      remove highlight (1,2)
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\n $-2+1=-1<0$\nמשפר: $d[b]=-1$, $p[b]=a$.
    matrix
      (d,b) = $-1$
      remove highlight (0,1)
      remove highlight (1,1)
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : כל סיבוב במעגל משפר את $a$ ואת $b$ בעוד $1$, ותמיד נשארת עליו קשת משפרת.
    graph
      style a, b color red
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
```
