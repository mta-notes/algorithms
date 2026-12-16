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
      note a at 0, -35 : $\infty$
      note s at 0, 36 : $0$
      note b at 0, -35 : $\infty$
      note c at 0, 36 : $\infty$
      note e at 0, -35 : $\infty$
      note d at 0, -35 : $\infty$
      note f at 0, 36 : $\infty$
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    queue
      [s]
      title : התור Q
      highlight 0 color orange
  step : $s$ יוצא מהתור, ומסתכל על השכנים שלו: $b$ ו־$c$. לשניהם רשום אינסוף, ולכן עוד לא ביקרתי בהם. הם מקבלים $d[b]=d[c]=1$, ונכנסים לתור.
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
      note a at 0, -35 : $\infty$
      note s at 0, 36 : $0$
      note b at 0, -35 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $\infty$
      note d at 0, -35 : $\infty$
      note f at 0, 36 : $\infty$
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    queue
      [b, c]
      title : התור Q
      highlight 0 color orange
      highlight 1 color orange
  step : $b$ יוצא, ומסתכל על השכנים שלו, $e$ ו־$d$. גם הם כרגע אינסוף, ולכן הם מקבלים 2, ונכנסים לסוף התור, אחרי $c$. עכשיו יש בתור קודקוד אחד מרמה 1, ואחריו שניים מרמה 2.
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
      note a at 0, -35 : $\infty$
      note s at 0, 36 : $0$
      note b at 0, -35 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note d at 0, -35 : $2$
      note f at 0, 36 : $\infty$
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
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
      note a at 0, -35 : $\infty$
      note s at 0, 36 : $0$
      note b at 0, -35 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note d at 0, -35 : $2$
      note f at 0, 36 : $\infty$
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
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
      note a at 0, -35 : $\infty$
      note s at 0, 36 : $0$
      note b at 0, -35 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note d at 0, -35 : $2$
      note f at 0, 36 : $\infty$
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    queue
      [d]
      title : התור Q
  step : $d$ יוצא, ומסתכל על $c$. הוא לא אינסוף, הוא כבר קיבל את הערך 1, ולכן $d$ לא עושה איתו שום דבר. את $f$, שהוא אינסוף, $d$ כן מכניס לתור, עם הערך 3.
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
      note a at 0, -35 : $\infty$
      note s at 0, 36 : $0$
      note b at 0, -35 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note d at 0, -35 : $2$
      note f at 0, 36 : $3$
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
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
      note a at 0, -35 : $\infty$
      note s at 0, 36 : $0$
      note b at 0, -35 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note d at 0, -35 : $2$
      note f at 0, 36 : $3$
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    queue
      []
      title : התור Q
  step : התור ריק, ואין לי יותר מה לעשות. האלגוריתם מסתיים. $a$ לא נכנס לתור באף שלב, ולכן הוא נשאר אינסוף.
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
      note a at 0, -35 : $\infty$
      note s at 0, 36 : $0$
      note b at 0, -35 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note d at 0, -35 : $2$
      note f at 0, 36 : $3$
      layout grid
        a  .  .  e  .
        .  .  b  .  .
        .  s  .  d  .
        .  .  c  .  f
    queue
      []
      title : התור Q
```
