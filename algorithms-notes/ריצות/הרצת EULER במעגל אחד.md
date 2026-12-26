```sketchbit
graph
  1 -- 2, 3
  2 -- 3, 4, 5
  3 -- 4, 5
  4 -- 5, 6
  5 -- 6
  annotations after
  layout grid
    .  1  .
    2  .  3
    4  .  5
    .  6  .
  step : $L = (1)$
    style 1 color blue once
    ring 1 color blue
  step : $L = (1, 2)$
    style 1 -> 2 bold color blue
    style 2 color blue once
  step : $L = (1, 2, 4)$
    style 1 -> 2 bold color blue/40
    style 2 -> 4 bold color blue once
    style 4 color blue once
  step : $L = (1, 2, 4, 6)$
    style 2 -> 4 bold color blue/40
    style 4 -> 6 bold color blue once
    style 6 color blue once
  step : $L = (1, 2, 4, 6, 5)$
    style 4 -> 6 bold color blue/40
    style 6 -> 5 bold color blue once
    style 5 color blue once
  step : $L = (1, 2, 4, 6, 5, 4)$
    style 6 -> 5 bold color blue/40
    style 5 -> 4 bold color blue once
    style 4 color blue once
  step : $L = (1, 2, 4, 6, 5, 4, 3)$
    style 5 -> 4 bold color blue/40
    style 4 -> 3 bold color blue once
    style 3 color blue once
  step : $L = (1, 2, 4, 6, 5, 4, 3, 5)$
    style 4 -> 3 bold color blue/40
    style 3 -> 5 bold color blue once
    style 5 color blue once
  step : $L = (1, 2, 4, 6, 5, 4, 3, 5, 2)$
    style 3 -> 5 bold color blue/40
    style 5 -> 2 bold color blue once
    style 2 color blue once
  step : $L = (1, 2, 4, 6, 5, 4, 3, 5, 2, 3)$
    style 5 -> 2 bold color blue/40
    style 2 -> 3 bold color blue once
    style 3 color blue once
  step : $L = (1, 2, 4, 6, 5, 4, 3, 5, 2, 3, 1)$
    remove ring 1
    style 2 -> 3 bold color blue/40
    style 3 -> 1 bold color blue
    style 1 color blue
```
