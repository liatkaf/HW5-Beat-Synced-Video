# סטוריבורד

**סטטוס: הצעה, ממתינה לאישור שלכן (G3). לא חיפשנו ולא הורדנו אף קטע.**

- 26 סצנות, 32 משבצות, 24 תיבות (96 פעימות). אורך משבצת נתון בפעימות; שניות ייקבעו רק מתוך beats.json.
- כל סצנה חוץ מ-S20 צריכה קטע בסיס משלה: 25 קטעים. זה התכנון המלא, לא המינימום.
- אין שני צילומים צמודים מאותו סוג, וזה נבדק גם במשבצות שחוזרות.
- התמונות החזקות (סערה, צלילה, מסך מפוצל, דומינו) שמורות לפזמון.
- מבנה השיר הוא תכנון. אם Suno יוציא מבנה אחר, מעדכנים את המשבצות ולא את הסיפור.

## קצב החיתוך
| חלק | משבצות | פעימות | ממוצע פעימות לתמונה |
|---|---|---|---|
| Intro | 1 | 8 | 8.00 |
| Verse | 7 | 28 | 4.00 |
| Verse (build) | 4 | 4 | 1.00 |
| Chorus | 15 | 32 | 2.13 |
| Outro | 4 | 16 | 4.00 |
| Tail | 1 | 8 | 8.00 |

כל הבית כולל העלייה: 2.91 פעימות לתמונה. הפזמון: 2.13, כלומר מהיר יותר.

## סדר המשבצות
`S01 → S02 → S03 → S04 → S05 → S06 → S07 → S08 → S09 → S10 → S11 → S12 → S13 → S14 → S13 → S14 → S15 → S16 → S15 → S16 → S17 → S18 → S17 → S18 → S19 → S20 → S21 → S22 → S23 → S24 → S25 → S26`

## רוצות פחות קטעים?
גרסת 12 קטעים: S01, S02, S04, S05, S08, S09, S13, S15, S17, S19, S21, S23. קטע ארוך אחד יכול לתת כמה רגעים שונים. זה עדיין מעל 8, אבל צריך לבדוק מחדש שאין צילומים צמודים מאותו סוג.

## המרה ל-shotlist.json
השדות: `id, section, lyric_line, shot, visual, characters, emotion, motion, search_en, source_type, effects, slots, beats_per_slot`. את הפורמט הסופי ליאת לוקחת מהדוגמה שב-L10-starter.zip, שלא צורפה אלינו.

## הסצנות

### S01 · Intro
| שדה | |
|---|---|
| lyric_line | ללא שירה |
| visual | אולם הרצאות או מסדרון אוניברסיטה, אור חם |
| characters | אין |
| shot | wide |
| emotion | ציפייה |
| motion | דולי איטי קדימה |
| search_en | empty university lecture hall wide, campus hallway warm light |
| source_type | צילום עצמי / מאגר חופשי |
| effects | כותרת פתיחה מונפשת |
| slots × beats | 1 × 8 |

### S02 · Verse
| שדה | |
|---|---|
| lyric_line | 1. יום רביעי בשלוש, שוב בינה מלאכותית יוצרת |
| visual | שעון קיר, מחוגים על 15:00 או סמוך |
| characters | אין |
| shot | detail |
| emotion | הטקס השבועי |
| motion | מחוג זז, זום קל |
| search_en | wall clock three o'clock close up |
| source_type | צילום עצמי / מאגר חופשי |
| effects | אין |
| slots × beats | 1 × 4 |

### S03 · Verse
| שדה | |
|---|---|
| lyric_line | 1. יום רביעי בשלוש, שוב בינה מלאכותית יוצרת |
| visual | גב של כיתה מלאה מחשבים, בלי פנים |
| characters | שתיהן קופצות פנימה, נלהבות מדי |
| shot | wide |
| emotion | התלהבות |
| motion | בכל פעימה נולד עוד אייקון של אפליקציה מומצאת |
| search_en | students laptops classroom from behind wide |
| source_type | מאגר חופשי |
| effects | שכבה: שתי הדמויות + אייקונים |
| slots × beats | 1 × 4 |

### S04 · Verse
| שדה | |
|---|---|
| lyric_line | 2. עוד מטלה באורך הגלות |
| visual | מדפסת פולטת דפים בלי סוף |
| characters | אין |
| shot | close |
| emotion | חשד |
| motion | הדפים נערמים על הפעימה |
| search_en | printer printing paper close up |
| source_type | צילום עצמי / מאגר חופשי |
| effects | טקסט מונפש: 'עמוד 1 מתוך 2,000' |
| slots × beats | 1 × 4 |

### S05 · Verse
| שדה | |
|---|---|
| lyric_line | 2. עוד מטלה באורך הגלות |
| visual | שיירת גמלים במדבר |
| characters | שתי דמויות קטנות גוררות אחריהן מגילת מטלה ענקית |
| shot | wide |
| emotion | גלות, פשוטו כמשמעו |
| motion | פאן איטי |
| search_en | camel caravan desert wide |
| source_type | מאגר חופשי |
| effects | שכבה: הדמויות והמגילה |
| slots × beats | 1 × 4 |

### S06 · Verse
| שדה | |
|---|---|
| lyric_line | 3. ליאת לוחשת: זה פשוט לא ייתכן! |
| visual | מחשב מאיר לבד בחדר חשוך |
| characters | אין |
| shot | medium |
| emotion | משהו לא בסדר |
| motion | דחיפה קדימה, המד צונח מ-900 ל-400 |
| search_en | laptop glowing dark room medium shot |
| source_type | צילום עצמי / מאגר חופשי |
| effects | שכבה: מד טוקנים נכנס |
| slots × beats | 1 × 4 |

### S07 · Verse
| שדה | |
|---|---|
| lyric_line | 3. ליאת לוחשת: זה פשוט לא ייתכן! |
| visual | טקסט רץ על מסך |
| characters | ליאת לוחשת בשקט מוחלט, השיער שלה מתפרע |
| shot | close |
| emotion | ייאוש מאופק |
| motion | ליאת גדלה על הפעימה |
| search_en | text scrolling computer screen close up |
| source_type | צילום עצמי / מאגר חופשי |
| effects | שכבה: ליאת; מד טוקנים |
| slots × beats | 1 × 4 |

### S08 · Verse
| שדה | |
|---|---|
| lyric_line | 4. המודל שוב הוזה ומתעכב, המוח מתאבן |
| visual | תרנגולת צועדת בביטחון רב |
| characters | לבנת קפואה בצד, לא ממצמצת |
| shot | medium |
| emotion | הזיה |
| motion | גלגל טעינה מסתובב ונתקע, ואז חותמת 'עובדה מאומתת ✓' נוחתת |
| search_en | chicken walking confident medium shot |
| source_type | מאגר חופשי |
| effects | שכבה: לבנת; תשובת AI בדיונית: 'נפוליאון המציא את הטוסטר' |
| slots × beats | 1 × 4 |

### S09 · Verse (build)
| שדה | |
|---|---|
| lyric_line | 4. המודל שוב הוזה ומתעכב, המוח מתאבן |
| visual | שעון חול |
| characters | אין |
| shot | close |
| emotion | לחץ |
| motion | מד: 3 |
| search_en | hourglass sand running close up |
| source_type | מאגר חופשי |
| effects | מד טוקנים |
| slots × beats | 1 × 1 |

### S10 · Verse (build)
| שדה | |
|---|---|
| lyric_line | 4. המודל שוב הוזה ומתעכב, המוח מתאבן |
| visual | מחוג דלק על ריק |
| characters | אין |
| shot | detail |
| emotion | לחץ |
| motion | מד: 2, רועד |
| search_en | fuel gauge empty dashboard macro |
| source_type | מאגר חופשי |
| effects | מד טוקנים |
| slots × beats | 1 × 1 |

### S11 · Verse (build)
| שדה | |
|---|---|
| lyric_line | 4. המודל שוב הוזה ומתעכב, המוח מתאבן |
| visual | נר נכבה |
| characters | אין |
| shot | medium |
| emotion | ייאוש |
| motion | מד: 1, אדום |
| search_en | candle blowing out smoke |
| source_type | מאגר חופשי |
| effects | מד טוקנים |
| slots × beats | 1 × 1 |

### S12 · Verse (build)
| שדה | |
|---|---|
| lyric_line | 4. המודל שוב הוזה ומתעכב, המוח מתאבן |
| visual | אורות עיר או חדר כבים |
| characters | אין |
| shot | wide |
| emotion | ריסוק |
| motion | מד: 0 |
| search_en | lights turning off dark room wide, power outage city |
| source_type | צילום עצמי / מאגר חופשי |
| effects | מעבר מיוחד: קריסת טוקנים |
| slots × beats | 1 × 1 |

### S13 · Chorus
| שדה | |
|---|---|
| lyric_line | 5. לבנת וליאת, כל אחת מול מסך משלה |
| visual | שני מחשבים פתוחים בחושך |
| characters | שתיהן זו ליד זו, כל אחת מול מסך משלה, מוארות בכחול |
| shot | medium |
| emotion | בדידות משותפת |
| motion | הבהוב אור כחול עדין |
| search_en | two laptops dark room blue light |
| source_type | צילום עצמי / מאגר חופשי |
| effects | שכבה: שתי הדמויות |
| slots × beats | 2 × 2 |

### S14 · Chorus
| שדה | |
|---|---|
| lyric_line | 5. לבנת וליאת, כל אחת מול מסך משלה |
| visual | ידיים מקלידות מהר באור כחול |
| characters | אין |
| shot | close |
| emotion | טירוף |
| motion | רעידת מצלמה קלה |
| search_en | hands typing fast blue light close up |
| source_type | צילום עצמי / מאגר חופשי |
| effects | אין |
| slots × beats | 2 × 2 |

### S15 · Chorus
| שדה | |
|---|---|
| lyric_line | 6. נותנות נשמה, נותנות את הגרסה הכי בשלה |
| visual | רץ מרתון מותש, מרחוק או מהגב |
| characters | אין |
| shot | wide |
| emotion | נותנות את הכול |
| motion | הילוך איטי שננעל על הפעימה |
| search_en | exhausted marathon runner from behind wide |
| source_type | מאגר חופשי |
| effects | אין |
| slots × beats | 2 × 2 |

### S16 · Chorus
| שדה | |
|---|---|
| lyric_line | 6. נותנות נשמה, נותנות את הגרסה הכי בשלה |
| visual | אצבע מכה ב-Enter |
| characters | אין |
| shot | detail |
| emotion | אובססיה |
| motion | זום-פאנץ׳ על כל מכה |
| search_en | hitting enter key macro |
| source_type | צילום עצמי / מאגר חופשי |
| effects | טקסט מונפש: 'רק עוד פרומפט אחד' + מונה בדיוני 47, 312 |
| slots × beats | 2 × 2 |

### S17 · Chorus
| שדה | |
|---|---|
| lyric_line | 7. טובעות בפרומפטים, בלי שום נתיב |
| visual | ים סוער, גלים ענקיים |
| characters | אין |
| shot | wide |
| emotion | טביעה |
| motion | בועות צ׳אט צפות על הגלים |
| search_en | stormy ocean waves wide |
| source_type | מאגר חופשי |
| effects | שכבה: בועות פרומפט |
| slots × beats | 2 × 2 |

### S18 · Chorus
| שדה | |
|---|---|
| lyric_line | 7. טובעות בפרומפטים, בלי שום נתיב |
| visual | בועות אוויר מתחת למים |
| characters | שתי הדמויות שוקעות, לבנת עדיין מקלידה |
| shot | close |
| emotion | אין נתיב |
| motion | שקיעה איטית |
| search_en | underwater bubbles sinking close up |
| source_type | מאגר חופשי |
| effects | שכבה: שתי הדמויות |
| slots × beats | 2 × 2 |

### S19 · Chorus
| שדה | |
|---|---|
| lyric_line | 8. והמסך מהבהב, מסרב להגיב |
| visual | מסך ישן מהבהב עם רעש וגליץ׳ |
| characters | אין |
| shot | medium |
| emotion | קריסה |
| motion | חלונות שגיאה נערמים |
| search_en | old monitor flickering static glitch |
| source_type | מאגר חופשי |
| effects | שכבה: שגיאה 418: 'המודל יצא להפסקת קפה' |
| slots × beats | 1 × 2 |

### S20 · Chorus
| שדה | |
|---|---|
| lyric_line | 8. והמסך מהבהב, מסרב להגיב |
| visual | רקע גליץ׳ מטושטש (מ-S19) משני צידי קו שבור |
| characters | ליאת צורחת; לבנת קפואה, עפעף רועד |
| shot | split |
| emotion | אותה שגיאה, שתי תגובות |
| motion | הבעה מתחלפת בכל פעימה |
| search_en | (uses S19 clip) |
| source_type | דמויות שנוצרו + קטע S19 |
| effects | מסך מפוצל: 'שגיאה. נסו שוב' |
| slots × beats | 1 × 4 |

### S21 · Chorus
| שדה | |
|---|---|
| lyric_line | 8. והמסך מהבהב, מסרב להגיב |
| visual | שורת דומינו קורסת |
| characters | אין |
| shot | wide |
| emotion | קטרזיס |
| motion | הנפילה נגמרת על הפעימה |
| search_en | dominoes falling wide |
| source_type | מאגר חופשי |
| effects | אין |
| slots × beats | 1 × 2 |

### S22 · Outro
| שדה | |
|---|---|
| lyric_line | 9. הדד-ליין סוגר עלינו בלי שום רחמים |
| visual | מחוגי שעון מסתובבים מהר |
| characters | אין |
| shot | detail |
| emotion | הזמן בורח |
| motion | האצה |
| search_en | clock hands spinning fast time lapse macro |
| source_type | מאגר חופשי |
| effects | אין |
| slots × beats | 1 × 4 |

### S23 · Outro
| שדה | |
|---|---|
| lyric_line | 9. הדד-ליין סוגר עלינו בלי שום רחמים |
| visual | רכבת דוהרת אל המצלמה |
| characters | אין |
| shot | wide |
| emotion | הדד-ליין מגיע |
| motion | זום מהיר |
| search_en | train approaching camera fast wide |
| source_type | מאגר חופשי |
| effects | טקסט מונפש: 23:59 על הרכבת |
| slots × beats | 1 × 4 |

### S24 · Outro
| שדה | |
|---|---|
| lyric_line | 10. דוקטור יורם, רק תוסיף לנו טוקנים! |
| visual | כוסות קפה ריקות ליד חלון בשחר |
| characters | שתיהן פונות למצלמה, ידיים מתחננות |
| shot | medium |
| emotion | כנות מצחיקה |
| motion | כמעט בלי תנועה |
| search_en | empty coffee cups desk morning window |
| source_type | צילום עצמי / מאגר חופשי |
| effects | שכבה: שתי הדמויות |
| slots × beats | 1 × 4 |

### S25 · Outro
| שדה | |
|---|---|
| lyric_line | 10. דוקטור יורם, רק תוסיף לנו טוקנים! |
| visual | אצבע יורדת לאט אל Enter |
| characters | אין |
| shot | detail |
| emotion | תקווה אחרונה |
| motion | המד חוזר עם '1' בודד |
| search_en | finger hovering over enter key slow macro |
| source_type | צילום עצמי |
| effects | מד טוקנים; חיתוך בתנועה ל-S26 |
| slots × beats | 1 × 4 |

### S26 · Tail
| שדה | |
|---|---|
| lyric_line | ללא שירה |
| visual | מכסה מחשב נסגר, שחור |
| characters | אין |
| shot | medium |
| emotion | פאנץ׳ |
| motion | ההודעה מוקלדת על המכה האחרונה |
| search_en | closing laptop lid dark |
| source_type | צילום עצמי / מאגר חופשי |
| effects | טקסט: 'נגמרו הטוקנים. נסו שוב ביום רביעי, 15:00' |
| slots × beats | 1 × 8 |

כל המספרים, ההודעות והתשובות על המסך (מד הטוקנים, מונה הפרומפטים, שגיאה 418, נפוליאון) הם המצאה לצורך הסיפור.
