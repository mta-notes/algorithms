```sketcode
column
  gap 30
  step : המיון הטופולוגי: $s, b, a, c$. אחריו האתחול.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      ring s color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : תורו של $s$. Relax על $(s,a)$:\n $0+{\color{#00c65a}5}={\color{#00c65a}5}<\infty$\nמשפר: $d[a]=5$, $p[a]=s$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style s -> a bold color green
      ring s color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $5$ $\infty$ $\infty$
      - s - -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : תורו של $s$. Relax על $(s,b)$:\n $0+{\color{#00c65a}6}={\color{#00c65a}6}<\infty$\nמשפר: $d[b]=6$, $p[b]=s$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style s -> a, s -> b bold color green
      ring s color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $5$ $6$ $\infty$
      - s s -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : תורו של $b$. Relax על $(b,a)$:\n $6-{\color{#00c65a}2}={\color{#00c65a}4}<5$\nמשפר: $d[a]=4$, $p[a]=b$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b bold color green
      ring b color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $\infty$
      - b s -
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : תורו של $b$. Relax על $(b,c)$:\n $6-{\color{#00c65a}3}={\color{#00c65a}3}<\infty$\nמשפר: $d[c]=3$, $p[c]=b$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b, b -> c bold color green
      ring b color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $3$
      - b s b
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : תורו של $a$. Relax על $(a,c)$:\n $4-{\color{#00c65a}4}={\color{#00c65a}0}<3$\nמשפר: $d[c]=0$, $p[c]=a$.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b, a -> c bold color green
      ring a color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $0$
      - b s a
      cols [s, a, b, c]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : תורו של $c$. לא יוצאות ממנו קשתות.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b, a -> c bold color green
      ring c color orange
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $0$
      - b s a
      cols [s, a, b, c]
      rows [d, p]
      headers plain
  step : סיימנו. $\delta(s,b)=6$, $\delta(s,a)=4$, $\delta(s,c)=0$, והעץ יצא שרשרת.
    graph
      s -> a : 5
      s -> b : 6
      b -> a : -2
      b -> c : -3
      a -> c : -4
      style b -> a, s -> b, a -> c bold color green
      style s, a, b, c color green
      layout grid
        .  b  .
        s  .  c
        .  a  .
    matrix
      $0$ $4$ $6$ $0$
      - b s a
      cols [s, a, b, c]
      rows [d, p]
      headers plain
```
