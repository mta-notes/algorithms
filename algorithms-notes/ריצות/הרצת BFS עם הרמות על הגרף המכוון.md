```sketcode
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
    array
      | $\lbrace s \rbrace$ | $\emptyset$ | $\emptyset$ | $\emptyset$ | $\emptyset$ | : $L$
      indices
      highlight 0 color orange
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
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\emptyset$ | $\emptyset$ | $\emptyset$ | : $L$
      indices
      highlight 1 color orange
  step : ברמה 1, קודם $b$ מסתכל על השכנים שלו, $e$ ו־$d$. גם הם כרגע אינסוף, ולכן אני מכניסה אותם ל־$L[2]$, ומעדכנת $d[e]=d[d]=2$.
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
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\lbrace e, d \rbrace$ | $\emptyset$ | $\emptyset$ | : $L$
      indices
      highlight 2 color orange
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
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\lbrace e, d \rbrace$ | $\emptyset$ | $\emptyset$ | : $L$
      indices
  step : ברמה 2, $d$ מסתכל על $c$. הוא לא אינסוף, הוא כבר קיבל את הערך 1, ולכן $d$ לא עושה איתו שום דבר. את $f$, שהוא אינסוף, $d$ כן מכניס לרמה 3, ו־$d[f]=3$.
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
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\lbrace e, d \rbrace$ | $\lbrace f \rbrace$ | $\emptyset$ | : $L$
      indices
      highlight 3 color orange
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
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\lbrace e, d \rbrace$ | $\lbrace f \rbrace$ | $\emptyset$ | : $L$
      indices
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
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\lbrace e, d \rbrace$ | $\lbrace f \rbrace$ | $\emptyset$ | : $L$
      indices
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
    array
      | $\lbrace s \rbrace$ | $\lbrace b, c \rbrace$ | $\lbrace e, d \rbrace$ | $\lbrace f \rbrace$ | $\emptyset$ | : $L$
      indices
```
