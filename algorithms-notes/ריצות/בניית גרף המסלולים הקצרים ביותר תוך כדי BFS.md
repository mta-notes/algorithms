```sketchbit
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
      style a, b, c color orange
      style s -> a, s -> b, s -> c bold color green
      note a at 0, -35 : $1$
      note b at -27, -25 : $1$
      note c at 0, 36 : $1$
    queue
      dequeue
      enqueue a, b, c
  step : $a$ מגלה את $e$ ו־$f$. את $b$ הוא לא מוסיף: $d[b]=1$, ולא $d[a]+1=2$.
    graph
      remove ring s
      style e, f color orange
      style a -> e, a -> f bold color green
      style a -> b dashed color red
      ring a color orange
      note e at 0, -35 : $2$
      note f at 30, 26 : $2$
    queue
      dequeue
      enqueue e, f
  step : $b$ רואה ש־$f$ לא אינסוף, אבל $d[f]=d[b]+1$, ולכן הקשת נכנסת לגרף בלבד: ל־$f$ כבר יש הורה. את $g$ הוא מגלה.
    graph
      remove style a -> b
      remove ring a
      style g color orange
      style b -> g bold color green
      style b -> f bold color purple
      ring b color orange
      note g at 0, 36 : $2$
    queue
      dequeue
      enqueue g
  step : $c$ רואה את $g$ ברמה העוקבת שלו, אבל $b$ הקדים אותו. הקשת נכנסת לגרף בלבד.
    graph
      remove ring b
      style c -> g bold color purple
      ring c color orange
    queue
      dequeue
  step : $e$ מגלה את $h$. את $f$ הוא לא מוסיף: $e$ ו־$f$ באותה רמה.
    graph
      remove ring c
      style h color orange
      style e -> h bold color green
      style e -> f dashed color red
      ring e color orange
      note h at 0, -35 : $3$
    queue
      dequeue
      enqueue h
  step : $f$ מגלה את $i$. את $g$ הוא לא מוסיף: $f$ ו־$g$ באותה רמה.
    graph
      remove style e -> f
      remove ring e
      style i color orange
      style f -> i bold color green
      style f -> g dashed color red
      ring f color orange
      note i at 36, 0 : $3$
    queue
      dequeue
      enqueue i
  step : $g$ רואה את $i$, שהוא לא אינסוף, אבל $d[i]=d[g]+1$. הקשת נכנסת לגרף בלבד.
    graph
      remove style f -> g
      remove ring f
      style g -> i bold color purple
      ring g color orange
    queue
      dequeue
  step : $h$ רואה את $f$ ואת $i$. אף אחד מהם לא ברמה העוקבת שלו, ולכן שום קשת לא נוספת.
    graph
      remove ring g
      style h -> f, h -> i dashed color red
      ring h color orange
    queue
      dequeue
  step : ל־$i$ אין שכנים, והתור התרוקן. כל הקשתות הצבועות, הירוקות והסגולות, הן גרף המק״בים. הירוקות לבדן הן העץ.
    graph
      remove style h -> f, h -> i
      remove ring h
    queue
      dequeue
```
