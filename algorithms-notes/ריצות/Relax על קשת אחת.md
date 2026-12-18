```sketcode
graph
  s ..> u
  u -> v : 3
  s ..> v
  layout grid
    .  u  .
    s  .  v
  step : ל־$v$ כבר נמצא מסלול במשקל ${\color{#3280ff}12}$, ול־$u$ מסלול במשקל $5$. הקשת $(u,v)$ שוקלת $3$.
    note u above : $d[u]=5$
    note v below : $d[v]=12$
    style s -> v bold color blue
  step : שואלים אם מתקיים:\n ${\color{#3280ff}12} > 5+{\color{#fc7100}3}$\nכן. הקשת $(u,v)$ משפרת.
    note u above : $d[u]=5$
    note v below : $d[v]=12$
    style s -> v bold color blue
    style u -> v bold color orange
  step : מאמצים את המסלול דרך $u$: $d[v]=8$, $p[v]=u$.
    note u above : $d[u]=5$
    note v below : $d[v]=8$
    style s -> u, u -> v bold color green
    style v color green
```
