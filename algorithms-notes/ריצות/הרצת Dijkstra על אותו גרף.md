```sketchbit
column
  gap 30
  step : אותו גרף, עם Dijkstra: התור מסודר לפי $d$ בלבד.
    graph
      s -> a : $\sqrt{2}$
      s -> c : $\sqrt{2}$
      c -> b : $1$
      b -> a : $1$
      c -> t : $1$
      c -> x : $2$
      x -> y : $1$
      y -> t : $2$
      note s below : $(0,0)$
      note a above : $(-1,1)$
      note b above : $(0,1)$
      note c above : $(1,1)$
      note x below : $(1,-1)$
      note y below : $(2,-1)$
      note t above : $(2,1)$
      ring s color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
      highlight (0,0) color orange
    queue
      [s:0, a:∞, b:∞, c:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : $s$ יוצא מהתור.
    matrix
      remove highlight (0,0)
    queue
      dequeue
  step : Relax על $(s,a)$:\n $d[a]=\sqrt{2}$\nבערך $1.41$
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : $\sqrt{2}$
      s -> c : $\sqrt{2}$
      c -> b : $1$
      b -> a : $1$
      c -> t : $1$
      c -> x : $2$
      x -> y : $1$
      y -> t : $2$
      note s below : $(0,0)$
      note a above : $(-1,1)$
      note b above : $(0,1)$
      note c above : $(1,1)$
      note x below : $(1,-1)$
      note y below : $(2,-1)$
      note t above : $(2,1)$
      style s -> a bold color green text-color green
      ring s color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\sqrt{2}$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
      highlight (0,1) color orange
    queue
      [a:1.41, b:∞, c:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,c)$:\n $d[c]=\sqrt{2}$\nבערך $1.41$
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : $\sqrt{2}$
      s -> c : $\sqrt{2}$
      c -> b : $1$
      b -> a : $1$
      c -> t : $1$
      c -> x : $2$
      x -> y : $1$
      y -> t : $2$
      note s below : $(0,0)$
      note a above : $(-1,1)$
      note b above : $(0,1)$
      note c above : $(1,1)$
      note x below : $(1,-1)$
      note y below : $(2,-1)$
      note t above : $(2,1)$
      style s -> a, s -> c bold color green text-color green
      ring s color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\sqrt{2}$ $\infty$ $\sqrt{2}$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
      highlight (0,3) color orange
    queue
      [a:1.41, c:1.41, b:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : ל־$a$ ול־$c$ אותו $d$. אם $a$ יוצא ראשון, זה צעד מבוזבז: הוא לא מוביל לשום מקום.
    graph
      remove ring s
      style s color neutral-500
      ring a color orange
    matrix
      remove highlight (0,3)
    queue
      dequeue
  step : $c$ יוצא מהתור.
    graph
      remove ring a
      style a color neutral-500
      ring c color orange
    queue
      dequeue
  step : Relax על $(c,b)$:\n $d[b]=\sqrt{2}+1$\nבערך $2.41$
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : $\sqrt{2}$
      s -> c : $\sqrt{2}$
      c -> b : $1$
      b -> a : $1$
      c -> t : $1$
      c -> x : $2$
      x -> y : $1$
      y -> t : $2$
      note s below : $(0,0)$
      note a above : $(-1,1)$
      note b above : $(0,1)$
      note c above : $(1,1)$
      note x below : $(1,-1)$
      note y below : $(2,-1)$
      note t above : $(2,1)$
      style s -> a, c -> b, s -> c bold color green text-color green
      style s, a color neutral-500
      ring c color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
      highlight (0,2) color orange
    queue
      [b:2.41, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(c,t)$:\n $d[t]=\sqrt{2}+1$\nבערך $2.41$
    remove graph
    remove matrix
    remove queue
    graph
      s -> a : $\sqrt{2}$
      s -> c : $\sqrt{2}$
      c -> b : $1$
      b -> a : $1$
      c -> t : $1$
      c -> x : $2$
      x -> y : $1$
      y -> t : $2$
      note s below : $(0,0)$
      note a above : $(-1,1)$
      note b above : $(0,1)$
      note c above : $(1,1)$
      note x below : $(1,-1)$
      note y below : $(2,-1)$
      note t above : $(2,1)$
      style s -> a, c -> b, s -> c, c -> t bold color green text-color green
      style s, a color neutral-500
      ring c color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\infty$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
      highlight (0,6) color orange
    queue
      [b:2.41, t:2.41, x:∞, y:∞]
      title : תור הקדימויות Q
  step : Relax על $(c,x)$:\n $d[x]=\sqrt{2}+2$\nבערך $3.41$
    graph
      s -> a : $\sqrt{2}$
      s -> c : $\sqrt{2}$
      c -> b : $1$
      b -> a : $1$
      c -> t : $1$
      c -> x : $2$
      x -> y : $1$
      y -> t : $2$
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
      style c -> x bold color green text-color green
    matrix
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\sqrt{2}+2$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
      remove highlight (0,6)
      highlight (0,4) color orange
    queue
      [b:2.41, t:2.41, x:3.41, y:∞]
  step : גם ל־$b$ ול־$t$ אותו $d$, ויכול להיות ש־$b$ ייצא קודם. עוד צעד מבוזבז.
    graph
      remove ring c
      style c color neutral-500
      ring b color orange
    matrix
      remove highlight (0,4)
    queue
      dequeue
  step : Relax על $(b,a)$ לא משפר.
    graph
      style b -> a dashed color red text-color red
  step : ורק עכשיו $t$ יוצא מהתור. עוצרים.
    graph
      remove style b -> a
      remove ring b
      style b color neutral-500
      ring t color orange
    queue
      dequeue
  step : אותה תשובה:\n $\sqrt{2}+1$\nאבל עד 5 קודקודים יצאו מהתור, ולא 3.
    graph
      remove style s, a, c, b
      remove ring t
      style t, c, s color green
```
