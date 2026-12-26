```sketchbit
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
    matrix
      remove highlight (0,0)
      remove highlight (1,0)
    queue
      dequeue
  step : Relax על $(s,x)$:\n $0+4=4<\infty$\nמשפר: $d[x]=4$, $p[x]=s$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x bold color green text-color green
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
  step : Relax על $(s,w)$:\n $0+8=8<\infty$\nמשפר: $d[w]=8$, $p[w]=s$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, s -> w bold color green text-color green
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
      remove ring s
      style s color neutral-500
      ring x color orange
    matrix
      remove highlight (0,3)
      remove highlight (1,3)
    queue
      dequeue
  step : Relax על $(x,s)$:\n $4+2=6\ge 0$\nלא משפר.
    graph
      style x -> s dashed color red text-color red
  step : Relax על $(x,t)$:\n $4+20=24<\infty$\nמשפר: $d[t]=24$, $p[t]=x$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      style s -> x, x -> t, s -> w bold color green text-color green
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
      remove ring x
      style x color neutral-500
      ring w color orange
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
    queue
      dequeue
  step : Relax על $(w,t)$:\n $8+7=15<24$\nמשפר: $d[t]=15$, $p[t]=w$.
    graph
      s -> x : 4
      s -> w : 8
      x -> s : 2
      x -> t : 20
      w -> t : 7
      t -> x : 3
      layout grid
        s  .  x  .  t
        .  .  .  .  .
        .  .  w  .  .
      remove style s -> x, x -> t, s -> w
      style s -> x, w -> t, s -> w bold color green text-color green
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
  step : $t$ יוצא מהתור, עם $d[t]=15$.
    graph
      remove ring w
      style w color neutral-500
      ring t color orange
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
    queue
      dequeue
  step : Relax על $(t,x)$:\n $15+3=18\ge 4$\nלא משפר.
    graph
      style t -> x dashed color red text-color red
  step : התור ריק. $\delta(s,t)=15$, דרך $w$, ולא דרך $x$.
    graph
      remove style t -> x
      remove style s, x, w
      remove ring t
      style s, x, t, w color green
```
