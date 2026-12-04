# GIFT — wyniki eksperymentu parowanego, 2026-12-04

Status: zmierzony eksperyment optymalizacji Python, nie publikacja wersji.

- Referencja: [fb0597d](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/commit/fb0597d4770de9d777a2fb3197f3ac88d0bed434).
- Kandydat: [c6aed58](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/commit/c6aed58a39beb02c6d4b92551734b465926406d0).
- [CI porównania 47402677918](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47402677918): success.
- Artefakt 15878347960, ZIP SHA-256 zweryfikowany po pobraniu: fb4ed2a4f77c294557c9965c2e3a49a064633beadd6d08a4a5536b5d7365c3c1.
- Python 3.12.16; Linux x86_64, glibc 2.43; 3 rozgrzewki, 30 pomiarów parowanych na rozmiar, naprzemienna kolejność. 403 przypadki zgodności (w tym 139 plików GIFT MED.10), bez różnic. Wszystkie pięć workflow dla kandydata zakończone sukcesem.

| Pytania | Mediana referencji ms | Mediana kandydata ms | Przyspieszenie | p95 referencji ms | p95 kandydata ms | Próg czasu 1.20x / p95 <=1.05 |
|---:|---:|---:|---:|---:|---:|---|
| 100 | 1.8935635 | 1.8243295 | 1.03795x | 1.983595 | 1.864686 | nie (mały zysk, brak regresji) |
| 1000 | 26.5445485 | 18.8655915 | 1.40704x | 27.953554 | 22.070493 | tak |
| 10000 | 990.220459 | 200.9359825 | 4.92804x | 995.381489 | 204.922231 | tak |

Kandydat liczy znaki nowej linii tylko w kolejnych odcinkach tekstu, zamiast wielokrotnie przeszukiwać cały wcześniejszy prefiks. Zachowano oryginalną semantykę match.start(), błędy i numerację linii. Przy 10000 pytań mediana czasu spadła o około 79.7%. Przy 100 pytaniach brak spełnienia progu przyspieszenia, ale p95 nie pogorszyło się.

Decyzja eksperymentalna: zachować zoptymalizowany Python jako następny kandydat referencyjny do porównania Rust/C++, nie przypisywać tej poprawie przyspieszenia całej pracy AI. Pomiar RSS osobno dla obu wariantów, kontrolowany cold cache, pozostałe obciążenia i pełny pipeline nie zostały porównane. Ogólna bramka native GO/NO-GO oraz publikacja pozostają otwarte. Nie uruchomiono Moodle produkcyjnego. Dowody odnoszą się do wskazanego SHA, nie automatycznie do kolejnych commitów.
