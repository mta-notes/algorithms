```sketcode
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
      1 -> 2, 3
      2 -> 4
      3 -> 4
      4 -> 5, 6, 7
      style 1 color green
      style 1 -> 2, 1 -> 3 bold color orange
      layout grid
        .  2  .  5
        1  .  4  6
        .  3  .  7
    -> : indegree[2]++\nindegree[3]++
    array
      | 0 | 1 | 1 | 0 | 0 | 0 | 0 | : indegree
      note 0 above : 1
      note 1 above : 2
      note 2 above : 3
      note 3 above : 4
      note 4 above : 5
      note 5 above : 6
      note 6 above : 7
      highlight 1 color orange
      highlight 2 color orange
  step : הרשימה של 2: מגדילים ב־1 את התא של 4.
    graph
      1 -> 2, 3
      2 -> 4
      3 -> 4
      4 -> 5, 6, 7
      style 2 color green
      style 2 -> 4 bold color orange
      fade 1
      layout grid
        .  2  .  5
        1  .  4  6
        .  3  .  7
    -> : indegree[4]++
    array
      | 0 | 1 | 1 | 1 | 0 | 0 | 0 | : indegree
      note 0 above : 1
      note 1 above : 2
      note 2 above : 3
      note 3 above : 4
      note 4 above : 5
      note 5 above : 6
      note 6 above : 7
      highlight 3 color orange
  step : הרשימה של 3: מגדילים ב־1 את התא של 4.
    graph
      1 -> 2, 3
      2 -> 4
      3 -> 4
      4 -> 5, 6, 7
      style 3 color green
      style 3 -> 4 bold color orange
      fade 1, 2
      layout grid
        .  2  .  5
        1  .  4  6
        .  3  .  7
    -> : indegree[4]++
    array
      | 0 | 1 | 1 | 2 | 0 | 0 | 0 | : indegree
      note 0 above : 1
      note 1 above : 2
      note 2 above : 3
      note 3 above : 4
      note 4 above : 5
      note 5 above : 6
      note 6 above : 7
      highlight 3 color orange
  step : הרשימה של 4: מגדילים ב־1 את התאים של 5, של 6 ושל 7.
    graph
      1 -> 2, 3
      2 -> 4
      3 -> 4
      4 -> 5, 6, 7
      style 4 color green
      style 4 -> 5, 4 -> 6, 4 -> 7 bold color orange
      fade 1, 2, 3
      layout grid
        .  2  .  5
        1  .  4  6
        .  3  .  7
    -> : indegree[5]++\nindegree[6]++\nindegree[7]++
    array
      | 0 | 1 | 1 | 2 | 1 | 1 | 1 | : indegree
      note 0 above : 1
      note 1 above : 2
      note 2 above : 3
      note 3 above : 4
      note 4 above : 5
      note 5 above : 6
      note 6 above : 7
      highlight 4 color orange
      highlight 5 color orange
      highlight 6 color orange
  step : הרשימה של 5 ריקה, ולכן אין מה לעדכן.
    graph
      1 -> 2, 3
      2 -> 4
      3 -> 4
      4 -> 5, 6, 7
      style 5 color green
      fade 1, 2, 3, 4
      layout grid
        .  2  .  5
        1  .  4  6
        .  3  .  7
    -> : אין כלום
    array
      | 0 | 1 | 1 | 2 | 1 | 1 | 1 | : indegree
      note 0 above : 1
      note 1 above : 2
      note 2 above : 3
      note 3 above : 4
      note 4 above : 5
      note 5 above : 6
      note 6 above : 7
  step : גם ל־6 אין קשתות שיוצאות ממנו, ולכן אין מה לעדכן.
    graph
      1 -> 2, 3
      2 -> 4
      3 -> 4
      4 -> 5, 6, 7
      style 6 color green
      fade 1, 2, 3, 4, 5
      layout grid
        .  2  .  5
        1  .  4  6
        .  3  .  7
    -> : אין כלום
    array
      | 0 | 1 | 1 | 2 | 1 | 1 | 1 | : indegree
      note 0 above : 1
      note 1 above : 2
      note 2 above : 3
      note 3 above : 4
      note 4 above : 5
      note 5 above : 6
      note 6 above : 7
  step : הרשימה של 7 ריקה, ולכן אין מה לעדכן.\nוהנה, במעבר אחד על כל הקשתות קיבלנו את דרגות הכניסה של כולם.
    graph
      1 -> 2, 3
      2 -> 4
      3 -> 4
      4 -> 5, 6, 7
      style 7 color green
      fade 1, 2, 3, 4, 5, 6
      layout grid
        .  2  .  5
        1  .  4  6
        .  3  .  7
    -> : אין כלום
    array
      | 0 | 1 | 1 | 2 | 1 | 1 | 1 | : indegree
      note 0 above : 1
      note 1 above : 2
      note 2 above : 3
      note 3 above : 4
      note 4 above : 5
      note 5 above : 6
      note 6 above : 7
```
