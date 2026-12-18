```sketcode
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
    queue
      [x:∞, w:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,x)$:\n $0+{\color{#00c65a}2}={\color{#00c65a}2}<\infty$\nמשפר: $d[x]=2$, $p[x]=s$.
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x bold color green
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
  step : Relax על $(s,w)$:\n $0+{\color{#00c65a}1}={\color{#00c65a}1}<\infty$\nמשפר: $d[w]=1$, $p[w]=s$.
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x, s -> w bold color green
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
  step : $w$ יוצא מהתור, עם $d[w]=1$. אבל:\n $\delta(s,w)={\color{#00c65a}2}-2=0$\nוהוא עוד לא מסודר.
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x, s -> w bold color green
      style s color neutral-500
      ring w color orange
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
    queue
      [x:2, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(w,t)$:\n $1+{\color{#00c65a}2}={\color{#00c65a}3}<\infty$\nמשפר: $d[t]=3$, $p[t]=w$.
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x, s -> w, w -> t bold color green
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
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x, s -> w, w -> t bold color green
      style s, w color neutral-500
      ring x color orange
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
    queue
      [t:3]
      title : תור הקדימויות Q
  step : Relax על $(x,w)$:\n $2-{\color{#00c65a}2}={\color{#00c65a}0}<1$\nמשפר: $d[w]=0$, $p[w]=x$. אבל $w$ כבר יצא, ולא יעשה שוב Relax על $(w,t)$.
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x, x -> w, w -> t bold color green
      style s, w color neutral-500
      ring x color orange
      layout grid
        s  .  x  .  .
        .  .  .  .  .
        .  .  w  .  t
    matrix
      $0$ $2$ $0$ $3$
      - s x w
      cols [s, x, w, t]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [t:3]
      title : תור הקדימויות Q
  step : $t$ יוצא מהתור, עם $d[t]=3$.
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x, x -> w, w -> t bold color green
      style s, w, x color neutral-500
      ring t color orange
      layout grid
        s  .  x  .  .
        .  .  .  .  .
        .  .  w  .  t
    matrix
      $0$ $2$ $0$ $3$
      - s x w
      cols [s, x, w, t]
      rows [d, p]
      headers plain
    queue
      []
      title : תור הקדימויות Q
  step : $d[t]={\color{#fb2c36}3}$, אבל המסלול $s, x, w, t$ שוקל:\n ${\color{#00c65a}2}-{\color{#00c65a}2}+{\color{#00c65a}2}={\color{#00c65a}2}$
    graph
      s -> x : 2
      s -> w : 1
      x -> w : -2
      w -> t : 2
      style s -> x, x -> w, w -> t bold color green
      style t color red
      layout grid
        s  .  x  .  .
        .  .  .  .  .
        .  .  w  .  t
    matrix
      $0$ $2$ $0$ $3$
      - s x w
      cols [s, x, w, t]
      rows [d, p]
      headers plain
    queue
      []
      title : תור הקדימויות Q
```
