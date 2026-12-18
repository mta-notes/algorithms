```sketcode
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
    queue
      [a:∞, b:∞, c:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,a)$:\n $d[a]={\color{#00c65a}\sqrt{2}}$\nבערך ${\color{#00c65a}1.41}$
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
      style s -> a bold color green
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
  step : Relax על $(s,c)$:\n $d[c]={\color{#00c65a}\sqrt{2}}$\nבערך ${\color{#00c65a}1.41}$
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
      style s -> a, s -> c bold color green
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
      style s -> a, s -> c bold color green
      style s color neutral-500
      ring a color orange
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
    queue
      [c:1.41, b:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : $c$ יוצא מהתור.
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
      style s -> a, s -> c bold color green
      style s, a color neutral-500
      ring c color orange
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
    queue
      [b:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(c,b)$:\n $d[b]={\color{#00c65a}\sqrt{2}}+{\color{#00c65a}1}$\nבערך ${\color{#00c65a}2.41}$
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
      style s -> a, c -> b, s -> c bold color green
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
  step : Relax על $(c,t)$:\n $d[t]={\color{#00c65a}\sqrt{2}}+{\color{#00c65a}1}$\nבערך ${\color{#00c65a}2.41}$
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
      style s -> a, c -> b, s -> c, c -> t bold color green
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
  step : Relax על $(c,x)$:\n $d[x]={\color{#00c65a}\sqrt{2}}+{\color{#00c65a}2}$\nבערך ${\color{#00c65a}3.41}$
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
      style s -> a, c -> b, s -> c, c -> x, c -> t bold color green
      style s, a color neutral-500
      ring c color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\sqrt{2}+2$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
      highlight (0,4) color orange
    queue
      [b:2.41, t:2.41, x:3.41, y:∞]
      title : תור הקדימויות Q
  step : גם ל־$b$ ול־$t$ אותו $d$, ויכול להיות ש־$b$ ייצא קודם. עוד צעד מבוזבז.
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
      style s -> a, c -> b, s -> c, c -> x, c -> t bold color green
      style s, a, c color neutral-500
      ring b color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\sqrt{2}+2$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
    queue
      [t:2.41, x:3.41, y:∞]
      title : תור הקדימויות Q
  step : Relax על $(b,a)$ לא משפר.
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
      style s -> a, c -> b, s -> c, c -> x, c -> t bold color green
      style b -> a dashed color red
      style s, a, c color neutral-500
      ring b color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\sqrt{2}+2$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
    queue
      [t:2.41, x:3.41, y:∞]
      title : תור הקדימויות Q
  step : ורק עכשיו $t$ יוצא מהתור. עוצרים.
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
      style s -> a, c -> b, s -> c, c -> x, c -> t bold color green
      style s, a, c, b color neutral-500
      ring t color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\sqrt{2}+2$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
    queue
      [x:3.41, y:∞]
      title : תור הקדימויות Q
  step : אותה תשובה:\n ${\color{#00c65a}\sqrt{2}}+{\color{#00c65a}1}$\nאבל עד 5 קודקודים יצאו מהתור, ולא 3.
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
      style s -> a, c -> b, s -> c, c -> x, c -> t bold color green
      style t, c, s color green
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\sqrt{2}+2$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [d]
      headers plain
    queue
      [x:3.41, y:∞]
      title : תור הקדימויות Q
```
