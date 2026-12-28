import markdown,re,json,sys
d=sys.argv[1]
T={1:("Introduction","פתיחה"),2:("Preparing for Shabbat","הכנות לשבת"),3:("Shabbat Times","זמני השבת"),4:("Lighting Shabbat Candles","הדלקת נרות שבת"),5:("Torah and Prayer on Shabbat","תורה ותפילה בשבת"),6:("Laws of Kiddush","הלכות קידוש"),7:("Shabbat Meals and Melaveh Malka","סעודות שבת ומלווה מלכה"),8:("Havdala and Motza'ei Shabbat","הבדלה ומוצאי שבת"),9:("Principles of the Melakhot","כללי המלאכות"),10:("Bishul (Cooking)","בישול"),
11:("Borer (Separating)","בורר"),12:("Food Preparation","הכנת מאכלים"),13:("Melakhot of Clothing","מלאכות הבגד"),
14:("Personal Grooming","הטיפול בגוף"),15:("Boneh and Soter","בונה וסותר"),16:("Mav'ir and Mekhabeh","מבעיר ומכבה"),
17:("Electricity","חשמל ומכשיריו"),18:("Kotev, Moḥek, Tzove'a","כותב, מוחק וצובע"),19:("Agricultural Melakhot","מלאכות שבצומח"),
20:("Animals","בעלי חיים"),21:("Hotza'ah (Carrying)","הוצאה"),22:("The Spirit of Shabbat","צביון השבת"),23:("Muktzeh","מוקצה"),
24:("Children","דיני קטן"),25:("A Non-Jew's Melakha","מלאכת גוי"),26:("Ma'aseh Shabbat and Lifnei Iver","מעשה שבת ולפני עיוור"),
27:("Pikuaḥ Nefesh and the Dangerously Ill","פיקוח נפש וחולה"),28:("Illness That Is Not Life-Threatening","חולה שאינו מסוכן"),29:("Eruvin","עירובין"),30:("Teḥum Shabbat","תחומי שבת")}
K={20:("Terefot","טריפות"),21:("Ḥelev and Gid Ha-nasheh","חלב וגיד הנשה"),22:("Blood and Kashering Meat","דם והכשרת הבשר"),
23:("Sheratzim (Insects)","שרצים"),24:("Food from Live Animals","מזון מהחי"),25:("Meat and Milk","בשר בחלב"),
26:("Waiting between Meat and Milk","דיני ההפסקה"),27:("Decrees on Gentiles' Food","הגזירות על מאכלי גויים"),28:("Pat and Bishul Akum","פת ובישולי גויים"),
29:("Gentiles' Wine and Drinks","יין ומשקאות גויים"),30:("Milk and Dairy Products","חלב ומוצריו"),31:("Tevilat Kelim","טבילת כלים"),
32:("Principles of Kashering Utensils","כללי הכשרת כלים"),33:("Kashering a Kitchen","הכשרת כלים ומטבח"),34:("Mixtures","דיני תערובות"),
35:("Types of Absorption","סוגי בליעות"),36:("Dangers","סכנות"),37:("The Food Industry","תעשיית המזון")}
Z={11:("Ḥanuka: History and Meaning","ימי החנוכה"),12:("Lighting the Ḥanuka Candles","הדלקת נרות חנוכה"),13:("Where and When to Light","מקום וזמן ההדלקה"),
14:("The Month of Adar","חודש אדר"),15:("Purim and Reading the Megilla","פורים ומקרא מגילה"),16:("The Mitzvot of Joy and Kindness","מצוות השמחה והחסד")}
F={1:("Family Purity: Meaning and Background","טהרת המשפחה"),2:("Blood and Stains","דם וכתם"),3:("The Harḥakot","איסורי הרחקה"),
4:("The Seven Clean Days","שבעה נקיים"),5:("Tevila","טבילת טהרה"),6:("Perisha and Vesatot","פרישה ווסתות"),
7:("Asking a Rav; Medical Exams","שאלת חכם ובדיקה רפואית"),8:("The Bride","כלה"),9:("The New Mother","יולדת"),10:("Mikva'ot","מקוואות")}
P={1:("Fundamentals of Prayer","יסודות הלכות תפילה"),
2:("The Minyan","המניין"),
3:("The Place of Prayer","מקום התפילה"),
4:("The Ḥazan and Mourner's Kaddish","החזן וקדיש של אבלים"),
5:("Preparing for Prayer","הכנות לתפילה"),
6:("Nusaḥ and Customs","הנוסחים ומנהגי העדות"),
7:("Waking Up","השכמת הבוקר"),
8:("Morning Hand Washing","נטילת ידיים שחרית"),
9:("Birkhot Ha-shaḥar","ברכות השחר"),
10:("Birkhot Ha-Torah","ברכת התורה"),
11:("Times of Shema and Shaḥarit","זמן קריאת שמע ותפילת שחרית"),
12:("Before Shaḥarit","לקראת תפילת שחרית"),
13:("Korbanot","סדר קורבנות"),
14:("Pesukei De-zimra","פסוקי דזמרה"),
15:("Keriat Shema","קריאת שמע"),
16:("Birkhot Keriat Shema","ברכות קריאת שמע"),
17:("The Amida","תפילת עמידה"),
18:("Errors, Additions and Omissions","טעויות, הזכרות ושכחה"),
19:("The Ḥazan's Repetition",'חזרת הש"ץ'),
20:("Birkat Kohanim","ברכת כהנים"),
21:("Nefilat Apayim and Taḥanun","נפילת אפיים ותחנונים"),
22:("Torah Reading","מדיני קריאת התורה"),
23:("End of Shaḥarit and Kaddish","סיום שחרית ודיני קדיש"),
24:("Minḥa","תפילת מנחה"),
25:("Ma'ariv","תפילת מעריב")}
U={1:("The Meaning of Sukkot","חג הסוכות"),
2:("Laws of the Sukka","הלכות סוכה"),
3:("Dwelling in the Sukka","ישיבה בסוכה"),
4:("The Four Species","ארבעת המינים"),
5:("Taking the Lulav","נטילת לולב"),
6:("Hoshana Rabba","הושענא רבה"),
7:("Shemini Atzeret and Simḥat Torah","שמיני עצרת ושמחת תורה"),
8:("Hak'hel","הקהל")}
H={1:("The Meaning of Pesaḥ","משמעות החג"),
2:("What Is Ḥametz","כללי איסור חמץ"),
3:("Getting Rid of Ḥametz","מצוות השבתת חמץ"),
4:("The Search for Ḥametz","בדיקת חמץ"),
5:("Bitul and Bi'ur","ביטול חמץ וביעורו"),
6:("Selling Ḥametz","מכירת חמץ"),
7:("Ḥametz Mixtures","תערובת חמץ"),
8:("Kosher for Pesaḥ","מהלכות כשרות לפסח"),
9:("Kitniyot","קטניות"),
10:("Principles of Kashering","כללי הגעלת כלים"),
11:("Kashering the Kitchen","הכשרת המטבח"),
12:("Matza","הלכות מצה"),
13:("Erev Pesaḥ","ערב פסח"),
14:("Erev Pesaḥ on Shabbat","ערב פסח שחל בשבת"),
15:("The Haggada","ההגדה"),
16:("Seder Night","ליל הסדר")}
# book code, source folder, chapter titles, section-id prefix
BOOKS=[('s','ch',T,''),('p','tefilla',P,'p'),('u','sukkot',U,'u'),('h','pesach',H,'h'),('k','kashrut',K,'k'),('t','tahara',F,'t'),('z','zemanim',Z,'z')]
def conv(path,pre):
    h=markdown.markdown(open(path,encoding='utf-8').read(),extensions=['tables','sane_lists'],tab_length=4)
    parts=[p for p in re.split(r'(?=<h2>)',h) if p.strip()]
    h='\n'.join(f'<section id="{pre}{i}">{p}</section>' for i,p in enumerate(parts))
    h=re.sub(r'<td>✓',r'<td><span class="y">✓</span>',h); h=re.sub(r'<td>✗',r'<td><span class="n">✗</span>',h)
    h=h.replace('<li>✓','<li><span class="y">✓</span>').replace('<li>✗','<li><span class="n">✗</span>')
    return h
chaps=[];data={}
for b,folder,titles,pre in BOOKS:
    data[b]={}
    for n in titles:
        for l in ('en','he'):
            chaps.append(f'<div class="chap" data-book="{b}" data-ch="{n}" data-lang="{l}" lang="{l}" dir="{"rtl" if l=="he" else "ltr"}" hidden><h3 class="ctag" hidden></h3>{conv(f"{d}/{folder}/{n}.{l}.md",f"{l}-{pre}{n}-")}</div>')
        data[b][n]={'t':{'en':titles[n][0],'he':titles[n][1]},'quiz':json.load(open(f'{d}/{folder}/{n}.quiz.json',encoding='utf-8'))}
js=lambda b:json.dumps(data[b],ensure_ascii=False).replace('</','<\\/')
t=open(f'{d}/template.html',encoding='utf-8').read().replace('{{CHAPTERS}}','\n'.join(chaps)).replace('{{DATAK}}',js('k')).replace('{{DATAZ}}',js('z')).replace('{{DATAT}}',js('t')).replace('{{DATAP}}',js('p')).replace('{{DATAU}}',js('u')).replace('{{DATAH}}',js('h')).replace('{{DATA}}',js('s'))
open(f'{d}/index.html','w',encoding='utf-8').write(t)
for b,_,_,_ in BOOKS: print(b, len(data[b]),'chapters,', sum(len(v['quiz']) for v in data[b].values()),'questions')
print(len(t),'bytes')
