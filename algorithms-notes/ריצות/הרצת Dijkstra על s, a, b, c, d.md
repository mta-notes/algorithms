```sketchbit
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, וכולם בתור.
    graph
      s -> a : 10
      s -> c : 5
      c -> b : 9
      c -> d : 2
      c -> a : 3
      a -> b : 1
      a -> c : 2
      d -> b : 3
      b -> d : 2
      ring s color orange
      layout grid
        .  a  .  b
        s  .  .  .
        .  c  .  d
    matrix
      $0$ $\infty$ $\infty$ $\infty$ $\infty$
      - - - - -
      cols [s, a, b, c, d]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
    queue
      [s:0, a:∞, b:∞, c:∞, d:∞]
      title : תור הקדימויות Q
  step : $s$ יוצא מהתור, עם $d[s]=0$.
    matrix
      remove highlight (0,0)
      remove highlight (1,0)
    queue
      dequeue
  step : Relax על $(s,a)$:\n $0+10=10<\infty$\nמשפר: $d[a]=10$, $p[a]=s$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : 10
      s -> c : 5
      c -> b : 9
      c -> d : 2
      c -> a : 3
      a -> b : 1
      a -> c : 2
      d -> b : 3
      b -> d : 2
      style s -> a bold color green text-color green
      ring s color orange
      layout grid
        .  a  .  b
        s  .  .  .
        .  c  .  d
    matrix
      $0$ $10$ $\infty$ $\infty$ $\infty$
      - s - - -
      cols [s, a, b, c, d]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
    queue
      [a:10, b:∞, c:∞, d:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,c)$:\n $0+5=5<\infty$\nמשפר: $d[c]=5$, $p[c]=s$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : 10
      s -> c : 5
      c -> b : 9
      c -> d : 2
      c -> a : 3
      a -> b : 1
      a -> c : 2
      d -> b : 3
      b -> d : 2
      style s -> a, s -> c bold color green text-color green
      ring s color orange
      layout grid
        .  a  .  b
        s  .  .  .
        .  c  .  d
    matrix
      $0$ $10$ $\infty$ $5$ $\infty$
      - s - s -
      cols [s, a, b, c, d]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
    queue
      [c:5, a:10, b:∞, d:∞]
      title : תור הקדימויות Q
  step : $c$ יוצא מהתור, עם $d[c]=5$.
    graph
      remove ring s
      style s color neutral-500
      ring c color orange
    matrix
      remove highlight (0,3)
      remove highlight (1,3)
    queue
      dequeue
  step : Relax על $(c,b)$:\n $5+9=14<\infty$\nמשפר: $d[b]=14$, $p[b]=c$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : 10
      s -> c : 5
      c -> b : 9
      c -> d : 2
      c -> a : 3
      a -> b : 1
      a -> c : 2
      d -> b : 3
      b -> d : 2
      style s -> a, c -> b, s -> c bold color green text-color green
      style s color neutral-500
      ring c color orange
      layout grid
        .  a  .  b
        s  .  .  .
        .  c  .  d
    matrix
      $0$ $10$ $14$ $5$ $\infty$
      - s c s -
      cols [s, a, b, c, d]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [a:10, b:14, d:∞]
      title : תור הקדימויות Q
  step : Relax על $(c,d)$:\n $5+2=7<\infty$\nמשפר: $d[d]=7$, $p[d]=c$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : 10
      s -> c : 5
      c -> b : 9
      c -> d : 2
      c -> a : 3
      a -> b : 1
      a -> c : 2
      d -> b : 3
      b -> d : 2
      style s -> a, c -> b, s -> c, c -> d bold color green text-color green
      style s color neutral-500
      ring c color orange
      layout grid
        .  a  .  b
        s  .  .  .
        .  c  .  d
    matrix
      $0$ $10$ $14$ $5$ $7$
      - s c s c
      cols [s, a, b, c, d]
      rows [d, p]
      headers plain
      highlight (0,4) color orange
      highlight (1,4) color orange
    queue
      [d:7, a:10, b:14]
      title : תור הקדימויות Q
  step : Relax על $(c,a)$:\n $5+3=8<10$\nמשפר: $d[a]=8$, $p[a]=c$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : 10
      s -> c : 5
      c -> b : 9
      c -> d : 2
      c -> a : 3
      a -> b : 1
      a -> c : 2
      d -> b : 3
      b -> d : 2
      style c -> a, c -> b, s -> c, c -> d bold color green text-color green
      style s color neutral-500
      ring c color orange
      layout grid
        .  a  .  b
        s  .  .  .
        .  c  .  d
    matrix
      $0$ $8$ $14$ $5$ $7$
      - c c s c
      cols [s, a, b, c, d]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
    queue
      [d:7, a:8, b:14]
      title : תור הקדימויות Q
  step : $d$ יוצא מהתור, עם $d[d]=7$.
    graph
      remove ring c
      style c color neutral-500
      ring d color orange
    matrix
      remove highlight (0,1)
      remove highlight (1,1)
    queue
      dequeue
  step : Relax על $(d,b)$:\n $7+3=10<14$\nמשפר: $d[b]=10$, $p[b]=d$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : 10
      s -> c : 5
      c -> b : 9
      c -> d : 2
      c -> a : 3
      a -> b : 1
      a -> c : 2
      d -> b : 3
      b -> d : 2
      style c -> a, d -> b, s -> c, c -> d bold color green text-color green
      style s, c color neutral-500
      ring d color orange
      layout grid
        .  a  .  b
        s  .  .  .
        .  c  .  d
    matrix
      $0$ $8$ $10$ $5$ $7$
      - c d s c
      cols [s, a, b, c, d]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [a:8, b:10]
      title : תור הקדימויות Q
  step : $a$ יוצא מהתור, עם $d[a]=8$.
    graph
      remove ring d
      style d color neutral-500
      ring a color orange
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
    queue
      dequeue
  step : Relax על $(a,b)$:\n $8+1=9<10$\nמשפר: $d[b]=9$, $p[b]=a$.
    graph
      s -> a : 10
      s -> c : 5
      c -> b : 9
      c -> d : 2
      c -> a : 3
      a -> b : 1
      a -> c : 2
      d -> b : 3
      b -> d : 2
      layout grid
        .  a  .  b
        s  .  .  .
        .  c  .  d
      remove style c -> a, d -> b, s -> c, c -> d
      style c -> a, a -> b, s -> c, c -> d bold color green text-color green
    matrix
      $0$ $8$ $9$ $5$ $7$
      - c a s c
      cols [s, a, b, c, d]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [b:9]
  step : Relax על $(a,c)$:\n $8+2=10\ge 5$\nלא משפר.
    graph
      style a -> c dashed color red text-color red
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
  step : $b$ יוצא מהתור, עם $d[b]=9$.
    graph
      remove style a -> c
      remove ring a
      style a color neutral-500
      ring b color orange
    queue
      dequeue
  step : Relax על $(b,d)$:\n $9+2=11\ge 7$\nלא משפר.
    graph
      style b -> d dashed color red text-color red
  step : התור ריק, וכולם מסודרים. בירוק עץ המסלולים הקלים ביותר.
    graph
      remove style b -> d
      remove style s, c, d, a
      remove ring b
      style s, a, b, c, d color green
```
