```sketcode
column
  gap 34
  step : קשת שנכנסת גם לעץ וגם לגרף תיצבע בירוק, וקשת שנכנסת רק לגרף תיצבע בסגול. בהתחלה רק $s$ בתור.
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
  step : $s$ רואה את $a$, $b$ ו־$c$, שהם אינסוף. כולם הבנים שלו, והקשתות נכנסות גם לעץ וגם לגרף.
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
  step : $a$ מגלה את $e$ ו־$f$. את $b$ הוא לא מוסיף: $d[b]=1$, ולא $d[a]+1=2$.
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
      style s, a, b, c, e, f color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f bold color green
      style a -> b dashed color red
      ring a color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at -27, -25 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note f at 30, 26 : $2$
      note g at 0, 36 : $\infty$
      note h at 0, -35 : $\infty$
      note i at 36, 0 : $\infty$
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    queue
      [b, c, e, f]
      title : התור Q
  step : $b$ רואה ש־$f$ לא אינסוף, אבל $d[f]=d[b]+1$, ולכן הקשת נכנסת לגרף בלבד: ל־$f$ כבר יש הורה. את $g$ הוא מגלה.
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
      style s, a, b, c, e, f, g color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g bold color green
      style b -> f bold color purple
      ring b color orange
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
      [c, e, f, g]
      title : התור Q
  step : $c$ רואה את $g$ ברמה העוקבת שלו, אבל $b$ הקדים אותו. הקשת נכנסת לגרף בלבד.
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
      style s, a, b, c, e, f, g color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g bold color green
      style b -> f, c -> g bold color purple
      ring c color orange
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
  step : $e$ מגלה את $h$. את $f$ הוא לא מוסיף: $e$ ו־$f$ באותה רמה.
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
      style s, a, b, c, e, f, g, h color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h bold color green
      style b -> f, c -> g bold color purple
      style e -> f dashed color red
      ring e color orange
      note s at -36, 0 : $0$
      note a at 0, -35 : $1$
      note b at -27, -25 : $1$
      note c at 0, 36 : $1$
      note e at 0, -35 : $2$
      note f at 30, 26 : $2$
      note g at 0, 36 : $2$
      note h at 0, -35 : $3$
      note i at 36, 0 : $\infty$
      layout grid
        .  a  e  h
        s  b  f  i
        .  c  g  .
    queue
      [f, g, h]
      title : התור Q
  step : $f$ מגלה את $i$. את $g$ הוא לא מוסיף: $f$ ו־$g$ באותה רמה.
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
      style s, a, b, c, e, f, g, h, i color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style b -> f, c -> g bold color purple
      style f -> g dashed color red
      ring f color orange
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
  step : $g$ רואה את $i$, שהוא לא אינסוף, אבל $d[i]=d[g]+1$. הקשת נכנסת לגרף בלבד.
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
      style s, a, b, c, e, f, g, h, i color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style b -> f, c -> g, g -> i bold color purple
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
  step : $h$ רואה את $f$ ואת $i$. אף אחד מהם לא ברמה העוקבת שלו, ולכן שום קשת לא נוספת.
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
      style s, a, b, c, e, f, g, h, i color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style b -> f, c -> g, g -> i bold color purple
      style h -> f, h -> i dashed color red
      ring h color orange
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
      [i]
      title : התור Q
  step : ל־$i$ אין שכנים, והתור התרוקן. כל הקשתות הצבועות, הירוקות והסגולות, הן גרף המק״בים. הירוקות לבדן הן העץ.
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
      style s, a, b, c, e, f, g, h, i color orange
      style s -> a, s -> b, s -> c, a -> e, a -> f, b -> g, e -> h, f -> i bold color green
      style b -> f, c -> g, g -> i bold color purple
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
      []
      title : התור Q
```
