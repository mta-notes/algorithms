```sketcode
row
  gap 40
  step : הלולאה הראשית מתחילה ב־$a$. ‏`CurrentRoot` מקבל את $a$, ו־$a$ מאפיר ורושם את עצמו כשורש: $\text{Root}[a]=a$.
    graph
      a -- b
      b -- e
      c -- f
      c -- g
      f -- g
      d -- h
      style b, c, d, e, f, g, h opaque color white
      style a opaque color neutral-500
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a - - - - - - -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : $a$ מגלה את $b$: קשת עץ, ו־$\text{Root}[b]=a$, כי `CurrentRoot` עדיין $a$.
    graph
      a -> b
      b -- e
      c -- f
      c -- g
      f -- g
      d -- h
      style c, d, e, f, g, h opaque color white
      style a, b opaque color neutral-500
      style a -> b bold color green
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a - - - - - -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : $b$ מגלה את $e$, וגם הוא רושם את $a$ כשורש שלו.
    graph
      a -> b
      b -> e
      c -- f
      c -- g
      f -- g
      d -- h
      style c, d, f, g, h opaque color white
      style a, b, e opaque color neutral-500
      style a -> b, b -> e bold color green
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a - - a - - -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : ל־$e$ אין שכנים חדשים, ולכן $e$, $b$ ו־$a$ משחירים בזה אחר זה. העץ הראשון הושלם.
    graph
      a -> b
      b -> e
      c -- f
      c -- g
      f -- g
      d -- h
      style c, d, f, g, h opaque color white
      style a, b, e opaque color black
      style a -> b, b -> e bold color green/40
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a - - a - - -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : הלולאה הראשית מגיעה ל־$c$, שעדיין לבן, ולכן מתחיל עץ חדש: `CurrentRoot` מקבל את $c$, ו־$\text{Root}[c]=c$.
    graph
      a -> b
      b -> e
      c -- f
      c -- g
      f -- g
      d -- h
      style d, f, g, h opaque color white
      style c opaque color neutral-500
      style a, b, e opaque color black
      style a -> b, b -> e bold color green/40
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a c - a - - -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : $c$ מגלה את $f$, ו־$\text{Root}[f]=c$.
    graph
      a -> b
      b -> e
      c -> f
      c -- g
      f -- g
      d -- h
      style d, g, h opaque color white
      style c, f opaque color neutral-500
      style a, b, e opaque color black
      style a -> b, b -> e bold color green/40
      style c -> f bold color green
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a c - a c - -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : $f$ מגלה את $g$, ו־$\text{Root}[g]=c$.
    graph
      a -> b
      b -> e
      c -> f
      f -> g
      c -- g
      d -- h
      style d, h opaque color white
      style c, f, g opaque color neutral-500
      style a, b, e opaque color black
      style a -> b, b -> e bold color green/40
      style c -> f, f -> g bold color green
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a c - a c c -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : כש־$g$ מסתכל על $c$, $c$ עדיין אפור, ולכן זו קשת חוזרת.
    graph
      a -> b
      b -> e
      c -> f
      f -> g
      g -> c
      d -- h
      style d, h opaque color white
      style c, f, g opaque color neutral-500
      style a, b, e opaque color black
      style a -> b, b -> e bold color green/40
      style c -> f, f -> g bold color green
      style g -> c dashed color red
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a c - a c c -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : $g$, $f$ ו־$c$ משחירים, והעץ השני הושלם.
    graph
      a -> b
      b -> e
      c -> f
      f -> g
      g -> c
      d -- h
      style d, h opaque color white
      style a, b, e, c, f, g opaque color black
      style a -> b, b -> e, c -> f, f -> g bold color green/40
      style g -> c dashed color red
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a c - a c c -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : הלולאה הראשית מגיעה ל־$d$, ומתחיל עץ שלישי: `CurrentRoot` מקבל את $d$, ו־$\text{Root}[d]=d$.
    graph
      a -> b
      b -> e
      c -> f
      f -> g
      g -> c
      d -- h
      style h opaque color white
      style d opaque color neutral-500
      style a, b, e, c, f, g opaque color black
      style a -> b, b -> e, c -> f, f -> g bold color green/40
      style g -> c dashed color red
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a c d a c c -
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : $d$ מגלה את $h$, ו־$\text{Root}[h]=d$.
    graph
      a -> b
      b -> e
      c -> f
      f -> g
      d -> h
      g -> c
      style d, h opaque color neutral-500
      style a, b, e, c, f, g opaque color black
      style a -> b, b -> e, c -> f, f -> g bold color green/40
      style d -> h bold color green
      style g -> c dashed color red
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a c d a c c d
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
  step : $d$ ו־$h$ משחירים. יצאו שלושה עצים, ששורשיהם $a$, $c$ ו־$d$, והם בדיוק שלושת רכיבי הקשירות.
    graph
      a -> b
      b -> e
      c -> f
      f -> g
      d -> h
      g -> c
      style a, b, e opaque color orange
      style c, f, g opaque color purple
      style d, h opaque color blue
      style a, c, d bold
      style a -> b, b -> e, c -> f, f -> g, d -> h bold color green/40
      style g -> c dashed color red
      layout grid
        a  b  c  d
        e  f  g  h
    matrix
      a a c d a c c d
      cols [a, b, c, d, e, f, g, h]
      rows [Root]
      headers plain
      highlight (0,0) .. (0,1) color orange
      highlight (0,4) color orange
      highlight (0,2) color purple
      highlight (0,5) .. (0,6) color purple
      highlight (0,3) color blue
      highlight (0,7) color blue
```
