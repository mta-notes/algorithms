```sketchbit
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
      highlight touched color orange
  step : רמה 0: Relax על $(s,a)$:\n $0+5=5<\infty$\nמשפר: $d[a]=5$, $p[a]=s$. אבל $a$ עוד לא מסודר.
    graph
      style s -> a bold color green text-color green
    matrix
      (d,a) = $5$
      (p,a) = s
      remove highlight (0,0)
      remove highlight (1,0)
  step : רמה 0: Relax על $(s,b)$:\n $0+1=1<\infty$\nמשפר: $d[b]=1$, $p[b]=s$.
    graph
      style s -> b bold color green text-color green
    matrix
      (d,b) = $1$
      (p,b) = s
  step : רמה 1: Relax על $(a,v)$:\n $5+7=12<\infty$\nמשפר: $d[v]=12$, $p[v]=a$. הקדים את זמנו.
    graph
      remove ring s
      style a -> v bold color green text-color green
      ring a color orange
    matrix
      (d,v) = $12$
      (p,v) = a
  step : רמה 1: Relax על $(b,a)$:\n $1+2=3<5$\nמשפר: $d[a]=3$, $p[a]=b$. עכשיו $a$ מסודר, אבל מאוחר מדי.
    graph
      remove style s -> a, s -> b, a -> v
      remove ring a
      style b -> a, s -> b, a -> v bold color green text-color green
      ring b color orange
    matrix
      (d,a) = $3$
      (p,a) = b
  step : נגמרו הקשתות. $d[v]=12$, אבל המסלול $s, b, a, v$ שוקל:\n $1+2+7=10$
    graph
      remove ring b
      style v color red
```
