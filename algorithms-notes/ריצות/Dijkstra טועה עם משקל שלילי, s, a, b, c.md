```sketchbit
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
    matrix
      remove highlight (0,0)
      remove highlight (1,0)
    queue
      dequeue
  step : Relax על $(s,a)$:\n $0+2=2<\infty$\nמשפר: $d[a]=2$, $p[a]=s$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a bold color green text-color green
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
  step : Relax על $(s,b)$:\n $0+1=1<\infty$\nמשפר: $d[b]=1$, $p[b]=s$.
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a, s -> b bold color green text-color green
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
  step : $b$ יוצא מהתור, עם $d[b]=1$. אבל הוא לא מסודר:\n $\delta(s,b)=2-3=-1$
    graph
      remove ring s
      style s color neutral-500
      ring b color orange
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
    queue
      dequeue
  step : Relax על $(b,c)$:\n $1+1=2<\infty$\nמשפר: $d[c]=2$, $p[c]=b$. ה־Relax הזה הקדים את זמנו.
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : 2
      s -> b : 1
      a -> b : -3
      b -> c : 1
      style s -> a, s -> b, b -> c bold color green text-color green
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
      layout grid
        .  a  .
        s  .  c
        .  b  .
      remove ring b
      style b color neutral-500
      ring c color orange
    matrix
      $0$ $2$ $1$ $2$
      - s s b
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      remove highlight (0,3)
      remove highlight (1,3)
    queue
      [a:2]
  step : $a$ יוצא מהתור, עם $d[a]=2$.
    graph
      remove ring c
      style c color neutral-500
      ring a color orange
    queue
      dequeue
  step : Relax על $(a,b)$:\n $2-3=-1<1$\nמשפר: $d[b]=-1$, $p[b]=a$. $b$ כבר יצא, ול־$c$ זה לא יגיע.
    graph
      remove style s -> a, s -> b, b -> c
      style s -> a, a -> b, b -> c bold color green text-color green
    matrix
      (d,b) = $-1$
      (p,b) = a
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : $d[c]=2$, אבל המסלול $s, a, b, c$ שוקל:\n $2-3+1=0$
    graph
      remove style s, b, c
      remove ring a
      style c color red
    matrix
      remove highlight (0,2)
      remove highlight (1,2)
```
