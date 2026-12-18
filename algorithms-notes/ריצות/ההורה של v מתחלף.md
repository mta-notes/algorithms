```sketcode
graph
  u1[$u_1$] -> v : 5
  u2[$u_2$] -> v : 6
  layout grid
    u1  .
    .   v
    u2  .
  step : מצב כלשהו באמצע הריצה: $d[v]=22$.
    note u1 left : $d[u_1]=10$
    note u2 left : $d[u_2]=8$
    note v right : $d[v]=22$
  step : Relax על $(u_1,v)$:\n $10+{\color{#00c65a}5}={\color{#00c65a}15}<22$\nלכן $d[v]=15$, $p[v]=u_1$.
    note u1 left : $d[u_1]=10$
    note u2 left : $d[u_2]=8$
    note v right : $d[v]=15$
    style u1 -> v bold color green
  step : Relax על $(u_2,v)$:\n $8+{\color{#00c65a}6}={\color{#00c65a}14}<15$\nלכן $d[v]=14$, $p[v]=u_2$.
    note u1 left : $d[u_1]=10$
    note u2 left : $d[u_2]=8$
    note v right : $d[v]=14$
    style u2 -> v bold color green
```
