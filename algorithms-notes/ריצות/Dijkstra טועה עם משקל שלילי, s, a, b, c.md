```sketcode
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, וכולם בתור.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      ring s color orange
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
    queue
      [s:0, a:∞, b:∞, c:∞]
      title : תור הקדימויות Q
  step : $s$ יוצא מהתור, עם $d[s]=0$.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      ring s color orange
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
    queue
      [a:∞, b:∞, c:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,a)$: $0+2=2<\infty$. משפר: $d[a]=2$, $p[a]=s$.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a bold color green
      ring s color orange
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $2$ $\infty$ $\infty$
      - s - -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
    queue
      [a:2, b:∞, c:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,b)$: $0+1=1<\infty$. משפר: $d[b]=1$, $p[b]=s$.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a, s -> b bold color green
      ring s color orange
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $2$ $1$ $\infty$
      - s s -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [b:1, a:2, c:∞]
      title : תור הקדימויות Q
  step : $b$ יוצא מהתור, עם $d[b]=1$. אבל הוא לא מסודר: $\delta(s,b)=2-3=-1$.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a, s -> b bold color green
      style s color neutral-500
      ring b color orange
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $2$ $1$ $\infty$
      - s s -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
    queue
      [a:2, c:∞]
      title : תור הקדימויות Q
  step : Relax על $(b,c)$: $1+1=2<\infty$. משפר: $d[c]=2$, $p[c]=b$. ה־Relax הזה הקדים את זמנו.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a, s -> b, b -> c bold color green
      style s color neutral-500
      ring b color orange
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $2$ $1$ $2$
      - s s b
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
    queue
      [a:2, c:2]
      title : תור הקדימויות Q
  step : $c$ יוצא מהתור, עם $d[c]=2$.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a, s -> b, b -> c bold color green
      style s, b color neutral-500
      ring c color orange
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $2$ $1$ $2$
      - s s b
      cols [s, a, b, c]
      rows [d, p]
      headers plain
    queue
      [a:2]
      title : תור הקדימויות Q
  step : $a$ יוצא מהתור, עם $d[a]=2$.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a, s -> b, b -> c bold color green
      style s, b, c color neutral-500
      ring a color orange
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $2$ $1$ $2$
      - s s b
      cols [s, a, b, c]
      rows [d, p]
      headers plain
    queue
      []
      title : תור הקדימויות Q
  step : Relax על $(a,b)$: $2-3=-1<1$. משפר: $d[b]=-1$, $p[b]=a$. $b$ כבר יצא, ול־$c$ זה לא יגיע.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a, a -> b, b -> c bold color green
      style s, b, c color neutral-500
      ring a color orange
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $2$ $-1$ $2$
      - s a b
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      []
      title : תור הקדימויות Q
  step : $d[c]=2$, אבל המסלול $s, a, b, c$ שוקל $2-3+1=0$.
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a, a -> b, b -> c bold color green
      style c color red
      layout grid
        .  a  .
        s  .  c
        .  b  .
    matrix
      $0$ $2$ $-1$ $2$
      - s a b
      cols [s, a, b, c]
      rows [d, p]
      headers plain
    queue
      []
      title : תור הקדימויות Q
```
