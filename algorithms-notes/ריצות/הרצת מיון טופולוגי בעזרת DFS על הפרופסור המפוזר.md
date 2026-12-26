```sketchbit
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
      remove style socks, shoes, underwear, pants, belt, shirt, tie, coat
      note coat below : $[3,4]$
      style socks, shoes, underwear, pants, belt, shirt, tie opaque color white
      style coat opaque color black
    array
      | שעון | מעיל |  |  |  |  |  |  |  |
      remove highlight 0 .. 0
      highlight 1 .. 1
  step : עניבה נפתחת, השכן שלה, מעיל, כבר שחור ולכן לא ממשיכים אליו, והיא מסתיימת.
    graph
      remove style socks, shoes, underwear, pants, belt, shirt, tie
      note tie below : $[5,6]$
      style socks, shoes, underwear, pants, belt, shirt opaque color white
      style coat opaque color black
      style tie opaque color black
    array
      | שעון | מעיל | עניבה |  |  |  |  |  |  |
      remove highlight 1 .. 1
      highlight 2 .. 2
  step : חולצה נפתחת וממשיכה לעניבה, שכבר שחורה, ואז לחגורה. החגורה רואה שהמעיל שחור, ולכן היא מסתיימת ראשונה, ואחריה החולצה.
    graph
      remove style socks, shoes, underwear, pants, belt, shirt
      note belt below : $[8,9]$
      note shirt above : $[7,10]$
      style socks, shoes, underwear, pants opaque color white
      style tie opaque color black
      style belt, shirt opaque color black
    array
      | שעון | מעיל | עניבה | חגורה | חולצה |  |  |  |  |
      remove highlight 2 .. 2
      highlight 3 .. 4
  step : מכנסיים נפתחים וממשיכים לחגורה, שכבר שחורה, ואז לנעליים. הנעליים מסתיימות ראשונות, ואחריהן המכנסיים.
    graph
      remove style socks, shoes, underwear, pants
      note shoes below : $[12,13]$
      note pants below : $[11,14]$
      style socks, underwear opaque color white
      style belt, shirt opaque color black
      style shoes, pants opaque color black
    array
      | שעון | מעיל | עניבה | חגורה | חולצה | נעליים | מכנסיים |  |  |
      remove highlight 3 .. 4
      highlight 5 .. 6
  step : גרביים נפתחים, השכן היחיד שלהם, נעליים, כבר שחור, והם מסתיימים.
    graph
      remove style socks, underwear
      note socks above : $[15,16]$
      style underwear opaque color white
      style shoes, pants opaque color black
      style socks opaque color black
    array
      | שעון | מעיל | עניבה | חגורה | חולצה | נעליים | מכנסיים | גרביים |  |
      remove highlight 5 .. 6
      highlight 7 .. 7
  step : בסוף תחתונים. שני השכנים שלהם, נעליים ומכנסיים, כבר שחורים, ולכן הם מסתיימים אחרונים.
    graph
      note underwear above : $[17,18]$
      style socks opaque color black
      style underwear opaque color black
    array
      | שעון | מעיל | עניבה | חגורה | חולצה | נעליים | מכנסיים | גרביים | תחתונים |
      remove highlight 7 .. 7
      highlight 8 .. 8
```
