```sketchbit
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, וכולם בתור.
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      ring s color orange
      layout grid
        s  .  x  .  .
        .  .  .  .  .
        .  .  w  .  t
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, x, w, t]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
    queue
      [s:0, x:∞, w:∞, t:∞]
      title : תור הקדימויות Q
  step : $s$ יוצא מהתור, עם $d[s]=0$.
    matrix
      remove highlight (0,0)
      remove highlight (1,0)
    queue
      dequeue
  step : Relax על $(s,x)$:\n $0+2=2<\infty$\nמשפר: $d[x]=2$, $p[x]=s$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x bold color green text-color green
      ring s color orange
      layout grid
        s  .  x  .  .
        .  .  .  .  .
        .  .  w  .  t
    matrix
      $0$ $2$ $\infty$ $\infty$
      - s - -
      cols [s, x, w, t]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
    queue
      [x:2, w:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,w)$:\n $0+1=1<\infty$\nמשפר: $d[w]=1$, $p[w]=s$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x, s -> w bold color green text-color green
      ring s color orange
      layout grid
        s  .  x  .  .
        .  .  .  .  .
        .  .  w  .  t
    matrix
      $0$ $2$ $1$ $\infty$
      - s s -
      cols [s, x, w, t]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [w:1, x:2, t:∞]
      title : תור הקדימויות Q
  step : $w$ יוצא מהתור, עם $d[w]=1$. אבל:\n $\delta(s,w)=2-2=0$\nוהוא עוד לא מסודר.
    graph
      remove ring s
      style s color neutral-500
      ring w color orange
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
    queue
      dequeue
  step : Relax על $(w,t)$:\n $1+2=3<\infty$\nמשפר: $d[t]=3$, $p[t]=w$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x, s -> w, w -> t bold color green text-color green
      style s color neutral-500
      ring w color orange
      layout grid
        s  .  x  .  .
        .  .  .  .  .
        .  .  w  .  t
    matrix
      $0$ $2$ $1$ $3$
      - s s w
      cols [s, x, w, t]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
    queue
      [x:2, t:3]
      title : תור הקדימויות Q
  step : $x$ יוצא מהתור, עם $d[x]=2$.
    graph
      remove ring w
      style w color neutral-500
      ring x color orange
    matrix
      remove highlight (0,3)
      remove highlight (1,3)
    queue
      dequeue
  step : Relax על $(x,w)$:\n $2-2=0<1$\nמשפר: $d[w]=0$, $p[w]=x$. אבל $w$ כבר יצא, ולא יעשה שוב Relax על $(w,t)$.
    graph
      remove style s -> x, s -> w, w -> t
      style s -> x, x -> w, w -> t bold color green text-color green
    matrix
      (d,w) = $0$
      (p,w) = x
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : $t$ יוצא מהתור, עם $d[t]=3$.
    graph
      remove ring x
      style x color neutral-500
      ring t color orange
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
    queue
      dequeue
  step : $d[t]=3$, אבל המסלול $s, x, w, t$ שוקל:\n $2-2+2=2$
    graph
      remove style s, w, x
      remove ring t
      style t color red
```
