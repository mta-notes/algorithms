```sketchbit
column
  gap 30
  step : האתחול: $d[s]=0$, כל השאר אינסוף, ואין הורים. מותר לשיטה להתחיל מכל קשת, אז נתחיל דווקא מקשתות שעדיין לא יכולות לעשות כלום.
    graph
      s -> a : 1
      a -> b : 2
      b -> s : -10
      layout grid
        .  a  .
        s  .  b
    matrix
      $0$ $\infty$ $\infty$
      - - -
      cols [s, a, b]
      rows [d, p]
      headers plain
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(a,b)$:\nבודקים אם $a$ יכול לשפר את $b$, אבל עדיין לא הגענו אל $a$ בכלל.\n $\infty+2=\infty\ge\infty$\nלא משפר: אינסוף לא משפר אינסוף. אסור לחזור לקשת הזו עד שמשהו ישתפר.
    graph
      style a -> b dashed color red text-color red
    matrix
      remove highlight (0,0)
      remove highlight (1,0)
  step : Relax על $(b,s)$:\nבודקים אם $b$ יכול לשפר את $s$, אבל גם אל $b$ עדיין לא הגענו.\n $\infty-10=\infty\ge0$\nלא משפר, ועכשיו גם הקשת הזו אסורה עד שמשהו ישתפר.
    graph
      style b -> s dashed color red text-color red
  step : Relax על $(s,a)$:\nשתי הקשתות הקודמות כבר החזירו false, ולכן אסור לחזור אליהן, ו־$(s,a)$ היא הקשת היחידה שנשארה. והיא באמת משפרת, כי $s$ הוא הקודקוד היחיד שיש לו ערך.\n $0+1=1<\infty$\nמשפר: $d[a]=1$, $p[a]=s$. יצא true, והכול נפתח מחדש.
    graph
      remove style a -> b, b -> s
      style s -> a bold color green text-color green
    matrix
      (d,a) = $1$
      (p,a) = s
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\nעכשיו ל־$a$ יש ערך, אז הקשת $(a,b)$, שקודם לא עשתה כלום, חוזרת למשחק (מותר, כי היה שיפור).\n $1+2=3<\infty$\nמשפר: $d[b]=3$, $p[b]=a$.
    graph
      style a -> b bold color green text-color green
    matrix
      (d,b) = $3$
      (p,b) = a
      remove highlight (0,1)
      remove highlight (1,1)
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,s)$:\nגם ל־$b$ יש עכשיו ערך, והקשת $(b,s)$ סוגרת את המעגל חזרה אל $s$. בודקים אם המסלול $s,a,b,s$ קל מה־0 שהיה ל־$s$ מההתחלה.\n $3-10=-7<0$\nמשפר: $d[s]=-7$, $p[s]=b$. אפילו $s$ השתפר!
    graph
      style b -> s bold color green text-color green
    matrix
      (d,s) = $-7$
      (p,s) = b
      remove highlight (0,2)
      remove highlight (1,2)
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(s,a)$:\nהערך של $s$ ירד, אז $(s,a)$ שוב יכולה לשפר את $a$.\n $-7+1=-6<1$\nמשפר: $d[a]=-6$, $p[a]=s$.
    matrix
      (d,a) = $-6$
      remove highlight (0,0)
      remove highlight (1,0)
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : Relax על $(a,b)$:\nהערך של $a$ ירד, אז $(a,b)$ שוב יכולה לשפר את $b$.\n $-6+2=-4<3$\nמשפר: $d[b]=-4$, $p[b]=a$.
    matrix
      (d,b) = $-4$
      remove highlight (0,1)
      remove highlight (1,1)
      highlight (0,2) color orange
      highlight (1,2) color orange
  step : Relax על $(b,s)$:\nהערך של $b$ ירד, אז $(b,s)$ שוב יכולה לשפר את $s$, והפעם מ־$-7$.\n $-4-10=-14<-7$\nמשפר: $d[s]=-14$, $p[s]=b$. סגרנו עוד סיבוב שלם סביב המעגל.
    matrix
      (d,s) = $-14$
      remove highlight (0,2)
      remove highlight (1,2)
      highlight (0,0) color orange
      highlight (1,0) color orange
  step : Relax על $(s,a)$:\nהערך של $s$ ירד שוב, אז $(s,a)$ שוב משפרת.\n $-14+1=-13<-6$\nמשפר: $d[a]=-13$, $p[a]=s$.
    matrix
      (d,a) = $-13$
      remove highlight (0,0)
      remove highlight (1,0)
      highlight (0,1) color orange
      highlight (1,1) color orange
  step : וכך הלאה: $d[a]$ ימשיך ל־$-20$, אחר כך ל־$-27$, וכל Relax במעגל ימשיך לשפר. השיטה לא עוצרת לעולם.
    graph
      style s, a, b color red
    matrix
      remove highlight (0,1)
      remove highlight (1,1)
```
