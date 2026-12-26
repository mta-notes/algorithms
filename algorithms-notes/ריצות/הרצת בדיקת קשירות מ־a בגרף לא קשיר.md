```sketchbit
graph
  a -- b, c
  b -- c
  d -- e
  layout grid
    a  b  e
    c  .  d
  step : הריצה מתחילה ב־$a$, והוא מאפיר.
    style b, c, d, e opaque color white once
    style a opaque color neutral-500
  step : $a$ מגלה את $b$: קשת עץ $a \to b$.
    remove a -- b
    a -> b
    style c, d, e opaque color white once
    style b opaque color neutral-500
    style a -> b bold color green
  step : $b$ מאפיר ומגלה את $c$.
    remove b -- c
    b -> c
    style d, e opaque color white
    style a, b, c opaque color neutral-500 once
    style b -> c bold color green
  step : שני השכנים של $c$, שהם $a$ ו־$b$, כבר אפורים, ולכן $c$ משחיר.
    style c opaque color black
  step : גם $b$ משחיר.
    remove style a, b
    remove style a -> b, b -> c
    style a opaque color neutral-500 once
    style b opaque color black
    style b -> c bold color green/40
    style a -> b bold color green once
  step : גם $a$ משחיר.
    style a opaque color black
    style a -> b bold color green/40
  step : $\text{VISIT}(a)$ הסתיים, ו־$d$ ו־$e$ עדיין לבנים: הם לא בעץ. לכן האלגוריתם עונה "לא".
    style d, e opaque color red
```
