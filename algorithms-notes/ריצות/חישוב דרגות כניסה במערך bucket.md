```sketchbit
row
  gap 70
  step : נתחיל באיפוס של כל התאים ל־0.
    graph
      1 -> 2, 3
      2 -> 4
      3 -> 4
      4 -> 5, 6, 7
      layout grid
        .  2  .  5
        1  .  4  6
        .  3  .  7
    -> : מאפסים
    array
      | 0 | 0 | 0 | 0 | 0 | 0 | 0 | : indegree
      note 0 above : 1
      note 1 above : 2
      note 2 above : 3
      note 3 above : 4
      note 4 above : 5
      note 5 above : 6
      note 6 above : 7
  step : הרשימה של 1: מגדילים ב־1 את התאים של 2 ושל 3.
    graph
      style 1 color green
      style 1 -> 2, 1 -> 3 bold color orange
    array
      | 0 | 1 | 1 | 0 | 0 | 0 | 0 | : indegree
      highlight 1 color orange
      highlight 2 color orange
    -> array : indegree[2]++\nindegree[3]++
  step : הרשימה של 2: מגדילים ב־1 את התא של 4.
    graph
      remove style 1
      remove style 1 -> 2, 1 -> 3
      style 2 color green
      style 2 -> 4 bold color orange
      fade 1
    array
      | 0 | 1 | 1 | 1 | 0 | 0 | 0 | : indegree
      remove highlight 1
      remove highlight 2
      highlight 3 color orange
    -> array : indegree[4]++
  step : הרשימה של 3: מגדילים ב־1 את התא של 4.
    graph
      remove style 2
      remove style 2 -> 4
      style 3 color green
      style 3 -> 4 bold color orange
      fade 2
    array
      | 0 | 1 | 1 | 2 | 0 | 0 | 0 | : indegree
  step : הרשימה של 4: מגדילים ב־1 את התאים של 5, של 6 ושל 7.
    graph
      remove style 3
      remove style 3 -> 4
      style 4 color green
      style 4 -> 5, 4 -> 6, 4 -> 7 bold color orange
      fade 3
    array
      | 0 | 1 | 1 | 2 | 1 | 1 | 1 | : indegree
      remove highlight 3
      highlight 4 color orange
      highlight 5 color orange
      highlight 6 color orange
    -> array : indegree[5]++\nindegree[6]++\nindegree[7]++
  step : הרשימה של 5 ריקה, ולכן אין מה לעדכן.
    graph
      remove style 4
      remove style 4 -> 5, 4 -> 6, 4 -> 7
      style 5 color green
      fade 4
    array
      remove highlight 4
      remove highlight 5
      remove highlight 6
    -> array : אין כלום
  step : גם ל־6 אין קשתות שיוצאות ממנו, ולכן אין מה לעדכן.
    graph
      remove style 5
      style 6 color green
      fade 5
  step : הרשימה של 7 ריקה, ולכן אין מה לעדכן.\nוהנה, במעבר אחד על כל הקשתות קיבלנו את דרגות הכניסה של כולם.
    graph
      remove style 6
      style 7 color green
      fade 6
```
