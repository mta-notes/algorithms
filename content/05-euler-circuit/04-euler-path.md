---
title: "מסלול אוילר"
group: "מעגל אוילר"
topic: 5
---

## 19.1 מה זה מסלול אוילר?

[[05-euler-circuit/03-efficient-implementation#18.3 ניתוח היעילות|בחלק הקודם]] סיימנו את מעגל אוילר. עכשיו אני מציגה בעיה חדשה, אבל הדמיון יהיה ברור מאוד.

> [!הגדרה] מסלול אוילר
> **מסלול אוילר (Euler Path)** הוא מסלול בגרף שמבקר בכל קשת בדיוק פעם אחת (אבל יכול לבקר בקודקוד יותר מפעם אחת).

ובעברית פשוטה: זה כמו מעגל אוילר, רק שלא חייבים לחזור לנקודת ההתחלה. מעגל מתחיל ונגמר באותו קודקוד, ומסלול לאו דווקא.

הקלט של הבעיה הוא גרף, והפלט הוא התשובה לשאלה: האם יש בגרף מסלול אוילר? שימו לב, זו שאלה בינארית. לא ביקשתי שתביאו לי את המסלול. על שאלה מסוג "האם", אני מצפה לתשובה כן או לא.

לפני המשפט, הערה על סוג הגרף: את המשפט הבא אני מנסחת רק לגרף **לא מכוון**. אפשר לשאול על מסלול אוילר גם בגרף מכוון, אבל אנחנו לא נראה את זה.

> [!משפט] משפט: מסלול אוילר בגרף לא מכוון
> יהי $G$ גרף לא מכוון קשיר. ב־$G$ יש מסלול אוילר אם ורק אם קיימים בו 0 או 2 קודקודים בעלי דרגה אי־זוגית.

ובעברית פשוטה: או שכל הדרגות זוגיות, או שבדיוק שני קודקודים הם בדרגה אי־זוגית.

הערה: במקרה שכל הדרגות זוגיות, אנחנו מקבלים **מעגל** אוילר (זה המשפט [[05-euler-circuit/01-problem-and-theorem#16.3 המשפט: מתי גרף הוא אוילריאני?|מפרק 16.3]]). וזה לא סותר כלום, כי המסלול עצמו יהיה המעגל. הרי מסלול לא חייב להסתיים בקודקוד שבו הוא התחיל. אם הוא רוצה להסתיים שם, מותר לו, הוא פשוט לא חייב. 

המשפט הזה צריך הוכחה, ובשני הכיוונים. על זה בפרק הבא.

## 19.2 הוכחת המשפט

[[#19.1 מה זה מסלול אוילר?|בפרק הקודם]] ניסחתי את המשפט, ועכשיו נוכיח אותו. זו הוכחה דו־כיוונית: קודם נראה שאם יש מסלול אוילר, יש 0 או 2 קודקודים אי־זוגיים, ואחר כך את הכיוון ההפוך.

> [!הוכחה] הוכחה, כיוון I
> יהי $G$ גרף לא מכוון קשיר, ונניח שב־$G$ יש מסלול אוילר.
>
> - אם המסלול הוא גם מעגל, אז יש 0 קודקודים שהדרגה שלהם אי־זוגית.
> - אחרת, לקודקוד הראשון ולקודקוד האחרון לאורך המסלול יש דרגה אי־זוגית, ולכל שאר הקודקודים יש דרגה זוגית (ההוכחה דומה למקרה של מעגל).

כלומר, מישהו נותן לי את מסלול אוילר. 

אם הוא מעגל, זה קל: 0 קודקודים אי־זוגיים, כולם זוגיים, דיברנו על זה. זה הקומקום שבו כבר הכנו את הקפה, כמו בבדיחה [[01-algorithms/02-reduction#2.1 הרצוי והמצוי|מנושא 1, בפרק 2.1]]: חוזרים למקרה שכבר פתרנו. 

אם הראשון והאחרון הם לא אותו קודקוד, אז קוראים לראשון $a$ ולאחרון $b$. כל הקודקודים שבאמצע הם מדרגה זוגית: בכל הופעה שלהם יש להם קשת מימין וקשת משמאל, קשת לפניהם וקשת אחריהם. והדרגה של הראשון ושל האחרון אי־זוגית: בכל הופעה שלהם באמצע הם מקבלים 2, וזוגי ועוד זוגי ועוד זוגי נשאר זוגי, ועוד הקשת הראשונה (בקודקוד הפותח) או הקשת האחרונה (בקודקוד הסוגר) נותנת אי־זוגי. 

והכיוון השני? הוא מעניין במיוחד, כי בו אני רוצה להראות לכם את הכוח של רדוקציה.

---

בואו נתרכז במה בעצם אנחנו אמורים להוכיח. מישהו נותן לנו גרף לא מכוון קשיר, ובו 0 או 2 קודקודים אי־זוגיים. בואו נפנה קודם את העניין של ה־0, כי הוא קל: אם יש 0 קודקודים בעלי דרגה אי־זוגית, כלומר כל הדרגות זוגיות, הגרף אוילריאני, יש בו מעגל אוילר, ומעגל הוא בפרט מסלול. ברור.

מה נעשה כשנותנים לנו גרף ואומרים: "לא, לא, לא, תקשיבו. יש בו שני קודקודים, $a$ ו־$b$, בעלי דרגה אי־זוגית"? הם לא אותו קודקוד, ורק הדרגה שלהם אי־זוגית, וכל השאר זוגיים. ואתם צריכים להוכיח שיש ב־$G$ מסלול אוילר.

ברור לכולנו שזה קשור למעגל אוילר, וזה לא רק בגלל השם, אלא כי רוצים לטייל על כל הגרף, על כל קשת בדיוק פעם אחת. אז אני יכולה לעשות את הדרך המפרכת והמיותרת כל כך, ופשוט לבנות אלגוריתם חדש. האלגוריתם שלי יצטרך להיות שונה: הוא לא יכול להיות אחד־לאחד האלגוריתם ההוא, כי האלגוריתם ההוא הניח שכל הדרגות זוגיות. אז, אני לא יודעת, אני ממציאה, אולי אתחיל ממישהו מסוים, ואלך דווקא לשכן מסוים. יכול להיות שזה יהיה דומה, יכול להיות שזה לא יהיה מסובך, ויכול להיות שכן. אבל ברגע שזה אלגוריתם שונה, ולו במעט, אצטרך להוכיח מחדש את הנכונות שלו, ולנתח מחדש, וכן הלאה וכן הלאה. וזו עבודה.

אבל יש דרך חכמה יותר: **רדוקציה.** כמו שראינו [[01-algorithms/02-reduction|בנושא 1, בחלק 2]], ברדוקציה תמיד יש רצוי ומצוי. **הרצוי** הוא הבעיה שאני רוצה לפתור. **המצוי** הוא בעיה שאני יודעת שיש לה פתרון, ואני אפילו לא מתעניינת, לשמחתי ולמזלי, בפתרון שלה. אני רק יודעת שהוא קיים: יש אלגוריתם שפותר את הבעיה השנייה, ואני הולכת להיעזר בו בלי לדעת איך הוא עובד. כמו שאני נעזרת ב־`cout` בלי לדעת בדיוק איך הוא כתוב, וכמו שאני מפעילה טלוויזיה בלי לדעת בדיוק איך היא עובדת. הקופסאות השחורות נמצאות בחיינו יום־יום, כל הזמן.

אז המצוי הוא הבעיה שראינו: אם יהיה לי ביד גרף לא מכוון קשיר שבו כל הדרגות זוגיות, אני יודעת שהוא אוילריאני, ושיש אלגוריתם, שהוכחנו את הנכונות שלו, שנותן לי בגרף כזה מעגל אוילר. והרצוי הוא גרף שבו לא כל הדרגות זוגיות, כי יש לי את $a$ ואת $b$. אז אני עושה את הרדוקציה הבאה.

> [!אלגוריתם] אלגוריתם מציאת מסלול אוילר
> **קלט:** $G=(V,E)$, גרף לא מכוון וקשיר, שבו 0 או 2 קודקודים בעלי דרגה אי־זוגית.
>
> **פלט:** $L$, רשימת קודקודים שמייצגת מסלול אוילר ב־$G$.
>
> **הרעיון:** רדוקציה למציאת מעגל אוילר. אם יש שני קודקודים בעלי דרגה אי־זוגית, $a$ ו־$b$, מוסיפים קודקוד חדש $z$ (קודקוד מדומה) וצלעות $\lbrace z,a \rbrace$ ו־$\lbrace z,b \rbrace$, מריצים את EULER, ובסיום מסירים את $z$ ואת שתי הצלעות שלו.

אני לוקחת את הקלט שלי: גרף לא מכוון קשיר, שבו כל הדרגות זוגיות חוץ משני קודקודים, $a$ ו־$b$, שהדרגה שלהם אי־זוגית. לקלט הזה אני מוסיפה קודקוד חדש, לא קודקוד שקיים בגרף, ונקרא לו $z$. את $z$ אני מחברת בקשת אחת ל־$a$ ובקשת נוספת ל־$b$. 

איזה גרף קיבלתי אחרי שהוספתי את $z$ ואת שתי הקשתות? גרף שבו כל הדרגות זוגיות! 

בואו נראה: בדרגות של כל הקודקודים חוץ מ־$a$ ומ־$b$ לא נגעתי, והן היו זוגיות, אז הן נשארות זוגיות. ל־$a$, שהדרגה שלו הייתה אי־זוגית, נוספה קשת, והוא הפך לקודקוד מדרגה זוגית. אותו דבר ל־$b$. והקודקוד החדש $z$ הוא בדרגה 2, שגם היא מספר זוגי. והגרף כמובן נשאר קשיר. 

כלומר, שיניתי את הקלט כדי להתאים אותו לבעיה הידועה, המצויה. 

אם אתם זוכרים, בדוגמה הראשונה של רדוקציה, [[01-algorithms/02-reduction#2.2 דוגמה: מינימום בעזרת מקסימום|בנושא 1, בפרק 2.2]], היו לי מספרים, רציתי את המינימום וידעתי למצוא רק את המקסימום, ואז הכפלתי ב־$(-1)$ כדי להתאים את הקלט לבעיה שאני יודעת לפתור. כאן זה אותו דבר.

בשלב הזה, גם אם שכחתי לגמרי איך מוצאים מעגל אוילר, אני יודעת שהוא קיים: גרף לא מכוון קשיר שבו כל הדרגות זוגיות הוא אוילריאני. ולמעגל אין, בעצם, התחלה וסוף. זה עניין של כתיבה. למשל, את המעגל הפשוט $(1,2,3,1)$ אני יכולה לכתוב גם כ־$(2,3,1,2)$: זה אותו מעגל, רק עניין של מאיפה אני מסתכלת. ולכן אני יכולה לכתוב את מעגל אוילר כך שיתחיל ב־$z$. אחרי $z$ מן הסתם יבוא $a$ או $b$, כי ל־$z$ אין יותר אפשרויות, יש לו רק שתי קשתות. אחר כך יבואו כל שאר הקשתות של הגרף, כי זה מעגל אוילר, והמעגל ייראה בצורה הזו:

$$
(z, a, \ldots, b, z)
$$

ועכשיו תראו מה אני הולכת לעשות. הקשתות בקצוות של המעגל, $\lbrace z,a \rbrace$ ו־$\lbrace b,z \rbrace$, הן הקשתות שאני הוספתי לגרף. הן לא היו קיימות מלכתחילה. אז אני מבטלת את שתיהן, ומשאירה את כל שאר הקשתות, שבהן לא נגעתי. מה קיבלתי? מסלול. המסלול מתחיל ב־$a$, נגמר ב־$b$, ומכיל כל אחת ואחת מהקשתות של הגרף המקורי בדיוק פעם אחת.

> [!הוכחה] הוכחה, כיוון II
> יהי $G$ גרף לא מכוון וקשיר.
>
> - אם יש בו 0 קודקודים שהדרגה שלהם אי־זוגית, אז יש בו מעגל אוילר, ולכן גם מסלול אוילר.
> - אחרת, יש בו בדיוק 2 קודקודים עם דרגה אי־זוגית, $a$ ו־$b$. **בניית עזר:** נוסיף קודקוד חדש $z$ וצלעות $\lbrace z,a \rbrace$ ו־$\lbrace z,b \rbrace$. קיבלנו גרף חדש, קשיר, שכל הדרגות שלו זוגיות. לכן קיים בגרף הזה מעגל אוילר, שמבקר ב־$z$ פעם אחת. נשמיט מהמעגל את הצלעות שהוספנו ואת הקודקוד $z$, ונקבל מסלול אוילר שמתחיל ב־$a$ ומסתיים ב־$b$.

הנה דוגמה, רק למטרת ההבנה: בגרף המקורי שני קודקודים מדרגה אי־זוגית, 4 ו־5. מוסיפים את $z$ ומוצאים מעגל אוילר. אחרי שמורידים את $z$, מקבלים מסלול אוילר בגרף המקורי.

<figure class="sketcode"><svg xmlns="http://www.w3.org/2000/svg" class="sk" width="499" height="303" viewBox="-10 -10 499 303" role="img"><style>.sk{--fg:var(--sk-fg,#1f1f1f);--bg:var(--sk-bg,#fff);--muted:var(--sk-muted,#6e6e6e);--line:var(--sk-line,var(--fg));--surface:var(--sk-surface,#f3f3f3);--surface-alt:var(--sk-surface-alt,#e6e6e6);--border:var(--sk-border,#8a8a8a);--accent:var(--sk-accent,#5b7bd5);--critical:var(--sk-critical,#e45756);--series:var(--sk-series-1,#4c78a8);--w:var(--sk-weight,1);--accent-2:var(--sk-accent-2,#d9731a);--accent-3:var(--sk-accent-3,#3f9a52);--accent-4:var(--sk-accent-4,#a55fb3);direction:ltr;font-family:var(--sk-font,ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace)}.sk .node{fill:var(--surface);stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .node.filled{fill:var(--accent);fill-opacity:.28;stroke:var(--accent)}.sk .node.bold,.sk .edge.bold,.sk .ann.bold{stroke-width:calc(2.8px*var(--w))}.sk .dashed{stroke-dasharray:5 3.5}.sk .label{fill:var(--fg);font-size:14px}.sk .edge{fill:none;stroke:var(--line);stroke-width:calc(1.4px*var(--w))}.sk .head{fill:var(--line)}.sk .ah{fill:var(--accent)}.sk .elabel,.sk .note{fill:var(--fg);font-size:12px;paint-order:stroke;stroke:var(--bg);stroke-width:3px;stroke-linejoin:round}.sk .note{fill:var(--muted)}.sk .faded{opacity:.28}.sk .hl{fill:var(--accent);fill-opacity:.2;stroke:none}.sk .hls{fill:none;stroke:var(--accent);stroke-opacity:.2;stroke-linecap:round;stroke-linejoin:round}.sk .group{fill:none;stroke:var(--accent);stroke-width:calc(1.2px*var(--w));stroke-dasharray:5 4}.sk .group.solid{stroke-dasharray:none}.sk .ptrbox{fill:var(--surface-alt);stroke:var(--accent);stroke-width:calc(1.2px*var(--w))}.sk .ptrbox.bold{stroke-width:calc(2.4px*var(--w))}.sk .ptrtext{fill:var(--fg);font-size:12px}.sk .ptrtext.bold{font-weight:700}.sk .ann{fill:none;stroke:var(--accent);stroke-width:calc(1.3px*var(--w))}.sk .flow{fill:none;stroke:var(--accent);stroke-width:calc(1.3px*var(--w));stroke-dasharray:4 3}.sk .flow.solid{stroke-dasharray:none}.sk .flow.bold{stroke-width:calc(2.6px*var(--w))}.sk .cross{stroke:var(--critical);stroke-width:calc(2.6px*var(--w));stroke-linecap:round}.sk .cross.bold{stroke-width:calc(4px*var(--w))}.sk .cross.col{stroke:var(--accent)}.sk .leader{stroke:var(--muted);stroke-width:calc(1.2px*var(--w));stroke-dasharray:1.5 3}.sk .title{fill:var(--fg);font-size:13px;font-weight:600}.sk .label.bold{font-weight:700}.sk .label.ul{text-decoration:underline}.sk .node.red{fill:var(--critical);stroke:var(--critical)}.sk .node.black{fill:var(--fg);stroke:var(--fg)}.sk .label.inv{fill:var(--bg)}.sk .node.red.filled,.sk .node.black.filled{fill-opacity:1;stroke:var(--accent);stroke-width:calc(3.2px*var(--w))}.sk .node.opaque.lit{stroke-width:calc(3.2px*var(--w))}.sk .label.ink-dark{fill:#1f1f1f}.sk .label.ink-light{fill:#ffffff}.sk .cellfill{fill:var(--accent);fill-opacity:.22}.sk .hatchline{stroke:var(--accent);stroke-width:1.1;opacity:.7}.sk .k2{--accent:var(--accent-2)}.sk .hatchline.h2{stroke:var(--accent-2)}.sk .k3{--accent:var(--accent-3)}.sk .hatchline.h3{stroke:var(--accent-3)}.sk .k4{--accent:var(--accent-4)}.sk .hatchline.h4{stroke:var(--accent-4)}.sk .k5{--accent:var(--critical)}.sk .k6{--accent:var(--fg)}.sk .k1 .note,.sk .k2 .note,.sk .k3 .note,.sk .k4 .note,.sk .k5 .note,.sk .k6 .note,.sk .kx .note{fill:var(--accent)}.sk .k1 .notebox,.sk .k2 .notebox,.sk .k3 .notebox,.sk .k4 .notebox,.sk .kx .notebox{stroke:var(--accent)}.sk .edge.col{stroke:var(--accent)}.sk .head.col{fill:var(--accent)}.sk .label.tc{fill:var(--accent)}.sk .grid{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w))}.sk .sep{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w))}.sk .sep.bold{stroke-width:calc(2.2px*var(--w))}.sk .frame{fill:none;stroke:var(--line);stroke-width:calc(2.2px*var(--w))}.sk .hdr{fill:var(--surface-alt);fill-opacity:.7;stroke:none}.sk .tabbg{fill:var(--bg);stroke:none}.sk .act{fill:var(--surface-alt);stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .seg{fill:none;stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .dbl{fill:none;stroke:var(--border);stroke-width:calc(1.5px*var(--w))}.sk .cap{fill:var(--line);stroke:var(--line);stroke-width:calc(1.5px*var(--w))}.sk .cap.open{fill:var(--bg)}.sk .label.bl{font-size:11px}.sk .group.bold{stroke-width:calc(2.6px*var(--w))}.sk .notebox{fill:var(--bg);stroke:var(--border);stroke-width:calc(1.1px*var(--w));stroke-dasharray:4 3}.sk .idx{fill:var(--muted);font-size:10px}.sk .axis{fill:none;stroke:var(--line);stroke-width:calc(1.3px*var(--w))}.sk .dot{fill:var(--series)}.sk .dot.pt{fill:var(--fg)}.sk .k1 .dot,.sk .k2 .dot,.sk .k3 .dot,.sk .k4 .dot,.sk .k5 .dot,.sk .k6 .dot,.sk .kx .dot{fill:var(--accent)}.sk .label.pl{font-size:12px}.sk .cv{fill:none;stroke:var(--accent);stroke-width:calc(2.2px*var(--w));stroke-linejoin:round;stroke-linecap:round}.sk .legend{fill:var(--bg);stroke:var(--border);stroke-width:calc(1px*var(--w))}.sk .shp{fill:none;stroke:var(--line);stroke-width:calc(1.5px*var(--w));stroke-linejoin:round}.sk .shpf{fill:var(--series);fill-opacity:.18;stroke:none}.sk .k1 .shp,.sk .k2 .shp,.sk .k3 .shp,.sk .k4 .shp,.sk .kx .shp{stroke:var(--accent)}.sk .k1 .shpf,.sk .k2 .shpf,.sk .k3 .shpf,.sk .k4 .shpf,.sk .kx .shpf{fill:var(--accent)}.sk .gl{fill:none;stroke:var(--border);stroke-opacity:.45;stroke-width:calc(1px*var(--w))}.sk .vline{fill:none;stroke:var(--accent);stroke-width:calc(1.8px*var(--w))}.sk .node.bar{fill:var(--series);fill-opacity:.4;stroke:var(--series)}.sk .node.bar.filled{fill:var(--accent);fill-opacity:.4;stroke:var(--accent)}.sk .node.hatched{fill-opacity:1}.sk .edge.series{stroke:var(--series);stroke-width:calc(2px*var(--w))}.sk .ofill{fill:var(--surface)}.sk .ofill.filled{fill:var(--accent);fill-opacity:.22}.sk .node.oline{fill:none}.sk .head.hollow{fill:var(--bg);stroke:var(--line);stroke-width:calc(1.4px*var(--w));stroke-linejoin:round}.sk .head.open{fill:none;stroke:var(--line);stroke-width:calc(1.4px*var(--w));stroke-linejoin:round;stroke-linecap:round}.sk .head.hollow.col,.sk .head.open.col{stroke:var(--accent)}.sk .head.hollow.col{fill:var(--bg)}.sk .pdot{fill:var(--line)}.sk .pdot.col{fill:var(--accent)}.sk .label.it{font-style:italic}.sk .label.sm{font-size:13px}.sk .label.xs{font-size:11px}.sk .ty{fill:var(--accent-4)}.sk .mu{fill:var(--muted)}.sk .vp{fill:var(--accent-3)}.sk .vm{fill:var(--critical)}.sk .vh{fill:var(--accent-2)}.sk .otype{fill:var(--accent-4);font-size:10px}.sk .otitle{fill:var(--fg);font-size:12px;font-weight:600}.sk .fname{fill:var(--muted);font-size:12px}.sk .vname{fill:var(--fg);font-size:13px}.sk .old{fill:var(--muted);text-decoration:line-through}.sk .divider{fill:none;stroke:var(--border);stroke-width:calc(1px*var(--w));stroke-dasharray:3 3}.sk .region{fill:var(--fg);font-size:13px;font-weight:700}.sk .marker{fill:var(--accent-4);fill-opacity:.28}.sk .sep{fill:none;stroke:var(--border);stroke-width:calc(1.2px*var(--w))}.sk .sframe{fill:none;stroke:var(--border);stroke-width:calc(1.1px*var(--w));stroke-dasharray:5 4}</style><g class="sk-bg"></g><g class="sk-edge"><g transform="translate(17 80.3)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M89.6,13.3L138.4,60.7"/><path class="edge" d="M19,74L133,74"/><path class="edge" d="M0,93L0,129"/><path class="edge" d="M17.1,82.3L134.9,139.7"/><path class="edge" d="M134.9,82.3L17.1,139.7"/><path class="edge" d="M152,93L152,129"/><path class="edge" d="M19,148L133,148"/></g><g transform="translate(309.4 43.3)"><path class="edge" d="M62.4,13.3L13.6,60.7"/><path class="edge" d="M89.6,13.3L138.4,60.7"/><path class="edge" d="M19,74L133,74"/><path class="edge" d="M0,93L0,129"/><path class="edge" d="M17.1,82.3L134.9,139.7"/><path class="edge" d="M134.9,82.3L17.1,139.7"/><path class="edge" d="M152,93L152,129"/><path class="edge" d="M19,148L133,148"/><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M62.4,208.7L13.6,161.3"/></g><g class="kx" style="--accent:#fb2c36"><path class="edge bold col" d="M89.6,208.7L138.4,161.3"/></g></g></g><g class="sk-node"><g transform="translate(17 80.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">2</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">3</text><g class="kx" style="--accent:#fb2c36"><circle class="node filled" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">4</text></g><g class="kx" style="--accent:#fb2c36"><circle class="node filled" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">5</text></g></g><g transform="translate(309.4 43.3)"><circle class="node" cx="76" cy="0" r="17"/><text class="label" x="76" y="0" dy=".35em" text-anchor="middle">1</text><circle class="node" cx="0" cy="74" r="17"/><text class="label" x="0" y="74" dy=".35em" text-anchor="middle">2</text><circle class="node" cx="152" cy="74" r="17"/><text class="label" x="152" y="74" dy=".35em" text-anchor="middle">3</text><circle class="node" cx="0" cy="148" r="17"/><text class="label" x="0" y="148" dy=".35em" text-anchor="middle">4</text><circle class="node" cx="152" cy="148" r="17"/><text class="label" x="152" y="148" dy=".35em" text-anchor="middle">5</text><circle class="node" cx="76" cy="222" r="17"/><text class="label" x="76" y="222" dy=".35em" text-anchor="middle">z</text></g></g><g class="sk-fg"><g transform="translate(17 80.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G</tspan></text></g><g transform="translate(309.4 43.3)"><text class="title" text-anchor="start"><tspan x="-17" y="-35.1" dy=".35em">G'</tspan></text></g><path class="edge" d="M196,141.1L276.4,141.1"/><path class="head" d="M282.4,141.1L274.4,144.7L274.4,137.5Z"/><text class="note" direction="rtl" text-anchor="middle"><tspan x="239.2" y="127.6" dy=".35em">מוסיפים את z</tspan></text></g></svg></figure>

מעגל אוילר ב־$G'$ הוא, למשל, $(1,2,4,z,5,3,4,5,2,3,1)$. אחרי שמסירים ממנו את $z$ ואת שתי הקשתות שלו, מקבלים את מסלול אוילר $(5,3,4,5,2,3,1,2,4)$ בגרף $G$.

---

[!שאלה] 
למה לא פשוט לחבר את $a$ ל־$b$ וככה שניהם יהפכו להיות קודקודים מדרגה זוגית? בשביל מה צריך להוסיף קודקוד $z$ נוסף?

[!תשובה]
זאת שאלה טובה. ובאמת היינו יכולים לעשות את זה, וזה לא מפריע לאלגוריתם. אבל כן צריך אולי לחשוב על מצב שבו בין $a$ ל־$b$ כבר הייתה קשת. ואז, כשמוסיפים קשת נוספת, יוצרים גרף לא פשוט, עם שתי קשתות מקבילות. 

תכל'ס זה לא מפריע לי: גם בשאלה המקורית של אוילר, עם הגשרים בקניגסברג, היו גשרים מקבילים, אז לא אכפת לי שהגרף לא פשוט. אבל אם, לצורך האחידות בקורס, אומרים שאנחנו רוצים רק גרפים פשוטים, אז חיבור בין $a$ ל־$b$ יהפוך את הגרף להיות גרף לא פשוט. 

___

**איך מוכיחים נכונות של רדוקציה?** 

הוכחת הנכונות של הרדוקציה צריכה להגיד דבר אחד: **לא הוספתי פתרון ולא איבדתי פתרון.** כלומר, לא קרה שבגלל הרדוקציה פתאום יש פתרון שלא היה, ולא פספסתי פתרון שכבר היה. נקרא לגרף עם $z$ ושתי הקשתות $G'$.

- **למה לא איבדתי פתרון?** כי אם מראש היה מסלול, הוא נשאר מסלול. לא פירקתי אותו. בגרף החדש המסלול הופך להיות מעגל, כי אני מחברת את שני הקצוות שלו דרך $z$. ואם אחר כך אני מוחקת את $z$ ואת שתי הקשתות, אני מקבלת בחזרה את המסלול.
- **למה לא הוספתי פתרון?** כי כשהוספתי את $z$ וחיברתי אותו ל־$a$ ול־$b$, לא הוספתי קשתות בין הקודקודים המקוריים לבין עצמם, שיגרמו לכך שפתאום יהיה מסלול שלא היה קודם. תחשבו, לשם ההשוואה, על רדוקציה שגויה ומטומטמת: רדוקציה שלוקחת גרף, ופשוט מוסיפה לו קשתות ביד נדיבה ורחבה, מחברת עוד ועוד קודקודים, עד שכל הקודקודים בדרגה זוגית, ואז תמיד יש מעגל אוילר. אבל מעגל אוילר כזה מכיל קשתות שלא היו קיימות מקודם! הוספת לי משהו שלא היה קיים, ואת עוברת בקשתות שהמצאת אותן. אצלנו זה לא המצב: אחרי שאני מוחקת את $z$, אני נשארת עם קשתות הגרף המקורי במלואן. לא הוספתי ולא הורדתי, וכל צלע נשארת פעם אחת.

> [!אמלק] אמל"ק
> - **מסלול אוילר:** מסלול שעובר על כל קשת בדיוק פעם אחת, ולא חייב לחזור להתחלה. בגרף לא מכוון וקשיר הוא קיים אם ורק אם יש 0 או 2 קודקודים בדרגה אי־זוגית.
> - **הכיוון הקל:** הקודקודים שבאמצע המסלול מקבלים 2 בכל הופעה, והראשון והאחרון מקבלים עוד 1.
> - **הכיוון השני, ברדוקציה:** מוסיפים קודקוד $z$ שמחובר ל־$a$ ול־$b$, מוצאים מעגל אוילר (בקופסה שחורה), ומוחקים את $z$. ככה לא צריך להוכיח מחדש אלגוריתם חדש.
> - **נכונות של רדוקציה:** מראים שלא נוסף ולא אבד פתרון.

אוילר מתעניין בקשתות. יש בעיה שנשמעת דומה מאוד, אבל היא מתעניינת בקודקודים, והיא שונה מאוילר לחלוטין. על זה בחלק הבא.
