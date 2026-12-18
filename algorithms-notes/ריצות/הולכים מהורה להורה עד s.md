```sketcode
graph
  v0[$v_0$] -> v1[$v_1$] : $p$
  v1 -> v2[$v_2$] : $p$
  v2 -> d[...] : $p$
  d -> vk[$v_k$] : $p$
  style d text
  layout grid
    vk  d  v2  v1  v0
  step : מתחילים ב־$v=v_0$. יש לו הורה, $v_1$.
    style v0 color orange
    style v0 -> v1 bold color green text-color green
  step : אז היה Relax שהצליח על $(v_1,v_0)$, ולכן $d[v_1]$ לא אינסוף.
    style v1 color orange
    style v0 -> v1 bold color green text-color green
  step : או ש־$v_1=s$ וסיימנו, או שגם עליו היה Relax שהצליח, ויש לו הורה, $v_2$.
    style v2 color orange
    style v0 -> v1, v1 -> v2 bold color green text-color green
  step : אותו טיעון, שוב ושוב.
    style v0 -> v1, v1 -> v2, v2 -> d bold color green text-color green
  step : $v_k$ לא אינסוף, ואין לו הורה. יש רק קודקוד אחד כזה: $v_k=s$.
    style vk color green
    style v0 -> v1, v1 -> v2, v2 -> d, d -> vk bold color green text-color green
```
