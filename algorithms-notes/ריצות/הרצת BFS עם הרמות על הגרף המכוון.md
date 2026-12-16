```sketcode
row
  gap 60
  step : $L[0]$ מקבל רק את $s$, ו־$d[s]=0$. כל השאר אינסוף.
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
    array
      | s | : $L[0]$
      | _ | : $L[1]$
      | _ | : $L[2]$
      | _ | : $L[3]$
      | _ | : $L[4]$
  step : ב־$L[0]$ יש את $s$, אז אני מסתכלת על השכנים שלו: $b$ ו־$c$. לשניהם רשום אינסוף, ולכן עוד לא ביקרתי בהם. אני מכניסה אותם ל־$L[1]$, ומעדכנת $d[b]=d[c]=1$.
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
    array
      | s | : $L[0]$
      | b | c | : $L[1]$
      | _ | : $L[2]$
      | _ | : $L[3]$
      | _ | : $L[4]$
  step : ברמה 1, קודם $b$ מסתכל על השכנים שלו, $e$ ו־$d$. גם הם כרגע אינסוף, ולכן אני מכניסה אותם ל־$L[2]$.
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
    array
      | s | : $L[0]$
      | b | c | : $L[1]$
      | e | d | : $L[2]$
      | _ | : $L[3]$
      | _ | : $L[4]$
  step : גם $c$ אמור להכניס ל־$L[2]$ את השכנים שלו, אבל ל־$c$ אין שכנים.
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
    array
      | s | : $L[0]$
      | b | c | : $L[1]$
      | e | d | : $L[2]$
      | _ | : $L[3]$
      | _ | : $L[4]$
  step : ברמה 2, $d$ מסתכל על $c$. הוא לא אינסוף, הוא כבר קיבל את הערך 1, ולכן $d$ לא עושה איתו שום דבר. את $f$, שהוא אינסוף, $d$ כן מכניס לרמה 3.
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
    array
      | s | : $L[0]$
      | b | c | : $L[1]$
      | e | d | : $L[2]$
      | f | : $L[3]$
      | _ | : $L[4]$
  step : גם $e$ מסתכל על השכנים שלו, אבל אין לו שכנים.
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
      ring e color orange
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
    array
      | s | : $L[0]$
      | b | c | : $L[1]$
      | e | d | : $L[2]$
      | f | : $L[3]$
      | _ | : $L[4]$
  step : ברמה 3 יש רק את $f$. הוא מסתכל על השכנים שלו, אבל אין לו שכנים.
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
    array
      | s | : $L[0]$
      | b | c | : $L[1]$
      | e | d | : $L[2]$
      | f | : $L[3]$
      | _ | : $L[4]$
  step : $L[4]$ נשארת ריקה, ואין לי יותר מה לעשות. האלגוריתם מסתיים.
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
    array
      | s | : $L[0]$
      | b | c | : $L[1]$
      | e | d | : $L[2]$
      | f | : $L[3]$
      | _ | : $L[4]$
```
