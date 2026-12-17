```sketcode
column
  gap 30
  step : בהתחלה כל המרחקים אינסוף חוץ מ־$d[s]=0$, אין הורים, ו־$s$ בתור.
    graph
      s -- b
      b -- a
      b -- c
      b -- d
      d -- e
      c -- e
      a -- e
      route a -- e bend -45
      style s color orange
      ring s color orange
      layout grid
        s  b  d
        a  c  e
    matrix
      $0$ $\infty$ $\infty$ $\infty$ $\infty$ $\infty$
      - - - - - -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
    queue
      [s]
      title : התור Q
  step : $s$ יוצא מהתור, ומגלה את $b$: $d[b]=1$, $p[b]=s$.
    graph
      s -> b
      b -- a
      b -- c
      b -- d
      d -- e
      c -- e
      a -- e
      route a -- e bend -45
      style s, b color orange
      style s -> b bold color green
      ring s color orange
      layout grid
        s  b  d
        a  c  e
    matrix
      $0$ $\infty$ $1$ $\infty$ $\infty$ $\infty$
      - - $s$ - - -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
    queue
      [b]
      title : התור Q
  step : $b$ יוצא, ומגלה את $a$, $c$ ו־$d$: כולם במרחק 2, וההורה שלהם הוא $b$.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -- e
      route a -- e bend -45
      style s, a, b, c, d color orange
      style s -> b, b -> a, b -> c, b -> d bold color green
      ring b color orange
      layout grid
        s  b  d
        a  c  e
    matrix
      $0$ $2$ $1$ $2$ $2$ $\infty$
      - $b$ $s$ $b$ $b$ -
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
      highlight (0,3) color orange
      highlight (1,3) color orange
      highlight (0,4) color orange
      highlight (1,4) color orange
    queue
      [a, c, d]
      title : התור Q
  step : $a$ יוצא, ומגלה את $e$: $d[e]=3$, $p[e]=a$.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -> e
      route a -> e bend -45
      style s, a, b, c, d, e color orange
      style s -> b, b -> a, b -> c, b -> d, a -> e bold color green
      ring a color orange
      layout grid
        s  b  d
        a  c  e
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$
      - $b$ $s$ $b$ $b$ $a$
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
      highlight (0,5) color orange
      highlight (1,5) color orange
    queue
      [c, d, e]
      title : התור Q
  step : $c$ יוצא. גם $e$ שכן שלו, אבל $e$ כבר לא אינסוף, ולכן ההורה שלו לא משתנה.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -> e
      route a -> e bend -45
      style s, a, b, c, d, e color orange
      style s -> b, b -> a, b -> c, b -> d, a -> e bold color green
      style c -- e dashed color red
      ring c color orange
      layout grid
        s  b  d
        a  c  e
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$
      - $b$ $s$ $b$ $b$ $a$
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
    queue
      [d, e]
      title : התור Q
  step : $d$ יוצא, ורואה את $e$, שכבר התגלה. שוב אין שינוי.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -> e
      route a -> e bend -45
      style s, a, b, c, d, e color orange
      style s -> b, b -> a, b -> c, b -> d, a -> e bold color green
      style d -- e dashed color red
      ring d color orange
      layout grid
        s  b  d
        a  c  e
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$
      - $b$ $s$ $b$ $b$ $a$
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
    queue
      [e]
      title : התור Q
  step : $e$ יוצא, וכל השכנים שלו כבר התגלו. התור התרוקן, ומסיימים.
    graph
      s -> b
      b -> a
      b -> c
      b -> d
      d -- e
      c -- e
      a -> e
      route a -> e bend -45
      style s, a, b, c, d, e color orange
      style s -> b, b -> a, b -> c, b -> d, a -> e bold color green
      ring e color orange
      layout grid
        s  b  d
        a  c  e
    matrix
      $0$ $2$ $1$ $2$ $2$ $3$
      - $b$ $s$ $b$ $b$ $a$
      cols [s, a, b, c, d, e]
      rows [d, p]
      headers plain
    queue
      []
      title : התור Q
```
