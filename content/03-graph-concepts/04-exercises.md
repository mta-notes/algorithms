---
title: "תרגילים"
group: "מושגים מתורת הגרפים"
topic: 3
---

## 10.1 הדפסת כל הקשתות

**הדפסת כל הקשתות של גרף.** אני רוצה לעשות את הפעולה הכי פשוטה בעולם: לעבור על כל הגרף ולהדפיס את כל הקשתות. 

> [!אלגוריתם] אלגוריתם הדפסת כל הקשתות
> ```
> Adj[v] = השכנים של קדקוד v
>
> for each vertex v in V:
>     for each u in Adj[v]:
>         print ((v,u))
> ```

האלגוריתם טריוויאלי. זו לולאה מקוננת: אני עוברת על כל הקודקודים במערך של רשימות השכנויות, ועבור כל קודקוד אני רצה ב־for each על הרשימה המקושרת שלו, ומדפיסה את הקשת.

[!שאלה]
מה זמן הריצה כשהגרף מיוצג במטריצת שכנויות?

[!תשובה]
במטריצה זה טריוויאלי: אני עוברת על כל השורות ועל כל העמודות, כלומר על כל תא במטריצה, ולכן זמן הריצה הוא $\Theta(n^2)$. כאן לא צריך שום ניתוח מתוחכם.

[!שאלה]
מה זמן הריצה כשהגרף מיוצג ברשימות שכנויות?

[!תשובה]
יש פה שתי לולאות מקוננות. גם בקורס מבני נתונים, קצת כמו במיון דליים, ראינו שתמיד אפשר לחסום לולאות מקוננות בחסם עליון. אז בואו נתחיל.

אני יודעת שהלולאה החיצונית רצה בדיוק $n$ פעמים, אין בזה שום ספק. אבל הלולאה הפנימית משתנה מאוד: יש קודקודים שיש להם הרבה שכנים, ואז הלולאה הפנימית תרוץ הרבה זמן, ויש קודקודים שיש להם מעט שכנים, ואז היא תרוץ פחות זמן.

אם אני חוסמת, אני כמובן יכולה לכתוב $O(n^2)$. מדוע? כי לכל אחד מהקודקודים יש לכל היותר $n-1$ שכנים, ולכן הלולאה הפנימית רצה כל פעם לכל היותר $n-1$ פעמים, ובסך הכול $O(n^2)$.

אבל החסם העליון הזה גבוה מדי. בואו נחשוב, דווקא בשביל לקבל את התחושה: מה קורה כשאין בכלל קשתות? יש לי $n$ קודקודים, כולם מנותקים, ויש $n$ רכיבי קשירות. ואז הלולאה הפנימית, תראו, היא בעצם רואה null, null, null, null, וכל העלות היא בעצם $n$. וזה מאוד־מאוד רחוק מ־$n^2$. ובין $n$ לבין $n^2$, שתי פונקציות מרוחקות מאוד, יש אינסוף פונקציות: אולי זה $n \log n$, אולי $n \log^5 n$, אולי $n^{\frac{3}{2}}$. יש כל כך הרבה אפשרויות. ולכן הייתי רוצה לדייק את התשובה, ולא לתת חסם עליון של $O(n^2)$, שהוא נכון וטריוויאלי, אבל בעליל גבוה מדי למקרים מסוימים.

> [!פלשבק] פלשבק
> ראינו בקורס מבני נתונים, שבמקום לחסום בנפרד את העלות של כל פעולה (או של כל איטרציה), אפשר לסכום את העלות הכוללת לאורך כל הריצה. שיטה זו נקראת גם "ניתוח אמורטייזד" (לא קראנו לה ככה בקורס הקודם, אבל ככה היא נקראת).

אם אני מסתכלת על הלולאה הפנימית מנקודת המבט של קודקוד, לפעמים היא תרוץ הרבה פעמים ולפעמים מעט פעמים, תלוי באורך הרשימה המקושרת. אבל בואו נסתכל עליה מנקודת המבט של **קשת**. (נדבר רגע על גרף מכוון, שבו כל קשת מופיעה ברשימות פעם אחת. בגרף לא מכוון היא מופיעה פעמיים, אבל בסדר גודל זה לא משנה, אז נדבר על $m$ קשתות.)

כל קשת תודפס פעם אחת. האם היא תודפס כחלק מרשימה מקושרת ארוכה? אולי. האם היא תודפס כחלק מרשימה מקושרת קצרה? גם כן אולי. אבל אין ויכוח שבסך הכול, בכל האלגוריתם הקטן הזה, כל קשת מודפסת פעם אחת. ולכן פקודת ה־print מתבצעת בדיוק $m$ פעמים. ומצד שני, גם אם $m = 0$, עצם זה שעוברים על המערך של הרשימות המקושרות, גם אם כולן ריקות, עולה $n$. שורה תחתונה:

$$
T(n, m) = {\color{#c0392b}\Theta(n)} + {\color{#2980b9}\Theta(m)} = \Theta(n + m)
$$

(באדום המעבר על המערך, שקורה גם כשהרשימות ריקות, ובכחול ההדפסות, פעם אחת לכל קשת.) וזו התשובה הסופית: האלגוריתם הזה עולה במדויק $\Theta(n + m)$.

> [!סיבוכיות] סיבוכיות
> זמן הריצה של אלגוריתם הדפסת כל הקשתות הוא $\Theta(n^2)$ כשהגרף מיוצג במטריצת שכנויות, ו־$\Theta(n + m)$ כשהוא מיוצג ברשימות שכנויות.

---

כמו שאמרתי לכם [[03-graph-concepts/01-basic-definitions#7.4 כמה קשתות יכולות להיות בגרף?|בפרק 7.4]], בקורס שלנו יהיו שני פרמטרים, ולא רק פרמטר אחד: גם $n$ וגם $m$. הסיבוכיות של האלגוריתמים שלנו תהיה פונקציה של שני הפרמטרים. לפעמים היא תהיה $n + m$, לפעמים $n \cdot m$, לפעמים $n \log m$, מכל טוב יהיה לנו. אבל יהיו לנו שני פרמטרים. $m$ הוא מספר הקשתות, והוא יכול להיות קטן ויכול להיות גדול, ולכן הוא פרמטר בפני עצמו.

> [!הגדרה] הגדרה
> אלגוריתם שיעילותו $O(n + m)$ מוגדר כ**אלגוריתם ליניארי (Linear Algorithm)**, ביחס לגודל הקלט של הגרף.

ובעברית פשוטה: אלגוריתם כמו האלגוריתם הזה, שעובר על כל הקשתות בדיוק פעם אחת (ועל כל הקודקודים), נקרא אלגוריתם ליניארי. זו הנקודה הקריטית, והיא תלווה אותנו.

> [!אמלק] אמל"ק
> - **האלגוריתם:** עוברים על כל קודקוד, ועל רשימת השכנים שלו, ומדפיסים כל קשת.
> - **החסם הנאיבי:** $O(n^2)$, כי לכל קודקוד יש לכל היותר $n-1$ שכנים. נכון, אבל גבוה מדי.
> - **ניתוח אמורטייזד:** במקום לספור לכל קודקוד בנפרד, סופרים מנקודת המבט של הקשת: כל קשת מודפסת פעם אחת, ולכן בסך הכול $m$ הדפסות, ועוד $n$ בשביל המעבר על המערך. סך הכול $\Theta(n + m)$.
> - **אלגוריתם ליניארי:** אלגוריתם שרץ ב־$O(n + m)$, כלומר ליניארי בשני הפרמטרים.

ועכשיו תרגיל על אלגוריתם ליניארי נוסף, שגם הוא עובר על כל הקשתות. על זה בפרק הבא.

## 10.2 תרגיל: הגרף ההופכי

> [!פלשבק] פלשבק
> את ההגדרה של הגרף ההופכי $G^T$ כבר ראינו [[03-graph-concepts/02-paths-cycles-connectivity#8.6 גרפים מיוחדים|בפרק 8.6]]: לוקחים את אותם קודקודים, וכל קשת $(A, B)$ הופכת להיות הקשת $(B, A)$.

והנה שוב הגרף מהדוגמה שם:

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="432" height="155" viewBox="-10 -10 432 155" role="img"><style>.sk{--fg:var(--sk-fg,#1f1f1f);--bg:var(--sk-bg,#fff);--muted:var(--sk-muted,#6e6e6e);--line:var(--sk-line,var(--fg));--surface:var(--sk-surface,#f3f3f3);--surface-alt:var(--sk-surface-alt,#e6e6e6);--border:var(--sk-border,#8a8a8a);--accent:var(--sk-accent,#5b7bd5);--critical:var(--sk-critical,#e45756);--series:var(--sk-series-1,#4c78a8);--w:var(--sk-weight,1);--accent-2:var(--sk-accent-2,#d9731a);--accent-3:var(--sk-accent-3,#3f9a52);--accent-4:var(--sk-accent-4,#a55fb3);direction:ltr;font-family:var(--sk-font,ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace)}.sk .node{fill:var(--surface);stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .node.filled{fill:var(--accent);fill-opacity:.28;stroke:var(--accent)}.sk .node.bold,.sk .edge.bold,.sk .ann.bold{stroke-width:calc(2.8px*var(--w))}.sk .dashed{stroke-dasharray:5 3.5}.sk .label{fill:var(--fg);font-size:14px}.sk .edge{fill:none;stroke:var(--line);stroke-width:calc(1.4px*var(--w))}.sk .head{fill:var(--line)}.sk .ah{fill:var(--accent)}.sk .elabel,.sk .note{fill:var(--fg);font-size:12px;paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}.sk .note{fill:var(--muted)}.sk .faded{opacity:.28}.sk .hl{fill:var(--accent);fill-opacity:.2;stroke:none}.sk .hls{fill:none;stroke:var(--accent);stroke-opacity:.2;stroke-linecap:round;stroke-linejoin:round}.sk .group{fill:none;stroke:var(--accent);stroke-width:calc(1.2px*var(--w));stroke-dasharray:5 4}.sk .group.solid{stroke-dasharray:none}.sk .ptrbox{fill:var(--surface-alt);stroke:var(--accent);stroke-width:calc(1.2px*var(--w))}.sk .ptrbox.bold{stroke-width:calc(2.4px*var(--w))}.sk .ptrtext{fill:var(--fg);font-size:12px}.sk .ptrtext.bold{font-weight:700}.sk .ann{fill:none;stroke:var(--accent);stroke-width:calc(1.3px*var(--w))}.sk .flow{fill:none;stroke:var(--accent);stroke-width:calc(1.3px*var(--w));stroke-dasharray:4 3}.sk .flow.solid{stroke-dasharray:none}.sk .flow.bold{stroke-width:calc(2.6px*var(--w))}.sk .cross{stroke:var(--critical);stroke-width:calc(2.6px*var(--w));stroke-linecap:round}.sk .cross.bold{stroke-width:calc(4px*var(--w))}.sk .cross.col{stroke:var(--accent)}.sk .leader{stroke:var(--muted);stroke-width:calc(1.2px*var(--w));stroke-dasharray:1.5 3}.sk .title{fill:var(--fg);font-size:13px;font-weight:600}.sk .label.bold{font-weight:700}.sk .label.ul{text-decoration:underline}.sk .node.red{fill:var(--critical);stroke:var(--critical)}.sk .node.black{fill:var(--fg);stroke:var(--fg)}.sk .label.inv{fill:var(--bg)}.sk .node.red.filled,.sk .node.black.filled{fill-opacity:1;stroke:var(--accent);stroke-width:calc(3.2px*var(--w))}.sk .node.opaque.lit{stroke-width:calc(3.2px*var(--w))}.sk .label.ink-dark{fill:#1f1f1f}.sk .label.ink-light{fill:#ffffff}.sk .cellfill{fill:var(--accent);fill-opacity:.22}.sk .hatchline{stroke:var(--accent);stroke-width:1.1;opacity:.7}.sk .k2{--accent:var(--accent-2)}.sk .hatchline.h2{stroke:var(--accent-2)}.sk .k3{--accent:var(--accent-3)}.sk .hatchline.h3{stroke:var(--accent-3)}.sk .k4{--accent:var(--accent-4)}.sk .hatchline.h4{stroke:var(--accent-4)}.sk .k5{--accent:var(--critical)}.sk .k6{--accent:var(--fg)}.sk .k1 .note,.sk .k2 .note,.sk .k3 .note,.sk .k4 .note,.sk .k5 .note,.sk .k6 .note,.sk .kx .note{fill:var(--accent)}.sk .k1 .notebox,.sk .k2 .notebox,.sk .k3 .notebox,.sk .k4 .notebox,.sk .kx .notebox{stroke:var(--accent)}.sk .edge.col{stroke:var(--accent)}.sk .head.col{fill:var(--accent)}.sk .label.tc{fill:var(--accent)}.sk .grid{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w))}.sk .sep{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w))}.sk .sep.bold{stroke-width:calc(2.2px*var(--w))}.sk .frame{fill:none;stroke:var(--line);stroke-width:calc(2.2px*var(--w))}.sk .hdr{fill:var(--surface-alt);fill-opacity:.7;stroke:none}.sk .tabbg{fill:var(--bg);stroke:none}.sk .act{fill:var(--surface-alt);stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .seg{fill:none;stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .dbl{fill:none;stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .cap{fill:var(--line);stroke:var(--line);stroke-width:calc(1.5px*var(--w))}.sk .cap.open{fill:var(--bg)}.sk .label.bl{font-size:11px}.sk .group.bold{stroke-width:calc(2.6px*var(--w))}.sk .notebox{fill:var(--bg);stroke:var(--border);stroke-width:calc(1.1px*var(--w));stroke-dasharray:4 3}.sk .idx{fill:var(--muted);font-size:10px}.sk .axis{fill:none;stroke:var(--line);stroke-width:calc(1.3px*var(--w))}.sk .dot{fill:var(--series)}.sk .dot.pt{fill:var(--fg)}.sk .k1 .dot,.sk .k2 .dot,.sk .k3 .dot,.sk .k4 .dot,.sk .k5 .dot,.sk .k6 .dot,.sk .kx .dot{fill:var(--accent)}.sk .label.pl{font-size:12px}.sk .cv{fill:none;stroke:var(--accent);stroke-width:calc(2.2px*var(--w));stroke-linejoin:round;stroke-linecap:round}.sk .legend{fill:var(--bg);stroke:var(--border);stroke-width:calc(1px*var(--w))}.sk .shp{fill:none;stroke:var(--line);stroke-width:calc(1.5px*var(--w));stroke-linejoin:round}.sk .shpf{fill:var(--series);fill-opacity:.18;stroke:none}.sk .k1 .shp,.sk .k2 .shp,.sk .k3 .shp,.sk .k4 .shp,.sk .kx .shp{stroke:var(--accent)}.sk .k1 .shpf,.sk .k2 .shpf,.sk .k3 .shpf,.sk .k4 .shpf,.sk .kx .shpf{fill:var(--accent)}.sk .gl{fill:none;stroke:var(--border);stroke-opacity:.45;stroke-width:calc(1px*var(--w))}.sk .vline{fill:none;stroke:var(--accent);stroke-width:calc(1.8px*var(--w))}.sk .node.bar{fill:var(--series);fill-opacity:.4;stroke:var(--series)}.sk .node.bar.filled{fill:var(--accent);fill-opacity:.4;stroke:var(--accent)}.sk .node.hatched{fill-opacity:1}.sk .edge.series{stroke:var(--series);stroke-width:calc(2px*var(--w))}.sk .ofill{fill:var(--surface)}.sk .ofill.filled{fill:var(--accent);fill-opacity:.22}.sk .node.oline{fill:none}.sk .head.hollow{fill:var(--bg);stroke:var(--line);stroke-width:calc(1.4px*var(--w));stroke-linejoin:round}.sk .head.open{fill:none;stroke:var(--line);stroke-width:calc(1.4px*var(--w));stroke-linejoin:round;stroke-linecap:round}.sk .head.hollow.col,.sk .head.open.col{stroke:var(--accent)}.sk .head.hollow.col{fill:var(--bg)}.sk .pdot{fill:var(--line)}.sk .pdot.col{fill:var(--accent)}.sk .label.it{font-style:italic}.sk .label.sm{font-size:13px}.sk .label.xs{font-size:11px}.sk .ty{fill:var(--accent-4)}.sk .mu{fill:var(--muted)}.sk .vp{fill:var(--accent-3)}.sk .vm{fill:var(--critical)}.sk .vh{fill:var(--accent-2)}.sk .otype{fill:var(--accent-4);font-size:10px}.sk .otitle{fill:var(--fg);font-size:12px;font-weight:600}.sk .fname{fill:var(--muted);font-size:12px}.sk .vname{fill:var(--fg);font-size:13px}.sk .old{fill:var(--muted);text-decoration:line-through}.sk .divider{fill:none;stroke:var(--border);stroke-width:calc(1px*var(--w));stroke-dasharray:3 3}.sk .region{fill:var(--fg);font-size:13px;font-weight:700}.sk .marker{fill:var(--accent-4);fill-opacity:.28}.sk .sep{fill:none;stroke:var(--border);stroke-width:calc(1.2px*var(--w))}.sk .sframe{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w));stroke-dasharray:5 4}</style><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(17 43.3)"><path class="edge" d="M62.4,13.3L17.9,56.6"/><path class="head" d="M13.6,60.7L16.8,52.6L21.9,57.7Z"/><path class="edge" d="M89.6,13.3L134.1,56.6"/><path class="head" d="M138.4,60.7L130.1,57.7L135.2,52.6Z"/><path class="edge" d="M19,74L127,74"/><path class="head" d="M133,74L125,77.6L125,70.4Z"/></g><g transform="translate(243 43.3)"><path class="edge" d="M13.6,60.7L58.1,17.4"/><path class="head" d="M62.4,13.3L59.2,21.4L54.1,16.3Z"/><path class="edge" d="M138.4,60.7L93.9,17.4"/><path class="head" d="M89.6,13.3L97.9,16.3L92.8,21.4Z"/><path class="edge" d="M133,74L25,74"/><path class="head" d="M19,74L27,70.4L27,77.6Z"/></g></g><g class="sk-node"><g transform="translate(17 43.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">C</text></g><g transform="translate(243 43.3)"><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">B</text><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">A</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">C</text></g></g><g class="sk-fg"><g transform="translate(17 43.3)"><text class="title" direction="rtl" text-anchor="start"><tspan x="169" y="-35.1" dy=".35em">הגרף G</tspan></text></g><g transform="translate(243 43.3)"><text class="title" direction="rtl" text-anchor="start"><tspan x="169" y="-35.1" dy=".35em">הגרף ההופכי</tspan></text></g></g></svg></figure>

[!שאלה]
כתבו אלגוריתם יעיל ככל האפשר, שמקבל גרף מכוון $G$ ברשימות שכנויות (ברשימות שכנויות, לא במטריצה!), ובונה ממנו את $G^T$, גם הוא ברשימות שכנויות. מה הסיבוכיות שלו?

[!תשובה]
הרעיון הוא כזה. האלגוריתם מקבל את הגרף כרשימות שכנויות, כלומר משהו כמו `Adj`: מערך בגודל $n$ של רשימות מקושרות, אחת לכל אחד מ־$n$ הקודקודים.

1. קודם כול הוא מקצה מערך של רשימות, נקרא לו $B$, בגודל $n$. זה מערך של $n$ רשימות ריקות, ואותו בסוף אחזיר.
2. עכשיו אני עושה משהו דומה למה שראינו בקטע הקוד [[#10.1 הדפסת כל הקשתות|מפרק 10.1]]: לכל קודקוד $i$, אני עוברת על הרשימה המקושרת שלו, `Adj[i]`. לכל $j$ ברשימה הזו יש בגרף המקורי את הקשת $(i, j)$, ובגרף ההופכי היא הופכת לקשת $(j, i)$. ולכן אני מוסיפה את $i$ לרשימה $B[j]$.
3. בסוף אני מחזירה את המערך $B$.

> [!אלגוריתם] אלגוריתם BUILD-TRANSPOSE(Adj)
> **קלט:** גרף מכוון $G$, ברשימות שכנויות `Adj`.
> **פלט:** הגרף ההופכי $G^T$, ברשימות שכנויות.
>
> ```
> BUILD-TRANSPOSE(Adj)
>     B <- array of n empty lists
>     for each i in V:
>         for each j in Adj[i]:
>             add i to B[j]  // the edge (i,j) becomes (j,i)
>     return B
> ```

ועכשיו הסיבוכיות. עצם העובדה שבניתי את המערך $B$ כבר עלתה לי בדיוק $n$, גם אם אין בכלל קשתות. גם אם הלולאה על `Adj[i]` לא עושה כלום, כי כל הרשימות ריקות, null, null, null, זה עדיין עלה לי $n$. ופעולות ההוספה: כמה קשתות אני מוסיפה? באמורטייזד, זה עלה לי $m$. ולכן העלות הכוללת היא:

$$
T(n, m) = {\color{#c0392b}\Theta(n)} + {\color{#2980b9}\Theta(m)} = \Theta(n + m)
$$

(באדום הקצאת המערך $B$ והמעבר על המערך `Adj`, ובכחול הוספת הקשתות.) ומן הסתם אי־אפשר לעשות יותר טוב, כי חייבים לעבור על כל הקודקודים ועל כל הקשתות של הגרף המקורי $G$.

> [!סיבוכיות] סיבוכיות
> זמן הריצה של אלגוריתם BUILD-TRANSPOSE(Adj) הוא $\Theta(n + m)$.

[!שאלה]
ומה הסיבוכיות אם $G$ מיוצג במטריצת שכנויות?

[!תשובה]
במטריצה, הקשת $(i,j)$ של $G$ היא הקשת $(j,i)$ של $G^T$, ולכן המטריצה של $G^T$ היא המטריצה המשוחלפת (transpose) של המטריצה של $G$: $G^T[i,j] = G[j,i]$. כדי לבנות אותה צריך למלא את כל $n^2$ התאים, ולכן זה $\Theta(n^2)$.

ועכשיו הוכחה, שנצטרך מיד. על זה בפרק הבא.

## 10.3 תרגיל: בכל DAG יש מקור

> [!טענה] טענה: בכל DAG יש מקור
> בכל גרף **מכוון** חסר מעגלים (DAG) יש לפחות קודקוד אחד שדרגת הכניסה שלו היא 0, כלומר מקור.

ובעברית פשוטה: לא משנה איך נראה ה־DAG, תמיד יש בו לפחות קודקוד אחד שאף קשת לא נכנסת אליו.

> [!הוכחה] הוכחה
> **הנחת השלילה.** קודם כול, בואו ננסח נכון את הנחת השלילה. הטענה אמרה שבכל גרף מכוון חסר מעגלים יש לפחות מקור אחד. השלילה שלה היא שיש איזשהו גרף מכוון חסר מעגלים שאין בו אף מקור. אז נניח בשלילה ש־$G$ הוא גרף מכוון חסר מעגלים, ללא מקור. מכאן אנחנו רוצים להגיע לסתירה.
>
> **הקודקוד הראשון.** נתבונן באותו גרף, שעל דרך השלילה הנחנו את קיומו, ונבחר בו קודקוד כלשהו (באמת לא חשוב איזה). נקרא לו $v_0$, כי ככה יותר נוח. בגרף הזה אף קודקוד אינו מקור, ולכן גם $v_0$ אינו מקור: $d_{in}(v_0) \ne 0$. (על דרגת היציאה אין לי מה להגיד, היא בכלל לא רלוונטית כאן.) ומכיוון שדרגת הכניסה של $v_0$ חיובית, קיים קודקוד $v_1$, כך שהקשת $(v_1, v_0)$ קיימת.
>
> **הטיעון החוזר.** גם $v_1$ אינו מקור, כי אף קודקוד אינו מקור. לכן קיים $v_2$, והקשת $(v_2, v_1)$ קיימת. ואפשר להמשיך: $v_2$ אינו מקור, ולכן יש $v_3$; $v_3$ אינו מקור, ולכן יש $v_4$; וכן הלאה.
>
> **הסופיות.** עד מתי אפשר לחזור על הטיעון הזה, כשבכל פעם מגיעים לקודקוד **חדש**, שלא הוזכר קודם? כלומר, $v_{15}$ שונה מ־$v_0, \ldots, v_{14}$, ו־$v_{16}$ שונה מ־$v_0, \ldots, v_{15}$, ולא פתאום $v_{70}$ הוא גם $v_{13}$. מכיוון שמספר הקודקודים בגרף סופי, אי־אפשר לחזור על הטיעון הזה עם קודקודים חדשים אינסוף פעמים. בשלב סופי כלשהו (ולא אכפת לי מתי) ניאלץ להגיע לקודקוד $v_j$ שכבר הוזכר קודם בשרשרת הטיעונים בשם $v_i$, כלומר $v_j = v_i$ עבור איזשהו $i < j$.
>
> **הסתירה.** איזה מסלול קיבלנו? הקשתות $(v_j, v_{j-1}), \ldots, (v_{i+1}, v_i)$ יוצרות את המסלול:
>
> $$
> v_j \rightarrow v_{j-1} \rightarrow \cdots \rightarrow v_{i+1} \rightarrow v_i
> $$
>
> ומכיוון ש־$v_j$ ו־$v_i$ הם אותו קודקוד, זה מסלול שהקודקוד הראשון והאחרון בו זהים, כלומר מעגל. וזו סתירה לכך שבגרף אין מעגלים.

> [!אמלק] אמל"ק
> - **הדפסת כל הקשתות:** $\Theta(n^2)$ במטריצה, ו־$\Theta(n + m)$ ברשימות, בזכות ניתוח אמורטייזד: כל קשת מטופלת פעם אחת, ועוד $n$ בשביל המערך.
> - **אלגוריתם ליניארי:** אלגוריתם שרץ ב־$O(n + m)$, כלומר ליניארי בשני הפרמטרים.
> - **הגרף ההופכי:** ברשימות שכנויות בונים אותו ב־$\Theta(n + m)$: עוברים על כל קשת $(i,j)$ ומוסיפים את $i$ לרשימה של $j$. במטריצה זו שחלוף, ולכן $\Theta(n^2)$.
> - **בכל DAG יש מקור:** בהנחת השלילה הולכים אחורה לאורך קשתות נכנסות. בגרף סופי חייבים לחזור על קודקוד, וזה מעגל.

ואת הטענה הזו, שבכל DAG יש מקור, נצטרך מיד, בבעיה הראשונה שנפתור בקורס: מיון טופולוגי, [[04-topological-sort/01-the-problem|בנושא 4]].
