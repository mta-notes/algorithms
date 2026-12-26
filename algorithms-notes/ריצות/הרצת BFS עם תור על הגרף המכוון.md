```sketchbit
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
      highlight touched color orange
    queue
      [s]
      title : התור Q
      highlight 0 color orange
  step : $s$ יוצא מהתור, ומסתכל על השכנים שלו: $b$ ו־$c$. לשניהם רשום אינסוף, ולכן עוד לא ביקרתי בהם. המספר עולה מ־0 ל־1: $d[b]=d[c]=d[s]+1=1$, והם נכנסים לתור.
    graph
      style b, c color orange
      style s -> b, s -> c bold color green
    matrix
      (d,b), (d,c) = $1$
      remove highlight (0,0)
    queue
      dequeue
      enqueue b, c
      highlight 1 color orange
  step : $b$ יוצא, ומסתכל על השכנים שלו, $e$ ו־$d$. גם הם כרגע אינסוף, ולכן המספר עולה מ־1 ל־2: $d[e]=d[d]=d[b]+1=2$, והם נכנסים לסוף התור, אחרי $c$. עכשיו יש בתור קודקוד אחד מרמה 1, ואחריו שניים מרמה 2.
    graph
      remove ring s
      style e, d color orange
      style b -> e, b -> d bold color green
      ring b color orange
    matrix
      (d,d), (d,e) = $2$
    queue
      dequeue
      enqueue e, d
      remove highlight 0
      highlight 2 color orange
  step : $c$ יוצא. אין לו שכנים, ולכן אף אחד לא נכנס לתור. סיימנו עם רמה 1.
    graph
      remove ring b
      ring c color orange
    queue
      dequeue
      remove highlight 1
      remove highlight 2
  step : $e$ יוצא, וגם לו אין שכנים.
    graph
      remove ring c
      ring e color orange
    queue
      dequeue
  step : $d$ יוצא, ומסתכל על $c$. הוא לא אינסוף, הוא כבר קיבל את הערך 1, ולכן $d$ לא עושה איתו שום דבר. את $f$, שהוא אינסוף, $d$ כן מכניס לתור, והמספר עולה מ־2 ל־3: $d[f]=d[d]+1=3$.
    graph
      remove ring e
      style f color orange
      style d -> f bold color green
      style d -> c dashed color red
      ring d color orange
    matrix
      (d,f) = $3$
      highlight (0,3) color red
    queue
      dequeue
      enqueue f
      highlight 0 color orange
  step : $f$ יוצא. הוא מסתכל על השכנים שלו, אבל אין לו שכנים.
    graph
      remove style d -> c
      remove ring d
      ring f color orange
    matrix
      remove highlight (0,3)
    queue
      dequeue
      remove highlight 0
  step : התור ריק, ואין לי יותר מה לעשות. האלגוריתם מסתיים.
    graph
      remove ring f
  step : ומה עם $a$? יש ממנו קשת אל $s$, אבל אין אף קשת שנכנסת אליו. לכן הוא לא נכנס לתור באף שלב, ו־$d[a]$ נשאר אינסוף. וזה באמת מה שהיה צריך לקרות, כי אי אפשר להגיע מ־$s$ ל־$a$.
    graph
      style a opaque color red
    matrix
      highlight (0,1) color red
```
