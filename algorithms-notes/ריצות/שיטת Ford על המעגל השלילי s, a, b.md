```sketcode
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, ואין הורים.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $\infty$ $\infty$
      - - -
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(a,b)$ ועל $(b,s)$ לא עושים כלום: אינסוף לא משפר אינסוף.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      style a -> b, b -> s dashed color red text-color red
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $\infty$ $\infty$
      - - -
      cols [s, a, b]
      rows [d, p]
      headers plain
  step : Relax על $(s,a)$:\n $0+1=1<\infty$\nמשפר: $d[a]=1$, $p[a]=s$.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      style s -> a bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $1$ $\infty$
      - s -
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\n $1+2=3<\infty$\nמשפר: $d[b]=3$, $p[b]=a$.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      style s -> a, a -> b bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $1$ $3$
      - s a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,s)$:\n $3-10=-7<0$\nמשפר: $d[s]=-7$, $p[s]=b$. אפילו $s$ השתפר!
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      style b -> s, s -> a, a -> b bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $-7$ $1$ $3$
      b s a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(s,a)$:\n $-7+1=-6<1$\nמשפר: $d[a]=-6$, $p[a]=s$.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      style b -> s, s -> a, a -> b bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $-7$ $-6$ $3$
      b s a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\n $-6+2=-4<3$\nמשפר: $d[b]=-4$, $p[b]=a$.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      style b -> s, s -> a, a -> b bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $-7$ $-6$ $-4$
      b s a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,s)$:\n $-4-10=-14<-7$\nמשפר: $d[s]=-14$, $p[s]=b$.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      style b -> s, s -> a, a -> b bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $-14$ $-6$ $-4$
      b s a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(s,a)$:\n $-14+1=-13<-6$\nמשפר: $d[a]=-13$, $p[a]=s$.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      style b -> s, s -> a, a -> b bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $-14$ $-13$ $-4$
      b s a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : וכך הלאה: כל סיבוב מוריד את כולם בעוד $7$, והשיטה לא עוצרת לעולם.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      style b -> s, s -> a, a -> b bold color green text-color green
      style s, a, b color red
      layout grid
        .  a  .
        s  .  b
    matrix
      $-14$ $-13$ $-4$
      b s a
      cols [s, a, b]
      rows [d, p]
      headers plain
```
