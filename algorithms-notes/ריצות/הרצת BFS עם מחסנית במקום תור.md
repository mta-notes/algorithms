```sketcode
column
  gap 30
  step : $s$ מקבל $d[s]=0$ ונכנס למחסנית. כל השאר אינסוף.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s color orange
      ring s color orange
      layout grid
        .  a  x
        s  .  .
        .  b  c
    matrix
      $0$ $\infty$ $\infty$ $\infty$ $\infty$
      cols [s, a, b, c, x]
      rows [$d$]
      headers plain
      highlight (0,0) color orange
    stack
      [s]
      title : המחסנית
      highlight 0 color orange
  step : $s$ יוצא מהמחסנית, ומסתכל על השכנים שלו: $a$ ו־$b$. לשניהם רשום אינסוף, והמספר עולה מ־0 ל־1: $d[a]=d[b]=d[s]+1=1$. הוא מכניס למחסנית את $a$ ואחריו את $b$.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b color orange
      style s -> a, s -> b bold color green
      ring s color orange
      layout grid
        .  a  x
        s  .  .
        .  b  c
    matrix
      $0$ $1$ $1$ $\infty$ $\infty$
      cols [s, a, b, c, x]
      rows [$d$]
      headers plain
      highlight (0,1) color orange
      highlight (0,2) color orange
    stack
      [a, b]
      title : המחסנית
      highlight 0 color orange
      highlight 1 color orange
  step : $b$ נמצא בראש המחסנית, ולכן הוא יוצא ראשון. את $c$, שהוא אינסוף, הוא מכניס למחסנית, והמספר עולה מ־1 ל־2: $d[c]=d[b]+1=2$.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b, c color orange
      style s -> a, s -> b, b -> c bold color green
      ring b color orange
      layout grid
        .  a  x
        s  .  .
        .  b  c
    matrix
      $0$ $1$ $1$ $2$ $\infty$
      cols [s, a, b, c, x]
      rows [$d$]
      headers plain
      highlight (0,3) color orange
    stack
      [a, c]
      title : המחסנית
      highlight 1 color orange
  step : $c$ יוצא, ומכניס למחסנית את $x$. המספר עולה מ־2 ל־3: $d[x]=d[c]+1=3$.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b, c, x color orange
      style s -> a, s -> b, b -> c, c -> x bold color green
      ring c color orange
      layout grid
        .  a  x
        s  .  .
        .  b  c
    matrix
      $0$ $1$ $1$ $2$ $3$
      cols [s, a, b, c, x]
      rows [$d$]
      headers plain
      highlight (0,4) color orange
    stack
      [a, x]
      title : המחסנית
      highlight 1 color orange
  step : $x$ יוצא, ואין לו שכנים שצריך לטפל בהם.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b, c, x color orange
      style s -> a, s -> b, b -> c, c -> x bold color green
      ring x color orange
      layout grid
        .  a  x
        s  .  .
        .  b  c
    matrix
      $0$ $1$ $1$ $2$ $3$
      cols [s, a, b, c, x]
      rows [$d$]
      headers plain
    stack
      [a]
      title : המחסנית
  step : רק עכשיו $a$ יוצא. הוא רואה את $x$, שכבר לא אינסוף, ולא נוגע בו. המחסנית ריקה, והאלגוריתם מסתיים. לכן $d[x]=3$, למרות ש־$\delta(s,x)=2$.
    graph
      s -> a
      s -> b
      a -> x
      b -> c
      c -> x
      style s, a, b, c color orange
      style x opaque color red
      style s -> a, s -> b, b -> c, c -> x bold color green
      style a -> x dashed color red
      ring a color orange
      layout grid
        .  a  x
        s  .  .
        .  b  c
    matrix
      $0$ $1$ $1$ $2$ $3$
      cols [s, a, b, c, x]
      rows [$d$]
      headers plain
      highlight (0,4) color red
    stack
      []
      title : המחסנית
```
