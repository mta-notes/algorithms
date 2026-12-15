```sketcode
graph
  a -- b, c
  b -- c
  d -- e
  layout grid
    a  b  e
    c  .  d
  step : הריצה מתחילה ב־$a$, והוא מאפיר.
    style b, c, d, e opaque color white
    style a opaque color neutral-500
  step : $a$ מגלה את $b$: קשת עץ $a \to b$.
    remove a -- b
    a -> b
    style c, d, e opaque color white
    style a, b opaque color neutral-500
    style a -> b bold color green
  step : $b$ מאפיר ומגלה את $c$.
    remove b -- c
    b -> c
    style d, e opaque color white
    style a, b, c opaque color neutral-500
    style a -> b, b -> c bold color green
  step : שני השכנים של $c$, שהם $a$ ו־$b$, כבר אפורים, ולכן $c$ משחיר.
    style d, e opaque color white
    style a, b opaque color neutral-500
    style c opaque color black
    style a -> b, b -> c bold color green
  step : גם $b$ משחיר.
    style d, e opaque color white
    style a opaque color neutral-500
    style b, c opaque color black
    style b -> c bold color green/40
    style a -> b bold color green
  step : גם $a$ משחיר.
    style d, e opaque color white
    style a, b, c opaque color black
    style a -> b, b -> c bold color green/40
  step : $\text{VISIT}(a)$ הסתיים, ו־$d$ ו־$e$ עדיין לבנים: הם לא בעץ. לכן האלגוריתם עונה "לא".
    style a, b, c opaque color black
    style d, e opaque color red
    style a -> b, b -> c bold color green/40
```
