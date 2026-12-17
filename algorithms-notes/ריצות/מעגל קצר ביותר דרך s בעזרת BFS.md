```sketcode
column
  gap 34
  step : אותו גרף, עם עוד שתי קשתות אל $s$, מ־$g$ ומ־$i$. מריצים BFS מ־$s$, ולפני הבדיקה אם השכן אינסוף שואלים: האם השכן הוא $s$ עצמו?
    graph
      s -> a
      s -> b
      s -> c
      a -> b
      a -> e
      a -> f
      b -> f
      b -> g
      c -> g
      e -> f
      e -> h
      f -> g
      f -> i
      g -> i
      h -> f
      h -> i
      g -> s
      i -> s
      style s color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $\infty$
      note b at -27, -25 : $\infty$
      note c at 0, 36 : $\infty$
      note e at 0, -35 : $\infty$
      note f at 30, 26 : $\infty$
      note g at 0, 36 : $\infty$
      note h at 0, -35 : $\infty$
      note i at 36, 0 : $\infty$
      ring s color orange
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    queue
      [s]
      title : התור Q
  step : $s$ מגלה את $a$, $b$ ו־$c$.
    graph
      s -> a
      s -> b
      s -> c
      a -> b
      a -> e
      a -> f
      b -> f
      b -> g
      c -> g
      e -> f
      e -> h
      f -> g
      f -> i
      g -> i
      h -> f
      h -> i
      g -> s
      i -> s
      style s, a, b, c color orange
      style s -> a, s -> b, s -> c bold color green
      ring s color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at -27, -25 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $\infty$
      note f at 30, 26 : $\infty$
      note g at 0, 36 : $\infty$
      note h at 0, -35 : $\infty$
      note i at 36, 0 : $\infty$
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    queue
      [a, b, c]
      title : התור Q
  step : $a$, $b$ ו־$c$ יוצאים מהתור ומגלים את $e$, $f$ ו־$g$. אף אחד מהם לא רואה את $s$ כשכן.
    graph
      s -> a
      s -> b
      s -> c
      a -> b
      a -> e
      a -> f
      b -> f
      b -> g
      c -> g
      e -> f
      e -> h
      f -> g
      f -> i
      g -> i
      h -> f
      h -> i
      g -> s
      i -> s
      style s, a, b, c, e, f, g color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g bold color green
      ring a, b, c color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at -27, -25 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note f at 30, 26 : $2$
      note g at 0, 36 : $2$
      note h at 0, -35 : $\infty$
      note i at 36, 0 : $\infty$
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    queue
      [e, f, g]
      title : התור Q
  step : $e$ ו־$f$ יוצאים, ומגלים את $h$ ו־$i$. גם הם לא רואים את $s$.
    graph
      s -> a
      s -> b
      s -> c
      a -> b
      a -> e
      a -> f
      b -> f
      b -> g
      c -> g
      e -> f
      e -> h
      f -> g
      f -> i
      g -> i
      h -> f
      h -> i
      g -> s
      i -> s
      style s, a, b, c, e, f, g, h, i color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      ring e, f color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at -27, -25 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note f at 30, 26 : $2$
      note g at 0, 36 : $2$
      note h at 0, -35 : $3$
      note i at 36, 0 : $3$
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    queue
      [g, h, i]
      title : התור Q
  step : $g$ יוצא מהתור, ורואה את $s$ כשכן: נסגר מעגל, ועוצרים. האורך שלו הוא $d[g]+1=3$.
    graph
      s -> a
      s -> b
      s -> c
      a -> b
      a -> e
      a -> f
      b -> f
      b -> g
      c -> g
      e -> f
      e -> h
      f -> g
      f -> i
      g -> i
      h -> f
      h -> i
      g -> s
      i -> s
      style s, a, b, c, e, f, g, h, i color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style s -> b, b -> g, g -> s bold color red
      ring g color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at -27, -25 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note f at 30, 26 : $2$
      note g at 0, 36 : $2$
      note h at 0, -35 : $3$
      note i at 36, 0 : $3$
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    queue
      [h, i]
      title : התור Q
  step : גם $i$ היה רואה את $s$, אבל ה־$d$ של $g$ קטן יותר, ולכן מגיעים ל־$g$ לפני $i$. המעגל דרך $i$ באורך 4, והוא לא קצר יותר.
    graph
      s -> a
      s -> b
      s -> c
      a -> b
      a -> e
      a -> f
      b -> f
      b -> g
      c -> g
      e -> f
      e -> h
      f -> g
      f -> i
      g -> i
      h -> f
      h -> i
      g -> s
      i -> s
      style s, a, b, c, e, f, g, h, i color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style s -> b, b -> g, g -> s bold color red
      style i -> s dashed color purple
      ring i color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at -27, -25 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note f at 30, 26 : $2$
      note g at 0, 36 : $2$
      note h at 0, -35 : $3$
      note i at 36, 0 : $3$
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    queue
      [h, i]
      title : התור Q
```
