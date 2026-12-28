# Peninei Halakha Notes

Study notes on Shabbat ch. 1–30, Tefilla (Prayer) ch. 1–25, Kashrut ch. 20–37, Taharat Ha-mishpaḥa (Family Purity) ch. 1–10, Sukkot ch. 1–8, Pesaḥ ch. 1–16, and Zemanim ch. 11–16 (Ḥanuka and Purim). Live site: https://peninei-halakha.dailylearning.workers.dev/

Bilingual (English / עברית) student notes and review quizzes on Rav Eliezer Melamed's *Peninei Halakha*:

- **Shabbat**, chapters 1–30 (from the meaning of Shabbat through Muktzeh, children, a non-Jew's melakha, ma'aseh Shabbat, the sick, eruvin and teḥumin)
- **Tefilla** (Prayer), chapters 1–25 (from the meaning of prayer and the minyan through Shema, the Amida, Birkat Kohanim, Kaddish, Minḥa and Ma'ariv)
- **Kashrut**, chapters 20–37 (from Terefot through the food industry), summarized from the Hebrew
- **Taharat Ha-mishpaḥa** (Family Purity), chapters 1–10 (meaning, stains, harḥakot, seven clean days, tevila, vesatot, the bride, the new mother, mikva'ot), summarized from the Hebrew
- **Sukkot**, chapters 1–8 (the sukka, the four species, Hoshana Rabba, Shemini Atzeret, Simḥat Torah, Hak'hel)
- **Pesaḥ**, chapters 1–16 (ḥametz, kitniyot, kashering, matza, erev Pesaḥ, the Haggada and the Seder)
- **Zemanim**, chapters 11–16: Ḥanuka (11–13) and Purim (14–16)

These are a student's notes in my own words, not a psak. For practical questions, ask a rav. Full text on Sefaria: [Shabbat](https://www.sefaria.org/Peninei_Halakhah%2C_Shabbat.1.1?lang=bi) · [Tefilla](https://www.sefaria.org/Peninei_Halakhah%2C_Prayer.1.1?lang=bi) · [Sukkot](https://www.sefaria.org/Peninei_Halakhah%2C_Sukkot.1.1?lang=bi) · [Pesaḥ](https://www.sefaria.org/Peninei_Halakhah%2C_Pesach.1.1?lang=bi) · [Kashrut](https://www.sefaria.org/Peninei_Halakhah%2C_Kashrut.20.1?lang=he) · [Family Purity](https://www.sefaria.org/Peninei_Halakhah%2C_Family_Purity.1.1?lang=he) · [Zemanim](https://www.sefaria.org/Peninei_Halakhah%2C_Zemanim.11.1?lang=bi).

The site opens in Hebrew on a home page with a card for each book. Ḥanuka and Purim get separate cards, but inside they are one book (Zemanim ch. 11–16). Inside a book, the chapters (and the current chapter's sections) are in a side toolbar: on the left in English, on the right in Hebrew. On phones it collapses to dropdowns.

## Layout

- `ch/NN.en.md`, `ch/NN.he.md`, `ch/NN.quiz.json` – Shabbat notes and quiz per chapter
- `tefilla/NN.en.md`, `tefilla/NN.he.md`, `tefilla/NN.quiz.json` – Tefilla notes and quiz per chapter
- `kashrut/NN.en.md`, `kashrut/NN.he.md`, `kashrut/NN.quiz.json` – Kashrut notes and quiz per chapter
- `tahara/NN.en.md`, `tahara/NN.he.md`, `tahara/NN.quiz.json` – Family Purity notes and quiz per chapter
- `sukkot/NN.*`, `pesach/NN.*` – Sukkot and Pesaḥ notes and quiz per chapter, same three files
- `zemanim/NN.en.md`, `zemanim/NN.he.md`, `zemanim/NN.quiz.json` – Ḥanuka and Purim notes and quiz per chapter
- `template.html` – page template
- `build.py` – builds `index.html` from all the books: `pip install markdown && python3 build.py .`
- `index.html` – the built, self-contained site

To add a book, add a folder of chapter files and an entry in `BOOKS` in `build.py` (plus its title, card text and links in `template.html`).

Links: `#en` / `#he` open the home page; `#en-5` is Shabbat ch. 5; `#en-p17` is Tefilla ch. 17; `#he-u3` is Sukkot ch. 3; `#he-h16` is Pesaḥ ch. 16; `#he-k25` is Kashrut ch. 25; `#en-t5` is Family Purity ch. 5; `#he-z14` is Zemanim ch. 14 (Purim); add `-quiz` for the quiz.
