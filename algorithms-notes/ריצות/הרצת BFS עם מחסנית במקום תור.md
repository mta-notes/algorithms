```sketchbit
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
      highlight touched color orange
    stack
      [s]
      title : המחסנית
      highlight 0 color orange
  step : $s$ יוצא מהמחסנית, ומסתכל על השכנים שלו: $a$ ו־$b$. לשניהם רשום אינסוף, והמספר עולה מ־0 ל־1: $d[a]=d[b]=d[s]+1=1$. הוא מכניס למחסנית את $a$ ואחריו את $b$.
    graph
      style a, b color orange
      style s -> a, s -> b bold color green
    matrix
      (d,a), (d,b) = $1$
      remove highlight (0,0)
    stack
      pop
      push a, b
      highlight 1 color orange
  step : $b$ נמצא בראש המחסנית, ולכן הוא יוצא ראשון. את $c$, שהוא אינסוף, הוא מכניס למחסנית, והמספר עולה מ־1 ל־2: $d[c]=d[b]+1=2$.
    graph
      remove ring s
      style c color orange
      style b -> c bold color green
      ring b color orange
    matrix
      (d,c) = $2$
    stack
      pop
      push c
      remove highlight 0
  step : $c$ יוצא, ומכניס למחסנית את $x$. המספר עולה מ־2 ל־3: $d[x]=d[c]+1=3$.
    graph
      remove ring b
      style x color orange
      style c -> x bold color green
      ring c color orange
    matrix
      (d,x) = $3$
    stack
      pop
      push x
  step : $x$ יוצא, ואין לו שכנים שצריך לטפל בהם.
    graph
      remove ring c
      ring x color orange
    stack
      pop
      remove highlight 1
  step : רק עכשיו $a$ יוצא. הוא רואה את $x$, שכבר לא אינסוף, ולא נוגע בו. המחסנית ריקה, והאלגוריתם מסתיים. לכן $d[x]=3$, למרות ש־$\delta(s,x)=2$.
    graph
      remove style s, a, b, c, x
      remove ring x
      style s, a, b, c color orange
      style x opaque color red
      style a -> x dashed color red
      ring a color orange
    matrix
      highlight (0,4) color red
    stack
      pop
```
