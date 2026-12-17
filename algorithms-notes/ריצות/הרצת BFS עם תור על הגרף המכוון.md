```sketcode
column
  gap 30
  step : $s$ מקבל $d[s]=0$ ונכנס לתור. כל השאר אינסוף.
    graph
      a -> s
      s -> b
      s -> c
      b -> e
      b -> d
      d -> c
      d -> f
      style s color orange
      ring s color orange
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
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
  step : $s$ יוצא מהתור, ומסתכל על השכנים שלו: $b$ ו־$c$. לשניהם רשום אינסוף, ולכן עוד לא ביקרתי בהם. המספר עולה מ־0 ל־1: $d[b]=d[c]=d[s]+1=1$, והם נכנסים לתור.
    graph
      a -> s
      s -> b
      s -> c
      b -> e
      b -> d
      d -> c
      d -> f
      style s, b, c color orange
      style s -> b, s -> c bold color green
      ring s color orange
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    matrix
      $0$ $\infty$ $1$ $1$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,2) color orange
      highlight (0,3) color orange
    queue
      [b, c]
      title : התור Q
      highlight 0 color orange
      highlight 1 color orange
  step : $b$ יוצא, ומסתכל על השכנים שלו, $e$ ו־$d$. גם הם כרגע אינסוף, ולכן המספר עולה מ־1 ל־2: $d[e]=d[d]=d[b]+1=2$, והם נכנסים לסוף התור, אחרי $c$. עכשיו יש בתור קודקוד אחד מרמה 1, ואחריו שניים מרמה 2.
    graph
      a -> s
      s -> b
      s -> c
      b -> e
      b -> d
      d -> c
      d -> f
      style s, b, c, e, d color orange
      style s -> b, s -> c, b -> e, b -> d bold color green
      ring b color orange
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    matrix
      $0$ $\infty$ $1$ $1$ $2$ $2$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,4) color orange
      highlight (0,5) color orange
    queue
      [c, e, d]
      title : התור Q
      highlight 1 color orange
      highlight 2 color orange
  step : $c$ יוצא. אין לו שכנים, ולכן אף אחד לא נכנס לתור. סיימנו עם רמה 1.
    graph
      a -> s
      s -> b
      s -> c
      b -> e
      b -> d
      d -> c
      d -> f
      style s, b, c, e, d color orange
      style s -> b, s -> c, b -> e, b -> d bold color green
      ring c color orange
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    matrix
      $0$ $\infty$ $1$ $1$ $2$ $2$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
    queue
      [e, d]
      title : התור Q
  step : $e$ יוצא, וגם לו אין שכנים.
    graph
      a -> s
      s -> b
      s -> c
      b -> e
      b -> d
      d -> c
      d -> f
      style s, b, c, e, d color orange
      style s -> b, s -> c, b -> e, b -> d bold color green
      ring e color orange
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    matrix
      $0$ $\infty$ $1$ $1$ $2$ $2$ $\infty$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
    queue
      [d]
      title : התור Q
  step : $d$ יוצא, ומסתכל על $c$. הוא לא אינסוף, הוא כבר קיבל את הערך 1, ולכן $d$ לא עושה איתו שום דבר. את $f$, שהוא אינסוף, $d$ כן מכניס לתור, והמספר עולה מ־2 ל־3: $d[f]=d[d]+1=3$.
    graph
      a -> s
      s -> b
      s -> c
      b -> e
      b -> d
      d -> c
      d -> f
      style s, b, c, e, d, f color orange
      style s -> b, s -> c, b -> e, b -> d, d -> f bold color green
      style d -> c dashed color red
      ring d color orange
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    matrix
      $0$ $\infty$ $1$ $1$ $2$ $2$ $3$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,3) color red
      highlight (0,6) color orange
    queue
      [f]
      title : התור Q
      highlight 0 color orange
  step : $f$ יוצא. הוא מסתכל על השכנים שלו, אבל אין לו שכנים.
    graph
      a -> s
      s -> b
      s -> c
      b -> e
      b -> d
      d -> c
      d -> f
      style s, b, c, e, d, f color orange
      style s -> b, s -> c, b -> e, b -> d, d -> f bold color green
      ring f color orange
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    matrix
      $0$ $\infty$ $1$ $1$ $2$ $2$ $3$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
    queue
      []
      title : התור Q
  step : התור ריק, ואין לי יותר מה לעשות. האלגוריתם מסתיים.
    graph
      a -> s
      s -> b
      s -> c
      b -> e
      b -> d
      d -> c
      d -> f
      style s, b, c, e, d, f color orange
      style s -> b, s -> c, b -> e, b -> d, d -> f bold color green
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    matrix
      $0$ $\infty$ $1$ $1$ $2$ $2$ $3$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
    queue
      []
      title : התור Q
  step : ומה עם $a$? יש ממנו קשת אל $s$, אבל אין אף קשת שנכנסת אליו. לכן הוא לא נכנס לתור באף שלב, ו־$d[a]$ נשאר אינסוף. וזה באמת מה שהיה צריך לקרות, כי אי אפשר להגיע מ־$s$ ל־$a$.
    graph
      a -> s
      s -> b
      s -> c
      b -> e
      b -> d
      d -> c
      d -> f
      style s, b, c, e, d, f color orange
      style s -> b, s -> c, b -> e, b -> d, d -> f bold color green
      style a opaque color red
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    matrix
      $0$ $\infty$ $1$ $1$ $2$ $2$ $3$
      cols [s, a, b, c, d, e, f]
      rows [$d$]
      headers plain
      highlight (0,1) color red
    queue
      []
      title : התור Q
```
