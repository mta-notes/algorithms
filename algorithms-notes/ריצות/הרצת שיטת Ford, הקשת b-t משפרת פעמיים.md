```sketcode
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, ואין הורים.
    graph
      s -> a : 1
      s -> b : 10
      a -> b : 1
      b -> t : 1
      layout grid
        .  a  .  .
        s  .  b  t
    matrix
      $0$ $\infty$ $\infty$ $\infty$
      - - - -
      cols [s, a, b, t]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(s,b)$:\nבודקים אם הקשת הישירה $(s,b)$ נותנת ל־$b$ מסלול קל יותר, ועד עכשיו אין לו בכלל מסלול.\n $0+10=10<\infty$\nמשפר: $d[b]=10$, $p[b]=s$.
    graph
      s -> a : 1
      s -> b : 10
      a -> b : 1
      b -> t : 1
      style s -> b bold color green text-color green
      layout grid
        .  a  .  .
        s  .  b  t
    matrix
      $0$ $\infty$ $10$ $\infty$
      - - s -
      cols [s, a, b, t]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,t)$:\nבודקים אם $b$ נותן ל־$t$ מסלול קל יותר. $b$ כבר קיבל ערך, ול־$t$ עדיין אין שום מסלול.\n $10+1=11<\infty$\nמשפר: $d[t]=11$, $p[t]=b$.
    graph
      s -> a : 1
      s -> b : 10
      a -> b : 1
      b -> t : 1
      style s -> b, b -> t bold color green text-color green
      layout grid
        .  a  .  .
        s  .  b  t
    matrix
      $0$ $\infty$ $10$ $11$
      - - s b
      cols [s, a, b, t]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : Relax על $(s,a)$:\nבודקים אם הקשת הישירה $(s,a)$ נותנת ל־$a$ מסלול קל יותר, ועד עכשיו אין לו בכלל מסלול.\n $0+1=1<\infty$\nמשפר: $d[a]=1$, $p[a]=s$.
    graph
      s -> a : 1
      s -> b : 10
      a -> b : 1
      b -> t : 1
      style s -> a, s -> b, b -> t bold color green text-color green
      layout grid
        .  a  .  .
        s  .  b  t
    matrix
      $0$ $1$ $10$ $11$
      - s s b
      cols [s, a, b, t]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\nבודקים אם $a$, שזה עתה קיבל מסלול, נותן ל־$b$ מסלול קל יותר מהקשת הישירה $(s,b)$ שנתנה לו 10.\n $1+1=2<10$\nמשפר: $d[b]=2$, $p[b]=a$. $b$ השתפר, אז אולי גם $t$ יכול.
    graph
      s -> a : 1
      s -> b : 10
      a -> b : 1
      b -> t : 1
      style s -> a, a -> b, b -> t bold color green text-color green
      layout grid
        .  a  .  .
        s  .  b  t
    matrix
      $0$ $1$ $2$ $11$
      - s a b
      cols [s, a, b, t]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,t)$:\nבודקים שוב את $(b,t)$, כי $d[b]$ ירד מ־10 ל־2, ואולי גם $t$ יכול להשתפר.\n $2+1=3<11$\nמשפר: $d[t]=3$, $p[t]=b$. אותה קשת שיפרה פעם שנייה.
    graph
      s -> a : 1
      s -> b : 10
      a -> b : 1
      b -> t : 1
      style s -> a, a -> b, b -> t bold color green text-color green
      layout grid
        .  a  .  .
        s  .  b  t
    matrix
      $0$ $1$ $2$ $3$
      - s a b
      cols [s, a, b, t]
      rows [d, p]
      headers plain
      highlight (0,3) color orange
      highlight (1,3) color orange
  step : אין עוד קשת משפרת, והשיטה עוצרת.
    graph
      s -> a : 1
      s -> b : 10
      a -> b : 1
      b -> t : 1
      style s -> a, a -> b, b -> t bold color green text-color green
      style s, a, b, t color green
      layout grid
        .  a  .  .
        s  .  b  t
    matrix
      $0$ $1$ $2$ $3$
      - s a b
      cols [s, a, b, t]
      rows [d, p]
      headers plain
```
