```sketcode
row
  step : ראשון בלולאה הראשית הוא שעון. אין לו שכנים, ולכן הוא נפתח ומסתיים מיד, והוא נכנס ראשון לרשימת הסיום.
    graph
      socks[גרביים] -> shoes[נעליים]
      underwear[תחתונים] -> shoes
      underwear -> pants[מכנסיים]
      pants -> shoes
      pants -> belt[חגורה]
      shirt[חולצה] -> belt
      shirt -> tie[עניבה]
      belt -> coat[מעיל]
      tie -> coat
      watch[שעון]
      style all box
      note watch above : $[1,2]$
      style socks, shoes, underwear, pants, belt, shirt, tie, coat opaque color white
      style watch opaque color black
    array
      | שעון |  |  |  |  |  |  |  |  |
      highlight 0 .. 0
  step : עכשיו מעיל, שגם לו אין שכנים, ולכן הוא מסתיים מיד אחרי שנפתח.
    graph
      socks[גרביים] -> shoes[נעליים]
      underwear[תחתונים] -> shoes
      underwear -> pants[מכנסיים]
      pants -> shoes
      pants -> belt[חגורה]
      shirt[חולצה] -> belt
      shirt -> tie[עניבה]
      belt -> coat[מעיל]
      tie -> coat
      watch[שעון]
      style all box
      note watch above : $[1,2]$
      note coat below : $[3,4]$
      style socks, shoes, underwear, pants, belt, shirt, tie opaque color white
      style watch opaque color black
      style coat opaque color black
    array
      | שעון | מעיל |  |  |  |  |  |  |  |
      highlight 1 .. 1
  step : עניבה נפתחת, השכן שלה, מעיל, כבר שחור ולכן לא ממשיכים אליו, והיא מסתיימת.
    graph
      socks[גרביים] -> shoes[נעליים]
      underwear[תחתונים] -> shoes
      underwear -> pants[מכנסיים]
      pants -> shoes
      pants -> belt[חגורה]
      shirt[חולצה] -> belt
      shirt -> tie[עניבה]
      belt -> coat[מעיל]
      tie -> coat
      watch[שעון]
      style all box
      note watch above : $[1,2]$
      note coat below : $[3,4]$
      note tie below : $[5,6]$
      style socks, shoes, underwear, pants, belt, shirt opaque color white
      style watch, coat opaque color black
      style tie opaque color black
    array
      | שעון | מעיל | עניבה |  |  |  |  |  |  |
      highlight 2 .. 2
  step : חולצה נפתחת וממשיכה לעניבה, שכבר שחורה, ואז לחגורה. החגורה רואה שהמעיל שחור, ולכן היא מסתיימת ראשונה, ואחריה החולצה.
    graph
      socks[גרביים] -> shoes[נעליים]
      underwear[תחתונים] -> shoes
      underwear -> pants[מכנסיים]
      pants -> shoes
      pants -> belt[חגורה]
      shirt[חולצה] -> belt
      shirt -> tie[עניבה]
      belt -> coat[מעיל]
      tie -> coat
      watch[שעון]
      style all box
      note watch above : $[1,2]$
      note coat below : $[3,4]$
      note tie below : $[5,6]$
      note belt below : $[8,9]$
      note shirt above : $[7,10]$
      style socks, shoes, underwear, pants opaque color white
      style watch, coat, tie opaque color black
      style belt, shirt opaque color black
    array
      | שעון | מעיל | עניבה | חגורה | חולצה |  |  |  |  |
      highlight 3 .. 4
  step : מכנסיים נפתחים וממשיכים לחגורה, שכבר שחורה, ואז לנעליים. הנעליים מסתיימות ראשונות, ואחריהן המכנסיים.
    graph
      socks[גרביים] -> shoes[נעליים]
      underwear[תחתונים] -> shoes
      underwear -> pants[מכנסיים]
      pants -> shoes
      pants -> belt[חגורה]
      shirt[חולצה] -> belt
      shirt -> tie[עניבה]
      belt -> coat[מעיל]
      tie -> coat
      watch[שעון]
      style all box
      note watch above : $[1,2]$
      note coat below : $[3,4]$
      note tie below : $[5,6]$
      note belt below : $[8,9]$
      note shirt above : $[7,10]$
      note shoes below : $[12,13]$
      note pants below : $[11,14]$
      style socks, underwear opaque color white
      style watch, coat, tie, belt, shirt opaque color black
      style shoes, pants opaque color black
    array
      | שעון | מעיל | עניבה | חגורה | חולצה | נעליים | מכנסיים |  |  |
      highlight 5 .. 6
  step : גרביים נפתחים, השכן היחיד שלהם, נעליים, כבר שחור, והם מסתיימים.
    graph
      socks[גרביים] -> shoes[נעליים]
      underwear[תחתונים] -> shoes
      underwear -> pants[מכנסיים]
      pants -> shoes
      pants -> belt[חגורה]
      shirt[חולצה] -> belt
      shirt -> tie[עניבה]
      belt -> coat[מעיל]
      tie -> coat
      watch[שעון]
      style all box
      note watch above : $[1,2]$
      note coat below : $[3,4]$
      note tie below : $[5,6]$
      note belt below : $[8,9]$
      note shirt above : $[7,10]$
      note shoes below : $[12,13]$
      note pants below : $[11,14]$
      note socks above : $[15,16]$
      style underwear opaque color white
      style watch, coat, tie, belt, shirt, shoes, pants opaque color black
      style socks opaque color black
    array
      | שעון | מעיל | עניבה | חגורה | חולצה | נעליים | מכנסיים | גרביים |  |
      highlight 7 .. 7
  step : בסוף תחתונים. שני השכנים שלהם, נעליים ומכנסיים, כבר שחורים, ולכן הם מסתיימים אחרונים.
    graph
      socks[גרביים] -> shoes[נעליים]
      underwear[תחתונים] -> shoes
      underwear -> pants[מכנסיים]
      pants -> shoes
      pants -> belt[חגורה]
      shirt[חולצה] -> belt
      shirt -> tie[עניבה]
      belt -> coat[מעיל]
      tie -> coat
      watch[שעון]
      style all box
      note watch above : $[1,2]$
      note coat below : $[3,4]$
      note tie below : $[5,6]$
      note belt below : $[8,9]$
      note shirt above : $[7,10]$
      note shoes below : $[12,13]$
      note pants below : $[11,14]$
      note socks above : $[15,16]$
      note underwear above : $[17,18]$
      style watch, coat, tie, belt, shirt, shoes, pants, socks opaque color black
      style underwear opaque color black
    array
      | שעון | מעיל | עניבה | חגורה | חולצה | נעליים | מכנסיים | גרביים | תחתונים |
      highlight 8 .. 8
```
