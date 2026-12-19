```sketcode
column
  gap 30
  step : יש לי בסך הכול שלושה קודקודים, $s$, $a$ ו־$b$.\n $d[s] = 0$, $d[a] = d[b] = \infty$, וכל ההורים NULL.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $\infty$ $\infty$
      - - -
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(a,b)$:\nבודקים אם $a$ יכול לשפר את $b$, אבל עדיין לא הגענו אל $a$ בכלל.\n $d[a]=\infty$\nולכן הוא לא משפר. אסור לחזור אליה עד שמשהו ישתפר.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      style a -> b dashed color red text-color red
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $\infty$ $\infty$
      - - -
      cols [s, a, b]
      rows [d, p]
      headers plain
  step : Relax על $(s,b)$:\nבודקים אם הקשת הישירה $(s,b)$ נותנת ל־$b$ מסלול קל יותר, ועד עכשיו אין לו בכלל מסלול.\n $0+10=10<\infty$\nמשפר: $d[b]=10$, $p[b]=s$. יצא true, והכול נפתח מחדש.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      style s -> b bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $\infty$ $10$
      - - s
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(a,b)$:\nבודקים שוב את $(a,b)$ (מותר, כי היה שיפור), אבל עדיין לא הגענו אל $a$.\n $d[a]=\infty$\nולכן הוא לא משפר.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      style s -> b bold color green text-color green
      style a -> b dashed color red text-color red
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $\infty$ $10$
      - - s
      cols [s, a, b]
      rows [d, p]
      headers plain
  step : Relax על $(s,b)$:\nבודקים אם $(s,b)$ נותנת ל־$b$ משהו חדש, אבל היא כבר נתנה לו את הערך הזה.\n $0+10=10\ge 10$\nלא משפר. נשארה רק $(s,a)$.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      style s -> b dashed color red text-color red
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $\infty$ $10$
      - - s
      cols [s, a, b]
      rows [d, p]
      headers plain
  step : Relax על $(s,a)$:\nבודקים אם הקשת הישירה $(s,a)$ נותנת ל־$a$ מסלול קל יותר, ועד עכשיו אין לו בכלל מסלול.\n $0+3=3<\infty$\nמשפר: $d[a]=3$, $p[a]=s$. שוב true, והכול פתוח.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      style s -> a, s -> b bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $3$ $10$
      - s s
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(s,b)$:\nבודקים שוב את $(s,b)$ (מותר, כי היה שיפור), אבל $d[s]$ ומשקל הקשת לא השתנו, אז היא עדיין נותנת 10.\n $0+10=10\ge 10$\nלא משפר.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      style s -> a bold color green text-color green
      style s -> b dashed color red text-color red
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $3$ $10$
      - s s
      cols [s, a, b]
      rows [d, p]
      headers plain
  step : Relax על $(s,a)$:\nבודקים אם $(s,a)$ מוסיפה משהו, אבל $d[a]=3$ כבר הגיע ממנה.\n $0+3=3\ge 3$\nלא משפר.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      style s -> b bold color green text-color green
      style s -> a dashed color red text-color red
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $3$ $10$
      - s s
      cols [s, a, b]
      rows [d, p]
      headers plain
  step : Relax על $(a,b)$:\nבודקים שוב את $(a,b)$, והפעם $d[a]$ כבר 3, אז אולי המסלול דרך $a$ קל מהקשת הישירה אל $b$.\n $3+2=5<10$\nמשפר: $d[b]=5$, $p[b]=a$.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      style s -> a, a -> b bold color green text-color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $3$ $5$
      - s a
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : עכשיו כל שלוש הקשתות יענו false, והשיטה עוצרת: $\delta(s,a)=3$, $\delta(s,b)=5$.
    graph
      s -> a : 3
      a -> b : 2
      s -> b : 10
      style s -> a, a -> b bold color green text-color green
      style s, a, b color green
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $3$ $5$
      - s a
      cols [s, a, b]
      rows [d, p]
      headers plain
```
