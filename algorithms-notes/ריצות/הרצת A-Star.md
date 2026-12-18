```sketcode
column
  gap 30
  step : האתחול: $d[s]=0$, וגם:\n $q[s]=0+h(s)=\sqrt{5}$\nכל השאר אינסוף.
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
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      $\sqrt{5}$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
      highlight (1,0) color orange
      highlight (2,0) color orange
    queue
      [s:2.24, a:∞, b:∞, c:∞, x:∞, y:∞, t:∞]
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
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      $\sqrt{5}$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
    queue
      [a:∞, b:∞, c:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,a)$: $d[a]={\color{#00c65a}\sqrt{2}}$, ולכן:\n $q[a]=d[a]+h(a)=\sqrt{2}+3\approx 4.41$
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
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\sqrt{2}$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      $\sqrt{5}$ $\sqrt{2}+3$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
      highlight (1,1) color orange
      highlight (2,1) color orange
    queue
      [a:4.41, b:∞, c:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(s,c)$: $d[c]={\color{#00c65a}\sqrt{2}}$, ולכן:\n $q[c]=d[c]+h(c)=\sqrt{2}+1\approx 2.41$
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
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\sqrt{2}$ $\infty$ $\sqrt{2}$ $\infty$ $\infty$ $\infty$
      $\sqrt{5}$ $\sqrt{2}+3$ $\infty$ $\sqrt{2}+1$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
      highlight (1,3) color orange
      highlight (2,3) color orange
    queue
      [c:2.41, a:4.41, b:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : ל־$c$ יש $q$ מינימלי, והוא יוצא. $a$ קרוב בדיוק באותה מידה ל־$s$, אבל הוא בכיוון ההפוך.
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
      ring c color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\sqrt{2}$ $\infty$ $\sqrt{2}$ $\infty$ $\infty$ $\infty$
      $\sqrt{5}$ $\sqrt{2}+3$ $\infty$ $\sqrt{2}+1$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
    queue
      [a:4.41, b:∞, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(c,b)$: $d[b]={\color{#00c65a}\sqrt{2}}+{\color{#00c65a}1}$, ולכן:\n $q[b]=d[b]+h(b)=\sqrt{2}+3\approx 4.41$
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
      style s color neutral-500
      ring c color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\infty$ $\infty$ $\infty$
      $\sqrt{5}$ $\sqrt{2}+3$ $\sqrt{2}+3$ $\sqrt{2}+1$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
      highlight (1,2) color orange
      highlight (2,2) color orange
    queue
      [a:4.41, b:4.41, x:∞, y:∞, t:∞]
      title : תור הקדימויות Q
  step : Relax על $(c,t)$: $d[t]={\color{#00c65a}\sqrt{2}}+{\color{#00c65a}1}$, ולכן:\n $q[t]=d[t]+h(t)=\sqrt{2}+1\approx 2.41$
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
      style s color neutral-500
      ring c color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\infty$ $\infty$ $\sqrt{2}+1$
      $\sqrt{5}$ $\sqrt{2}+3$ $\sqrt{2}+3$ $\sqrt{2}+1$ $\infty$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
      highlight (1,6) color orange
      highlight (2,6) color orange
    queue
      [t:2.41, a:4.41, b:4.41, x:∞, y:∞]
      title : תור הקדימויות Q
  step : Relax על $(c,x)$: $d[x]={\color{#00c65a}\sqrt{2}}+{\color{#00c65a}2}$, ולכן:\n $q[x]=d[x]+h(x)=\sqrt{2}+2+\sqrt{5}\approx 5.65$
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
      style s color neutral-500
      ring c color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\sqrt{2}+2$ $\infty$ $\sqrt{2}+1$
      $\sqrt{5}$ $\sqrt{2}+3$ $\sqrt{2}+3$ $\sqrt{2}+1$ $\sqrt{2}+2+\sqrt{5}$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
      highlight (1,4) color orange
      highlight (2,4) color orange
    queue
      [t:2.41, a:4.41, b:4.41, x:5.65, y:∞]
      title : תור הקדימויות Q
  step : $t$ יוצא מהתור, עם $q[t]=\sqrt{2}+1$. עוצרים.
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
      style s, c color neutral-500
      ring t color orange
      layout grid
        a  b  c  .  t
        .  .  .  .  .
        .  s  .  .  .
        .  .  .  .  .
        .  .  x  .  y
    matrix
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\sqrt{2}+2$ $\infty$ $\sqrt{2}+1$
      $\sqrt{5}$ $\sqrt{2}+3$ $\sqrt{2}+3$ $\sqrt{2}+1$ $\sqrt{2}+2+\sqrt{5}$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
    queue
      [a:4.41, b:4.41, x:5.65, y:∞]
      title : תור הקדימויות Q
  step : $\delta(s,t)={\color{#00c65a}\sqrt{2}}+{\color{#00c65a}1}$\n$a$, $b$, $x$ ו־$y$ לא יצאו מהתור בכלל.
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
      $\sqrt{5}$ $3$ $2$ $1$ $\sqrt{5}$ $2$ $0$
      $0$ $\sqrt{2}$ $\sqrt{2}+1$ $\sqrt{2}$ $\sqrt{2}+2$ $\infty$ $\sqrt{2}+1$
      $\sqrt{5}$ $\sqrt{2}+3$ $\sqrt{2}+3$ $\sqrt{2}+1$ $\sqrt{2}+2+\sqrt{5}$ $\infty$ $\sqrt{2}+1$
      cols [s, a, b, c, x, y, t]
      rows [h, d, q]
      headers plain
    queue
      [a:4.41, b:4.41, x:5.65, y:∞]
      title : תור הקדימויות Q
```
