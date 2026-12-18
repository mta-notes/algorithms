```sketcode
graph
  s ..> u
  u -> v : 3
  s ..> v
  layout grid
    .  .  u  .  .
    s  .  .  .  v
  step : $u$ הוא הלפני־אחרון על מסלול קל ביותר ל־$v$, והוא כבר מסודר: $d[u]=\delta(s,u)=7$. ב־$d[v]$ יש עוד 14.
    note u above : $d[u]=7$
    note v below : $d[v]=14$
    style u color green
  step : Relax על $(u,v)$:\n $7+{\color{#fc7100}3}={\color{#fc7100}10}<14$
    note u above : $d[u]=7$
    note v below : $d[v]=14$
    style u color green
    style u -> v bold color orange
  step : $d[v]={\color{#00c65a}10}=\delta(s,u)+w(u,v)=\delta(s,v)$\nזה השיפור האחרון של $v$.
    note u above : $d[u]=7$
    note v below : $d[v]=10$
    style u, v color green
    style s -> u, u -> v bold color green
```
