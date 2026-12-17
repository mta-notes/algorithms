```sketcode
column
  gap 30
  step : $s$ מקבל 0, ונכנס לתור. בינתיים כל השאר אינסוף.
    graph
      b -- s
      a -- b
      c -- b
      d -- b
      d -- e
      c -- e
      e -- a
      f
      route e -- a bend 45
      style s color orange
      ring s color orange
      layout grid
        s  b  d  f
        a  c  e  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,0) color orange
    queue
      [s]
      title : התור Q
      highlight 0 color orange
  step : $s$ יוצא מהתור, מסתכל על השכן שלו, $b$, והמספר עולה מ־0 ל־1: $d[b]=d[s]+1=1$. $b$ נכנס לתור.
    graph
      s -> b
      a -- b
      c -- b
      d -- b
      d -- e
      c -- e
      e -- a
      f
      route e -- a bend 45
      style s, b color orange
      style s -> b bold color green
      ring s color orange
      layout grid
        s  b  d  f
        a  c  e  .
    matrix
      $0$ $\infty$ $1$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,2) color orange
    queue
      [b]
      title : התור Q
      highlight 0 color orange
  step : $b$ יוצא. הוא מסתכל גם על $s$ (זה גרף לא מכוון), אבל $s$ כבר 0, ולכן $b$ לא נוגע בו. את $a$, $c$ ו־$d$, שהם אינסוף, הוא כן לוקח, והמספר עולה מ־1 ל־2: $d[a]=d[c]=d[d]=d[b]+1=2$. שלושתם נכנסים לתור.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      e -- a
      f
      route e -- a bend 45
      style s, b, d, a, c color orange
      style s -> b, b -> a, b -> c, b -> d bold color green
      ring b color orange
      layout grid
        s  b  d  f
        a  c  e  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $\infty$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,0) color red
      highlight (0,1) color orange
      highlight (0,3) color orange
      highlight (0,4) color orange
    queue
      [a, c, d]
      title : התור Q
      highlight 0 color orange
      highlight 1 color orange
      highlight 2 color orange
  step : $a$ יוצא. הוא רואה את $b$, שהוא לא אינסוף, ולא נוגע בו. ואז הוא רואה את $e$, והמספר עולה מ־2 ל־3: $d[e]=d[a]+1=3$. $e$ נכנס לתור.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -> e
      f
      route a -> e bend -45
      style s, b, d, a, c, e color orange
      style s -> b, b -> a, b -> c, b -> d, a -> e bold color green
      ring a color orange
      layout grid
        s  b  d  f
        a  c  e  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,2) color red
      highlight (0,5) color orange
    queue
      [c, d, e]
      title : התור Q
      highlight 2 color orange
  step : $c$ יוצא. הוא מסתכל גם על $b$ וגם על $e$, אבל שניהם לא אינסוף כי כבר ביקרו בהם, ולכן $c$ לא יעשה להם כלום.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -> e
      f
      route a -> e bend -45
      style s, b, d, a, c, e color orange
      style s -> b, b -> a, b -> c, b -> d, a -> e bold color green
      style c -- e dashed color red
      ring c color orange
      layout grid
        s  b  d  f
        a  c  e  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,2) color red
      highlight (0,5) color red
    queue
      [d, e]
      title : התור Q
  step : $d$ יוצא, ואותו דבר קורה גם לו: הוא מסתכל גם על $b$ וגם על $e$, אבל שניהם כבר לא אינסוף.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -> e
      f
      route a -> e bend -45
      style s, b, d, a, c, e color orange
      style s -> b, b -> a, b -> c, b -> d, a -> e bold color green
      style d -- e dashed color red
      ring d color orange
      layout grid
        s  b  d  f
        a  c  e  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,2) color red
      highlight (0,5) color red
    queue
      [e]
      title : התור Q
  step : $e$ יוצא. הוא מסתכל על $c$ , על $d$ ועל $a$, אבל אין לו שכנים שהם אינסוף. התור ריק, והאלגוריתם מסתיים.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -> e
      f
      route a -> e bend -45
      style s, b, d, a, c, e color orange
      style s -> b, b -> a, b -> c, b -> d, a -> e bold color green
      ring e color orange
      layout grid
        s  b  d  f
        a  c  e  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,1) color red
      highlight (0,3) color red
      highlight (0,4) color red
    queue
      []
      title : התור Q
  step : ומה עם $f$? אין לו אף צלע, אף אחד לא מגיע אליו, ו־$d[f]$ נשאר אינסוף.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -> e
      f
      route a -> e bend -45
      style s, b, d, a, c, e color orange
      style s -> b, b -> a, b -> c, b -> d, a -> e bold color green
      style f opaque color red
      layout grid
        s  b  d  f
        a  c  e  .
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,6) color red
    queue
      []
      title : התור Q
```
