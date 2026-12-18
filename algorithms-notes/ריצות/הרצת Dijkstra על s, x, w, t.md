```sketcode
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, וכולם בתור.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      ring s color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, x, t, w]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
    queue
      [s:0, x:∞, t:∞, w:∞]
      title : תור הקדימויות Q
  step : $s$ יוצא מהתור, עם $d[s]=0$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      ring s color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, x, t, w]
      rows [d, p]
      headers plain
    queue
      [x:∞, t:∞, w:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,x)$:\n $0+{\color{#00c65a}4}={\color{#00c65a}4}<\infty$\nמשפר: $d[x]=4$, $p[x]=s$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x bold color green
      ring s color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $\infty$ $\infty$
      - s - -
      cols [s, x, t, w]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
    queue
      [x:4, t:∞, w:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,w)$:\n $0+{\color{#00c65a}8}={\color{#00c65a}8}<\infty$\nמשפר: $d[w]=8$, $p[w]=s$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, s -> w bold color green
      ring s color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $\infty$ $8$
      - s - s
      cols [s, x, t, w]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
    queue
      [x:4, w:8, t:∞]
      title : תור הקדימויות Q
  step : $x$ יוצא מהתור, עם $d[x]=4$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, s -> w bold color green
      style s color neutral-500
      ring x color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $\infty$ $8$
      - s - s
      cols [s, x, t, w]
      rows [d, p]
      headers plain
    queue
      [w:8, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(x,s)$:\n $4+{\color{#fb2c36}2}={\color{#fb2c36}6}\ge 0$\nלא משפר.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, s -> w bold color green
      style x -> s dashed color red
      style s color neutral-500
      ring x color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $\infty$ $8$
      - s - s
      cols [s, x, t, w]
      rows [d, p]
      headers plain
    queue
      [w:8, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(x,t)$:\n $4+{\color{#00c65a}20}={\color{#00c65a}24}<\infty$\nמשפר: $d[t]=24$, $p[t]=x$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, x -> t, s -> w bold color green
      style s color neutral-500
      ring x color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $24$ $8$
      - s x s
      cols [s, x, t, w]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [w:8, t:24]
      title : תור הקדימויות Q
  step : $w$ יוצא מהתור, עם $d[w]=8$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, x -> t, s -> w bold color green
      style s, x color neutral-500
      ring w color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $24$ $8$
      - s x s
      cols [s, x, t, w]
      rows [d, p]
      headers plain
    queue
      [t:24]
      title : תור הקדימויות Q
  step : Relax על $(w,t)$:\n $8+{\color{#00c65a}7}={\color{#00c65a}15}<24$\nמשפר: $d[t]=15$, $p[t]=w$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, w -> t, s -> w bold color green
      style s, x color neutral-500
      ring w color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $15$ $8$
      - s w s
      cols [s, x, t, w]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [t:15]
      title : תור הקדימויות Q
  step : $t$ יוצא מהתור, עם $d[t]=15$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, w -> t, s -> w bold color green
      style s, x, w color neutral-500
      ring t color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $15$ $8$
      - s w s
      cols [s, x, t, w]
      rows [d, p]
      headers plain
    queue
      []
      title : תור הקדימויות Q
  step : Relax על $(t,x)$:\n $15+{\color{#fb2c36}3}={\color{#fb2c36}18}\ge 4$\nלא משפר.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, w -> t, s -> w bold color green
      style t -> x dashed color red
      style s, x, w color neutral-500
      ring t color orange
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $15$ $8$
      - s w s
      cols [s, x, t, w]
      rows [d, p]
      headers plain
    queue
      []
      title : תור הקדימויות Q
  step : התור ריק. $\delta(s,t)=15$, דרך $w$, ולא דרך $x$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, w -> t, s -> w bold color green
      style s, x, t, w color green
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
    matrix
      $0$ $4$ $15$ $8$
      - s w s
      cols [s, x, t, w]
      rows [d, p]
      headers plain
    queue
      []
      title : תור הקדימויות Q
```
