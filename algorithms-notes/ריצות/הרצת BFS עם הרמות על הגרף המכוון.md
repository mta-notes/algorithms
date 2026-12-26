```sketchbit
column
  gap 30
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
    array
      | $\lbrace s \rbrace$ | $\emptyset$ | $\emptyset$ | $\emptyset$ | $\emptyset$ | : $L$
      indices
      highlight 0 color orange
  step : ב־$L[0]$ יש את $s$, אז אני מסתכלת על השכנים שלו: $b$ ו־$c$. לשניהם רשום אינסוף, ולכן עוד לא ביקרתי בהם. אני מכניסה אותם ל־$L[1]$, ומעדכנת $d[b]=d[c]=1$.
    graph
      style b, c color orange
      style s -> b, s -> c bold color green
    matrix
      (d,b), (d,c) = $1$
      remove highlight (0,0)
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\emptyset$ | $\emptyset$ | $\emptyset$ | : $L$
      remove highlight 0
      highlight 1 color orange
  step : ברמה 1, קודם $b$ מסתכל על השכנים שלו, $e$ ו־$d$. גם הם כרגע אינסוף, ולכן אני מכניסה אותם ל־$L[2]$, ומעדכנת $d[e]=d[d]=2$.
    graph
      remove ring s
      style e, d color orange
      style b -> e, b -> d bold color green
      ring b color orange
    matrix
      (d,d), (d,e) = $2$
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\lbrace e, d \rbrace$ | $\emptyset$ | $\emptyset$ | : $L$
      remove highlight 1
      highlight 2 color orange
  step : גם $c$ אמור להכניס ל־$L[2]$ את השכנים שלו, אבל ל־$c$ אין שכנים.
    graph
      remove ring b
      ring c color orange
    array
      remove highlight 2
  step : ברמה 2, $d$ מסתכל על $c$. הוא לא אינסוף, הוא כבר קיבל את הערך 1, ולכן $d$ לא עושה איתו שום דבר. את $f$, שהוא אינסוף, $d$ כן מכניס לרמה 3, ו־$d[f]=3$.
    graph
      remove ring c
      style f color orange
      style d -> f bold color green
      style d -> c dashed color red
      ring d color orange
    matrix
      (d,f) = $3$
      highlight (0,3) color red
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\lbrace e, d \rbrace$ | $\lbrace f \rbrace$ | $\emptyset$ | : $L$
      highlight 3 color orange
  step : גם $e$ מסתכל על השכנים שלו, אבל אין לו שכנים.
    graph
      remove style d -> c
      remove ring d
      ring e color orange
    matrix
      remove highlight (0,3)
    array
      remove highlight 3
  step : ברמה 3 יש רק את $f$. הוא מסתכל על השכנים שלו, אבל אין לו שכנים.
    graph
      remove ring e
      ring f color orange
  step : $L[4]$ נשארת ריקה, ואין לי יותר מה לעשות. האלגוריתם מסתיים.
    graph
      remove ring f
```
