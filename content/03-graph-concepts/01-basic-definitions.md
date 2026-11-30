---
title: "ההגדרות הבסיסיות"
group: "מושגים מתורת הגרפים"
topic: 3
---

## 7.1 למה גרפים?

כמו שאמרתי [[01-algorithms/01-problems-and-algorithms#1.3 הצעדים בפתרון בעיה|בנושא 1, בפרק 1.3]], הרבה מאוד פעמים המודל המתמטי שלנו יהיה גרף. רוב־רובם של האלגוריתמים שנראה בקורס ימודלו לגרפים, כי גרפים הם יצור מתמטי מופלא וקסום, שיכול למדל כל כך הרבה דברים. למדתם עליהם ברמה כלשהי במתמטיקה בדידה, ועכשיו אתם הולכים להתעסק בהם כל הסמסטר.

למשל, אם אני חושבת על Waze, ברור שאני יכולה לייצג בגרף את הבעיה של המרחקים, כלומר לתת מסלול מהיר מנקודה לנקודה: הנקודות יהיו קודקודים, והכבישים יהיו קשתות. ובגלל זה אנחנו שמים בקורס הזה דגש על גרפים.

אני אעבור בזריזות על מושגים שמוכרים לכם. הם פשוטים מאוד, לא מסובכים, אבל צריך להפנים אותם לפני שממשיכים. אם אתם נתקלים במושג שאתם לא מכירים, תעצרו ותגידו: "רגע־רגע־רגע, את זה לא למדנו בחיים". ובכלל, אני ממליצה לכם בחום לעבור על הפרקים האלה ולוודא שאתם מבינים את כל המושגים, כי זה הלחם והחמאה שלנו.

נתחיל מהבסיס: מה זה בכלל גרף, ומה ההבדל בין גרף מכוון לגרף לא מכוון.

## 7.2 גרף מכוון וגרף לא מכוון

[[#7.1 למה גרפים?|בפרק הקודם]] ראינו למה גרפים כל כך חשובים לנו. עכשיו בואו נגדיר אותם.

> [!הגדרה] הגדרה
> **גרף (Graph)** $G$ מוגדר כזוג סדור $G = (V, E)$, כאשר:
> - $V$ היא קבוצת **הקודקודים** (Vertices), נקראים גם **צמתים (Nodes)**.
> - $E$ היא קבוצת **הקשתות**  (Edges), לפעמים קוראים להן גם **צלעות** (edges).
>
> קבוצת הקשתות קובעת אילו מבין זוגות הקודקודים מחוברים בקשת.

ובעברית פשוטה: גרף הוא אוסף של נקודות (הקודקודים), ושל קווים שמחברים חלק מהן (הקשתות).

אנחנו מבחינים בין שני סוגים של גרפים. חלק מהגרפים יהיו **מכוונים**, בדומה לכביש חד־סטרי: אני יודעת מאיפה לאיפה אני נוסעת. וחלק יהיו **לא מכוונים**, כמו כביש דו־סטרי. בגרף לא מכוון נהוג לקרוא לקשת **צלע**, ובגרף מכוון קוראים לה **קשת**, אבל אני ממש־ממש לא מקפידה על החלוקה הזו.

___

> [!הגדרה] גרף מכוון
> בגרף **מכוון (Directed Graph)** מתקיים $E \subseteq V \times V$, כלומר יש חשיבות לסדר הקודקודים בקשתות. $E$ מכילה זוגות סדורים של קודקודים.
>
> - בגרף מכוון, $(u, v) \ne (v, u)$: אלו קשתות שונות.
> - ייתכן גם קשת עצמית, $(v, v)$.

> [!הגדרה] קשתות אנטי־מקבילות
> שתי קשתות $(u, v)$ ו־$(v, u)$ בגרף מכוון נקראות **קשתות אנטי־מקבילות (Anti-parallel Edges)**.

> [!הגדרה] שכן בגרף מכוון
> בגרף מכוון, $v$ הוא **שכן (Neighbor)** של $u$ אם יש קשת מ־$u$ אל $v$.

ובעברית פשוטה: בגרף מכוון לכל קשת יש כיוון, והכיוון משנה. הקשת $(u, v)$ והקשת $(v, u)$ הן שתי קשתות שונות לחלוטין, כמו שיש איילון צפון ואיילון דרום: זה לא אותו דבר, וזה שיש איילון צפון לא אומר שיש גם איילון דרום. אלו שתי קשתות שונות, שנותנות אינפורמציה שונה. וגם שכנות היא עניין של כיוון: שכן שלי הוא מישהו שאני יכולה להגיע אליו באמצעות קשת. אם $v$ שכן של $u$, זה לא אומר ש־$u$ שכן של $v$.

(למקרה שתהיתם לעצמכם: אם זו ההגדרה של קשתות **אנטי־מקבילות**, אז מה זה בעצם קשתות **מקבילות**? קשתות מקבילות (Parallel Edges) הן שתי קשתות או יותר שיוצאות מאותו קודקוד ונכנסות לאותו קודקוד, כלומר מחברות את אותם שני קודקודים ובאותו כיוון. בקורס הזה לא נעסוק בהן).

בואו נראה דוגמה לגרף מכוון:

$$
V = \lbrace a, b, c, d, e, f, h, i, j, k \rbrace
$$

$$
E = \lbrace (a,b), (a,c), (b,c), (c,d), (d,c), (i,h), (i,j), (h,j), (e,f), (k,k) \rbrace
$$

(אנחנו יודעים שמדובר על גרף מכוון, כי $E$ היא קבוצה של **זוגות סדורים**).

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="302" height="276" viewBox="-141.2 -27 302 276" role="img"><style>.sk{--fg:var(--sk-fg,#1f1f1f);--bg:var(--sk-bg,#fff);--muted:var(--sk-muted,#6e6e6e);--line:var(--sk-line,var(--fg));--surface:var(--sk-surface,#f3f3f3);--surface-alt:var(--sk-surface-alt,#e6e6e6);--border:var(--sk-border,#8a8a8a);--accent:var(--sk-accent,#5b7bd5);--critical:var(--sk-critical,#e45756);--series:var(--sk-series-1,#4c78a8);--w:var(--sk-weight,1);--accent-2:var(--sk-accent-2,#d9731a);--accent-3:var(--sk-accent-3,#3f9a52);--accent-4:var(--sk-accent-4,#a55fb3);direction:ltr;font-family:var(--sk-font,ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace)}.sk .node{fill:var(--surface);stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .node.filled{fill:var(--accent);fill-opacity:.28;stroke:var(--accent)}.sk .node.bold,.sk .edge.bold,.sk .ann.bold{stroke-width:calc(2.8px*var(--w))}.sk .dashed{stroke-dasharray:5 3.5}.sk .label{fill:var(--fg);font-size:14px}.sk .edge{fill:none;stroke:var(--line);stroke-width:calc(1.4px*var(--w))}.sk .head{fill:var(--line)}.sk .ah{fill:var(--accent)}.sk .elabel,.sk .note{fill:var(--fg);font-size:12px;paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}.sk .note{fill:var(--muted)}.sk .faded{opacity:.28}.sk .hl{fill:var(--accent);fill-opacity:.2;stroke:none}.sk .hls{fill:none;stroke:var(--accent);stroke-opacity:.2;stroke-linecap:round;stroke-linejoin:round}.sk .group{fill:none;stroke:var(--accent);stroke-width:calc(1.2px*var(--w));stroke-dasharray:5 4}.sk .group.solid{stroke-dasharray:none}.sk .ptrbox{fill:var(--surface-alt);stroke:var(--accent);stroke-width:calc(1.2px*var(--w))}.sk .ptrbox.bold{stroke-width:calc(2.4px*var(--w))}.sk .ptrtext{fill:var(--fg);font-size:12px}.sk .ptrtext.bold{font-weight:700}.sk .ann{fill:none;stroke:var(--accent);stroke-width:calc(1.3px*var(--w))}.sk .flow{fill:none;stroke:var(--accent);stroke-width:calc(1.3px*var(--w));stroke-dasharray:4 3}.sk .flow.solid{stroke-dasharray:none}.sk .flow.bold{stroke-width:calc(2.6px*var(--w))}.sk .cross{stroke:var(--critical);stroke-width:calc(2.6px*var(--w));stroke-linecap:round}.sk .cross.bold{stroke-width:calc(4px*var(--w))}.sk .cross.col{stroke:var(--accent)}.sk .leader{stroke:var(--muted);stroke-width:calc(1.2px*var(--w));stroke-dasharray:1.5 3}.sk .title{fill:var(--fg);font-size:13px;font-weight:600}.sk .label.bold{font-weight:700}.sk .label.ul{text-decoration:underline}.sk .node.red{fill:var(--critical);stroke:var(--critical)}.sk .node.black{fill:var(--fg);stroke:var(--fg)}.sk .label.inv{fill:var(--bg)}.sk .node.red.filled,.sk .node.black.filled{fill-opacity:1;stroke:var(--accent);stroke-width:calc(3.2px*var(--w))}.sk .node.opaque.lit{stroke-width:calc(3.2px*var(--w))}.sk .label.ink-dark{fill:#1f1f1f}.sk .label.ink-light{fill:#ffffff}.sk .cellfill{fill:var(--accent);fill-opacity:.22}.sk .hatchline{stroke:var(--accent);stroke-width:1.1;opacity:.7}.sk .k2{--accent:var(--accent-2)}.sk .hatchline.h2{stroke:var(--accent-2)}.sk .k3{--accent:var(--accent-3)}.sk .hatchline.h3{stroke:var(--accent-3)}.sk .k4{--accent:var(--accent-4)}.sk .hatchline.h4{stroke:var(--accent-4)}.sk .k5{--accent:var(--critical)}.sk .k6{--accent:var(--fg)}.sk .k1 .note,.sk .k2 .note,.sk .k3 .note,.sk .k4 .note,.sk .k5 .note,.sk .k6 .note,.sk .kx .note{fill:var(--accent)}.sk .k1 .notebox,.sk .k2 .notebox,.sk .k3 .notebox,.sk .k4 .notebox,.sk .kx .notebox{stroke:var(--accent)}.sk .edge.col{stroke:var(--accent)}.sk .head.col{fill:var(--accent)}.sk .label.tc{fill:var(--accent)}.sk .grid{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w))}.sk .sep{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w))}.sk .sep.bold{stroke-width:calc(2.2px*var(--w))}.sk .frame{fill:none;stroke:var(--line);stroke-width:calc(2.2px*var(--w))}.sk .hdr{fill:var(--surface-alt);fill-opacity:.7;stroke:none}.sk .tabbg{fill:var(--bg);stroke:none}.sk .act{fill:var(--surface-alt);stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .seg{fill:none;stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .dbl{fill:none;stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .cap{fill:var(--line);stroke:var(--line);stroke-width:calc(1.5px*var(--w))}.sk .cap.open{fill:var(--bg)}.sk .label.bl{font-size:11px}.sk .group.bold{stroke-width:calc(2.6px*var(--w))}.sk .notebox{fill:var(--bg);stroke:var(--border);stroke-width:calc(1.1px*var(--w));stroke-dasharray:4 3}.sk .idx{fill:var(--muted);font-size:10px}.sk .axis{fill:none;stroke:var(--line);stroke-width:calc(1.3px*var(--w))}.sk .dot{fill:var(--series)}.sk .dot.pt{fill:var(--fg)}.sk .k1 .dot,.sk .k2 .dot,.sk .k3 .dot,.sk .k4 .dot,.sk .k5 .dot,.sk .k6 .dot,.sk .kx .dot{fill:var(--accent)}.sk .label.pl{font-size:12px}.sk .cv{fill:none;stroke:var(--accent);stroke-width:calc(2.2px*var(--w));stroke-linejoin:round;stroke-linecap:round}.sk .legend{fill:var(--bg);stroke:var(--border);stroke-width:calc(1px*var(--w))}.sk .shp{fill:none;stroke:var(--line);stroke-width:calc(1.5px*var(--w));stroke-linejoin:round}.sk .shpf{fill:var(--series);fill-opacity:.18;stroke:none}.sk .k1 .shp,.sk .k2 .shp,.sk .k3 .shp,.sk .k4 .shp,.sk .kx .shp{stroke:var(--accent)}.sk .k1 .shpf,.sk .k2 .shpf,.sk .k3 .shpf,.sk .k4 .shpf,.sk .kx .shpf{fill:var(--accent)}.sk .gl{fill:none;stroke:var(--border);stroke-opacity:.45;stroke-width:calc(1px*var(--w))}.sk .vline{fill:none;stroke:var(--accent);stroke-width:calc(1.8px*var(--w))}.sk .node.bar{fill:var(--series);fill-opacity:.4;stroke:var(--series)}.sk .node.bar.filled{fill:var(--accent);fill-opacity:.4;stroke:var(--accent)}.sk .node.hatched{fill-opacity:1}.sk .edge.series{stroke:var(--series);stroke-width:calc(2px*var(--w))}.sk .ofill{fill:var(--surface)}.sk .ofill.filled{fill:var(--accent);fill-opacity:.22}.sk .node.oline{fill:none}.sk .head.hollow{fill:var(--bg);stroke:var(--line);stroke-width:calc(1.4px*var(--w));stroke-linejoin:round}.sk .head.open{fill:none;stroke:var(--line);stroke-width:calc(1.4px*var(--w));stroke-linejoin:round;stroke-linecap:round}.sk .head.hollow.col,.sk .head.open.col{stroke:var(--accent)}.sk .head.hollow.col{fill:var(--bg)}.sk .pdot{fill:var(--line)}.sk .pdot.col{fill:var(--accent)}.sk .label.it{font-style:italic}.sk .label.sm{font-size:13px}.sk .label.xs{font-size:11px}.sk .ty{fill:var(--accent-4)}.sk .mu{fill:var(--muted)}.sk .vp{fill:var(--accent-3)}.sk .vm{fill:var(--critical)}.sk .vh{fill:var(--accent-2)}.sk .otype{fill:var(--accent-4);font-size:10px}.sk .otitle{fill:var(--fg);font-size:12px;font-weight:600}.sk .fname{fill:var(--muted);font-size:12px}.sk .vname{fill:var(--fg);font-size:13px}.sk .old{fill:var(--muted);text-decoration:line-through}.sk .divider{fill:none;stroke:var(--border);stroke-width:calc(1px*var(--w));stroke-dasharray:3 3}.sk .region{fill:var(--fg);font-size:13px;font-weight:700}.sk .marker{fill:var(--accent-4);fill-opacity:.28}.sk .sep{fill:none;stroke:var(--border);stroke-width:calc(1.2px*var(--w))}.sk .sframe{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w));stroke-dasharray:5 4}</style><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M-114,19L-114,49"/><path class="head" d="M-114,55L-117.6,47L-110.4,47Z"/><path class="edge" d="M-103.1,15.5Q-62,74 -99.6,127.5"/><path class="head" d="M-103.1,132.5L-101.4,123.8L-95.5,128Z"/><path class="edge" d="M-114,93L-114,123"/><path class="head" d="M-114,129L-117.6,121L-110.4,121Z"/><path class="edge" d="M-124.3,163.9Q-138,185 -127.6,201"/><path class="head" d="M-124.3,206.1L-131.7,201.3L-125.7,197.4Z"/><path class="edge" d="M-103.7,206.1Q-90,185 -100.4,169"/><path class="head" d="M-103.7,163.9L-96.3,168.7L-102.3,172.6Z"/><path class="edge" d="M-38,19L-38,49"/><path class="head" d="M-38,55L-41.6,47L-34.4,47Z"/><path class="edge" d="M-27.1,15.5Q14,74 -23.6,127.5"/><path class="head" d="M-27.1,132.5L-25.4,123.8L-19.5,128Z"/><path class="edge" d="M-38,93L-38,123"/><path class="head" d="M-38,129L-41.6,121L-34.4,121Z"/><path class="edge" d="M38,19L38,49"/><path class="head" d="M38,55L34.4,47L41.6,47Z"/><path class="edge" d="M129.4,-11.2L131.4,-12.3L133.6,-13.1L136,-13.6L138.3,-13.5L140.7,-13.1L142.9,-12.3L144.9,-11.1L146.8,-9.6L148.3,-7.8L149.5,-5.7L150.3,-3.5L150.7,-1.2L150.7,1.2L150.3,3.5L149.5,5.7L148.3,7.8L146.8,9.6L144.9,11.1L142.9,12.3L140.7,13.1L138.3,13.5L136,13.6L134.9,13.4"/><path class="head" d="M129.4,11.2L138.1,10.8L135.5,17.5Z"/></g><g class="sk-node"><circle class="node" cx="-114" cy="0" r="17"/><text class="label" x="-114" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="-114" cy="74" r="17"/><text class="label" x="-114" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="-114" cy="148" r="17"/><text class="label" x="-114" y="148" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="-114" cy="222" r="17"/><text class="label" x="-114" y="222" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="-38" cy="0" r="17"/><text class="label" x="-38" y="0" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="-38" cy="74" r="17"/><text class="label" x="-38" y="74" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="-38" cy="148" r="17"/><text class="label" x="-38" y="148" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="38" cy="0" r="17"/><text class="label" x="38" y="0" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="38" cy="74" r="17"/><text class="label" x="38" y="74" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="114" cy="0" r="17"/><text class="label" x="114" y="0" dy=".35em" text-anchor="middle">k</text></g><g class="sk-fg"></g></svg></figure>

שימו לב ש־$(c,d)$ ו־$(d,c)$ הן קשתות אנטי־מקבילות, ו־$(k,k)$ היא קשת עצמית.

___

> [!הגדרה] גרף לא מכוון
> בגרף **לא מכוון (Undirected Graph)** מתקיים $E \subseteq \lbrace \lbrace u, v \rbrace \mid u \ne v \in V \rbrace$, כלומר אין חשיבות לסדר הקודקודים בקשתות. $E$ מכילה תתי־קבוצות של קודקודים בגודל 2.
>
> - בגרף לא מכוון, $(u, v)$ ו־$(v, u)$ מייצגות את אותה הקשת, שתסומן $\lbrace u, v \rbrace$.

> [!הגדרה] שכן בגרף לא מכוון
> בגרף לא מכוון, $u$ ו־$v$ הם **שכנים** אם יש קשת $\lbrace u, v \rbrace$.

ובעברית פשוטה: בגרף לא מכוון הקשת היא פשוט "חיבור" בין שני קודקודים, בלי כיוון. ולכן שכנות היא הדדית: אתה שכן שלי, משמע אני שכן שלך, כי הקשת היא בינינו, והיא לא מכוונת.

בואו נראה דוגמה לגרף לא מכוון:

$$
V = \lbrace a, b, c, d, e, f, h, i, j, k \rbrace
$$

$$
E = \lbrace \lbrace a,b \rbrace, \lbrace a,c \rbrace, \lbrace b,c \rbrace, \lbrace c,d \rbrace, \lbrace i,h \rbrace, \lbrace i,j \rbrace, \lbrace h,j \rbrace, \lbrace e,f \rbrace \rbrace
$$

(אנחנו יודעים שמדובר על גרף מכוון, כי $E$ היא קבוצה של **קבוצות**).

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="358" height="202" viewBox="-217 -27 358 202" role="img"><style>.sk{--fg:var(--sk-fg,#1f1f1f);--bg:var(--sk-bg,#fff);--muted:var(--sk-muted,#6e6e6e);--line:var(--sk-line,var(--fg));--surface:var(--sk-surface,#f3f3f3);--surface-alt:var(--sk-surface-alt,#e6e6e6);--border:var(--sk-border,#8a8a8a);--accent:var(--sk-accent,#5b7bd5);--critical:var(--sk-critical,#e45756);--series:var(--sk-series-1,#4c78a8);--w:var(--sk-weight,1);--accent-2:var(--sk-accent-2,#d9731a);--accent-3:var(--sk-accent-3,#3f9a52);--accent-4:var(--sk-accent-4,#a55fb3);direction:ltr;font-family:var(--sk-font,ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace)}.sk .node{fill:var(--surface);stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .node.filled{fill:var(--accent);fill-opacity:.28;stroke:var(--accent)}.sk .node.bold,.sk .edge.bold,.sk .ann.bold{stroke-width:calc(2.8px*var(--w))}.sk .dashed{stroke-dasharray:5 3.5}.sk .label{fill:var(--fg);font-size:14px}.sk .edge{fill:none;stroke:var(--line);stroke-width:calc(1.4px*var(--w))}.sk .head{fill:var(--line)}.sk .ah{fill:var(--accent)}.sk .elabel,.sk .note{fill:var(--fg);font-size:12px;paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}.sk .note{fill:var(--muted)}.sk .faded{opacity:.28}.sk .hl{fill:var(--accent);fill-opacity:.2;stroke:none}.sk .hls{fill:none;stroke:var(--accent);stroke-opacity:.2;stroke-linecap:round;stroke-linejoin:round}.sk .group{fill:none;stroke:var(--accent);stroke-width:calc(1.2px*var(--w));stroke-dasharray:5 4}.sk .group.solid{stroke-dasharray:none}.sk .ptrbox{fill:var(--surface-alt);stroke:var(--accent);stroke-width:calc(1.2px*var(--w))}.sk .ptrbox.bold{stroke-width:calc(2.4px*var(--w))}.sk .ptrtext{fill:var(--fg);font-size:12px}.sk .ptrtext.bold{font-weight:700}.sk .ann{fill:none;stroke:var(--accent);stroke-width:calc(1.3px*var(--w))}.sk .flow{fill:none;stroke:var(--accent);stroke-width:calc(1.3px*var(--w));stroke-dasharray:4 3}.sk .flow.solid{stroke-dasharray:none}.sk .flow.bold{stroke-width:calc(2.6px*var(--w))}.sk .cross{stroke:var(--critical);stroke-width:calc(2.6px*var(--w));stroke-linecap:round}.sk .cross.bold{stroke-width:calc(4px*var(--w))}.sk .cross.col{stroke:var(--accent)}.sk .leader{stroke:var(--muted);stroke-width:calc(1.2px*var(--w));stroke-dasharray:1.5 3}.sk .title{fill:var(--fg);font-size:13px;font-weight:600}.sk .label.bold{font-weight:700}.sk .label.ul{text-decoration:underline}.sk .node.red{fill:var(--critical);stroke:var(--critical)}.sk .node.black{fill:var(--fg);stroke:var(--fg)}.sk .label.inv{fill:var(--bg)}.sk .node.red.filled,.sk .node.black.filled{fill-opacity:1;stroke:var(--accent);stroke-width:calc(3.2px*var(--w))}.sk .node.opaque.lit{stroke-width:calc(3.2px*var(--w))}.sk .label.ink-dark{fill:#1f1f1f}.sk .label.ink-light{fill:#ffffff}.sk .cellfill{fill:var(--accent);fill-opacity:.22}.sk .hatchline{stroke:var(--accent);stroke-width:1.1;opacity:.7}.sk .k2{--accent:var(--accent-2)}.sk .hatchline.h2{stroke:var(--accent-2)}.sk .k3{--accent:var(--accent-3)}.sk .hatchline.h3{stroke:var(--accent-3)}.sk .k4{--accent:var(--accent-4)}.sk .hatchline.h4{stroke:var(--accent-4)}.sk .k5{--accent:var(--critical)}.sk .k6{--accent:var(--fg)}.sk .k1 .note,.sk .k2 .note,.sk .k3 .note,.sk .k4 .note,.sk .k5 .note,.sk .k6 .note,.sk .kx .note{fill:var(--accent)}.sk .k1 .notebox,.sk .k2 .notebox,.sk .k3 .notebox,.sk .k4 .notebox,.sk .kx .notebox{stroke:var(--accent)}.sk .edge.col{stroke:var(--accent)}.sk .head.col{fill:var(--accent)}.sk .label.tc{fill:var(--accent)}.sk .grid{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w))}.sk .sep{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w))}.sk .sep.bold{stroke-width:calc(2.2px*var(--w))}.sk .frame{fill:none;stroke:var(--line);stroke-width:calc(2.2px*var(--w))}.sk .hdr{fill:var(--surface-alt);fill-opacity:.7;stroke:none}.sk .tabbg{fill:var(--bg);stroke:none}.sk .act{fill:var(--surface-alt);stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .seg{fill:none;stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .dbl{fill:none;stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .cap{fill:var(--line);stroke:var(--line);stroke-width:calc(1.5px*var(--w))}.sk .cap.open{fill:var(--bg)}.sk .label.bl{font-size:11px}.sk .group.bold{stroke-width:calc(2.6px*var(--w))}.sk .notebox{fill:var(--bg);stroke:var(--border);stroke-width:calc(1.1px*var(--w));stroke-dasharray:4 3}.sk .idx{fill:var(--muted);font-size:10px}.sk .axis{fill:none;stroke:var(--line);stroke-width:calc(1.3px*var(--w))}.sk .dot{fill:var(--series)}.sk .dot.pt{fill:var(--fg)}.sk .k1 .dot,.sk .k2 .dot,.sk .k3 .dot,.sk .k4 .dot,.sk .k5 .dot,.sk .k6 .dot,.sk .kx .dot{fill:var(--accent)}.sk .label.pl{font-size:12px}.sk .cv{fill:none;stroke:var(--accent);stroke-width:calc(2.2px*var(--w));stroke-linejoin:round;stroke-linecap:round}.sk .legend{fill:var(--bg);stroke:var(--border);stroke-width:calc(1px*var(--w))}.sk .shp{fill:none;stroke:var(--line);stroke-width:calc(1.5px*var(--w));stroke-linejoin:round}.sk .shpf{fill:var(--series);fill-opacity:.18;stroke:none}.sk .k1 .shp,.sk .k2 .shp,.sk .k3 .shp,.sk .k4 .shp,.sk .kx .shp{stroke:var(--accent)}.sk .k1 .shpf,.sk .k2 .shpf,.sk .k3 .shpf,.sk .k4 .shpf,.sk .kx .shpf{fill:var(--accent)}.sk .gl{fill:none;stroke:var(--border);stroke-opacity:.45;stroke-width:calc(1px*var(--w))}.sk .vline{fill:none;stroke:var(--accent);stroke-width:calc(1.8px*var(--w))}.sk .node.bar{fill:var(--series);fill-opacity:.4;stroke:var(--series)}.sk .node.bar.filled{fill:var(--accent);fill-opacity:.4;stroke:var(--accent)}.sk .node.hatched{fill-opacity:1}.sk .edge.series{stroke:var(--series);stroke-width:calc(2px*var(--w))}.sk .ofill{fill:var(--surface)}.sk .ofill.filled{fill:var(--accent);fill-opacity:.22}.sk .node.oline{fill:none}.sk .head.hollow{fill:var(--bg);stroke:var(--line);stroke-width:calc(1.4px*var(--w));stroke-linejoin:round}.sk .head.open{fill:none;stroke:var(--line);stroke-width:calc(1.4px*var(--w));stroke-linejoin:round;stroke-linecap:round}.sk .head.hollow.col,.sk .head.open.col{stroke:var(--accent)}.sk .head.hollow.col{fill:var(--bg)}.sk .pdot{fill:var(--line)}.sk .pdot.col{fill:var(--accent)}.sk .label.it{font-style:italic}.sk .label.sm{font-size:13px}.sk .label.xs{font-size:11px}.sk .ty{fill:var(--accent-4)}.sk .mu{fill:var(--muted)}.sk .vp{fill:var(--accent-3)}.sk .vm{fill:var(--critical)}.sk .vh{fill:var(--accent-2)}.sk .otype{fill:var(--accent-4);font-size:10px}.sk .otitle{fill:var(--fg);font-size:12px;font-weight:600}.sk .fname{fill:var(--muted);font-size:12px}.sk .vname{fill:var(--fg);font-size:13px}.sk .old{fill:var(--muted);text-decoration:line-through}.sk .divider{fill:none;stroke:var(--border);stroke-width:calc(1px*var(--w));stroke-dasharray:3 3}.sk .region{fill:var(--fg);font-size:13px;font-weight:700}.sk .marker{fill:var(--accent-4);fill-opacity:.28}.sk .sep{fill:none;stroke:var(--border);stroke-width:calc(1.2px*var(--w))}.sk .sframe{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w));stroke-dasharray:5 4}</style><g class="sk-bg"></g><g class="sk-edge"><path class="edge" d="M-127.6,13.3L-176.4,60.7"/><path class="edge" d="M-114,19L-114,55"/><path class="edge" d="M-171,74L-133,74"/><path class="edge" d="M-114,93L-114,129"/><path class="edge" d="M-38,19L-38,55"/><path class="edge" d="M-24.4,13.3L24.4,60.7"/><path class="edge" d="M-19,74L19,74"/><path class="edge" d="M114,19L114,55"/></g><g class="sk-node"><circle class="node" cx="-114" cy="0" r="17"/><text class="label" x="-114" y="0" dy=".35em" text-anchor="middle">a</text><circle class="node" cx="-190" cy="74" r="17"/><text class="label" x="-190" y="74" dy=".35em" text-anchor="middle">b</text><circle class="node" cx="-114" cy="74" r="17"/><text class="label" x="-114" y="74" dy=".35em" text-anchor="middle">c</text><circle class="node" cx="-114" cy="148" r="17"/><text class="label" x="-114" y="148" dy=".35em" text-anchor="middle">d</text><circle class="node" cx="-38" cy="0" r="17"/><text class="label" x="-38" y="0" dy=".35em" text-anchor="middle">i</text><circle class="node" cx="-38" cy="74" r="17"/><text class="label" x="-38" y="74" dy=".35em" text-anchor="middle">h</text><circle class="node" cx="38" cy="74" r="17"/><text class="label" x="38" y="74" dy=".35em" text-anchor="middle">j</text><circle class="node" cx="114" cy="0" r="17"/><text class="label" x="114" y="0" dy=".35em" text-anchor="middle">e</text><circle class="node" cx="114" cy="74" r="17"/><text class="label" x="114" y="74" dy=".35em" text-anchor="middle">f</text><circle class="node" cx="38" cy="0" r="17"/><text class="label" x="38" y="0" dy=".35em" text-anchor="middle">k</text></g><g class="sk-fg"></g></svg></figure>

לגרף הלא מכוון הזה עוד נחזור [[03-graph-concepts/02-paths-cycles-connectivity#8.4 תת־גרף, קשירות ורכיבי קשירות|בפרק 8.4]], כשנדבר על קשירות.

## 7.3 דרגות, מקורות ובורות

[[#7.2 גרף מכוון וגרף לא מכוון|בפרק הקודם]] ראינו אילו קשתות יכולות להיות בגרף. עכשיו נשאל כמה קשתות נוגעות בכל קודקוד.

> [!הגדרה] הגדרה
> בגרף לא מכוון, **הדרגה (Degree)** של קודקוד $v$, שמסומנת $d(v)$, היא מספר השכנים של $v$.

> [!הגדרה] הגדרה
> בגרף מכוון: 
> - **דרגת הכניסה (Indegree)** של קודקוד $v$, $d_{in}(v)$, היא מספר הקשתות שנכנסות ל־$v$.
> - **דרגת היציאה (Outdegree)** של קודקוד $v$, $d_{out}(v)$, היא מספר הקשתות שיוצאות מ־$v$.
> - **הדרגה** של קודקוד $v$ מוגדרת כ־$d(v) = d_{in}(v) + d_{out}(v)$.

ובעברית פשוטה: בגרף לא מכוון, הדרגה היא כמה קשתות נוגעות בי. למשל, אם יוצאות ממני שלוש קשתות, הדרגה שלי היא 3. בגרף מכוון אין משמעות להגיד "נוגעות בי", כי יש קשתות שנכנסות אליי ויש קשתות שיוצאות ממני, ולכן סופרים אותן בנפרד. למשל, אם אני הקודקוד $A$, יש לי שני שכנים, ויש קודקוד אחד שיש ממנו קשת אליי, אז $d_{in}(A) = 1$ ו־$d_{out}(A) = 2$: קשת אחת נכנסת ושתי קשתות יוצאות.

---

> [!הגדרה] הגדרה
> בגרף מכוון: 
> - **מקור (Source)** הוא קודקוד שדרגת הכניסה שלו היא 0.
> - **בור (Sink)** הוא קודקוד שדרגת היציאה שלו היא 0.

> [!הגדרה] הגדרה
> בכל סוג של גרף, **קודקוד בודד (Isolated Vertex)** הוא קודקוד שהדרגה שלו היא 0.

ובעברית פשוטה: ממקור רק יוצאות קשתות, ואף קשת לא נכנסת אליו. בבור זה הפוך: קשתות יכולות להיכנס אליו, אבל אף קשת לא יוצאת ממנו. וקודקוד בודד הוא קודקוד שלא נוגעת בו אף קשת. (שימו לב שקודקוד בודד בגרף מכוון הוא גם מקור וגם בור. נראה דוגמה כזו [[03-graph-concepts/02-paths-cycles-connectivity#8.5 קשירות חזקה|בפרק 8.5]].)

ועכשיו, כשאנחנו יודעים לספור דרגות, בואו נראה מה הקשר בין הדרגות לבין מספר הקשתות.

## 7.4 כמה קשתות יכולות להיות בגרף?

[[#7.3 דרגות, מקורות ובורות|בפרק הקודם]] הגדרנו דרגות. מסתבר שיש קשר פשוט בין סכום הדרגות לבין מספר הקשתות. אולי ראיתם אותו בבדידה.

מאוד מקובל לסמן, וכך נעשה לאורך כל הסמסטר:

- $n$ הוא מספר הקודקודים.
- $m$ הוא מספר הקשתות.

> [!טענה] טענה: סכום הדרגות
> **בגרף לא מכוון:**
>
> $$
> \sum_{v \in V} d(v) = 2 \lvert E \rvert
> $$
>
> **בגרף מכוון:**
>
> $$
> \sum_{v \in V} d_{in}(v) = \sum_{v \in V} d_{out}(v) = \lvert E \rvert
> $$

ובעברית פשוטה: בגרף מכוון, סכום דרגות היציאה שווה לסכום דרגות הכניסה, וזה די מובן: לכל קשת יש מישהו שהיא יוצאת ממנו, ויש מישהו שהיא נכנסת אליו. ולכן כל אחד מהסכומים האלה הוא בדיוק מספר הקשתות. בגרף לא מכוון, כל קשת נוגעת בשני קודקודים, ולכן היא נספרת פעמיים בסכום הדרגות.

---

כמה קשתות יכולות להיות בגרף בסה"כ?

> [!טענה] טענה: חסם על מספר הקשתות
> - **בגרף לא מכוון:** $m \le \binom{n}{2} = \frac{n(n-1)}{2} \le \frac{n^2}{2}$.
> - **בגרף מכוון:** $m \le n^2$.
>
> בשני המקרים מתקיים $m = O(n^2)$.

ובעברית פשוטה: מספר הקשתות חסום על ידי מספר הזוגות של קודקודים, ולכן הוא לכל היותר בסדר גודל של $n^2$.

בגרף **מכוון** מספר הקשתות קטן או שווה ל־$n(n-1)$, כי כל קודקוד יכול להתחבר לכל היותר ל־$n-1$ קודקודים אחרים. לפעמים כותבים $m \le n^2$, כי ההגדרה שלנו מאפשרת בגרף מכוון גם לולאות עצמיות: אז כל אחד מ־$n^2$ הזוגות הסדורים $(u,v)$, כולל $(v,v)$, יכול להיות קשת. בשני המקרים החסם הוא $O(n^2)$.

ובגרף **לא מכוון**, קשת אחת משמשת לחבר שני קודקודים, ואין משמעות לכיוון שלה, אז זה פשוט חצי ממה שחישבנו קודם, כלומר $\frac{n(n-1)}{2}$, שזה שווה גם ל־$\binom{n}{2}$.

בכל מקרה, מדובר בחסם עליון של $n^2$. אבל בהחלט ייתכנו גרפים שבהם $m = \Theta(n)$ (למשל עצים), ייתכן אפילו ש־$m < n$, ובגרף הריק מתקיים $m = 0$. אבל לרוב, ובגרפים מעניינים, $m = \Omega(n)$.

ומה המשמעות של כל זה? בקורס מבני נתונים, ברוב הסמסטר היה לנו פרמטר אחד ויחיד, שסימנו באות $n$. לא תמיד, אבל בדרך כלל. ואז זמני הריצה היו $n \log n$, $n^2$, $\sqrt{n}$. לפעמים היה עוד פרמטר.

> [!פלשבק] פלשבק
> במיון דליים (Bucket Sort) היה לנו, חוץ מ־$n$, גם הפרמטר $k$, וזמן הריצה היה $\Theta(n + k)$.

כאן תמיד יהיו לנו שני פרמטרים, $n$ ו־$m$, והם לא בהכרח פונקציה אחד של השני. נכון, $m$ חסום על ידי $n^2$, אבל זה רק חסם. ולכן, תקשיבו טוב־טוב־טוב: הסיבוכיות של כל האלגוריתמים על גרפים היא **תמיד** סיבוכיות של שני פרמטרים, $n$ ו־$m$.

> [!אמלק] אמל"ק
> - **גרף:** זוג סדור $G = (V, E)$ של קודקודים וקשתות. בגרף **מכוון** לקשת יש כיוון, ו־$(u,v)$ ו־$(v,u)$ הן קשתות אנטי־מקבילות. בגרף **לא מכוון** הקשת היא $\lbrace u, v \rbrace$, בלי כיוון.
> - **שכן:** בגרף מכוון, $v$ שכן של $u$ אם יש קשת מ־$u$ ל־$v$, ולא בהכרח להפך. בגרף לא מכוון השכנות הדדית.
> - **דרגות:** בגרף לא מכוון $d(v)$ הוא מספר השכנים. בגרף מכוון יש דרגת כניסה $d_{in}(v)$ ודרגת יציאה $d_{out}(v)$.
> - **מקור ובור:** רק בגרף מכוון. למקור אין קשתות נכנסות, ולבור אין קשתות יוצאות. לקודקוד בודד אין קשתות בכלל.
> - **סכומי הדרגות:** $\sum d(v) = 2 \lvert E \rvert$ בגרף לא מכוון, ו־$\sum d_{in}(v) = \sum d_{out}(v) = \lvert E \rvert$ בגרף מכוון.
> - **מספר הקשתות:** $m = O(n^2)$, אבל זה רק חסם. $m$ יכול להיות קטן מאוד, ולכן הסיבוכיות תמיד תלויה בשני פרמטרים, $n$ ו־$m$.

עד עכשיו הסתכלנו על קודקודים ועל הקשתות שנוגעות בהם. בחלק הבא נראה איך "הולכים" בגרף.
