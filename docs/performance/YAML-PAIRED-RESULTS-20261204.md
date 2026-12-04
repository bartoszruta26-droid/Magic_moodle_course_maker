# YAML — wyniki eksperymentu parowanego, 2026-12-04

Status: zmierzony eksperyment, bez zmiany loadera produkcyjnego.

- [Kandydat i harness d51b5a1](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/commit/d51b5a1a511521d9b94aad48955d47617d34587d).
- [CI 47405496769](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47405496769): success; pozostałe cztery workflow dla SHA również success.
- Artefakt 15879867254, zweryfikowany ZIP SHA-256 f743322bd5632e353b641234a19388b85694ef14cf3bd23660791be0ee55e502.
- Python 3.12.16, Linux x86_64, PyYAML 6.0.4; 609 przypadków, w tym 592 pliki MED.10; trzy rozgrzewki, 30 par dla każdego rozmiaru.

| Elementy | Mediana SafeLoader ms | Mediana CSafeLoader ms | Przyspieszenie | p95 SafeLoader ms | p95 CSafeLoader ms |
|---:|---:|---:|---:|---:|---:|
| 100 | 14.165886 | 1.753666 | 8.07787x | 16.933694 | 2.079261 |
| 1000 | 145.5271855 | 21.1231655 | 6.88946x | 152.398088 | 24.875286 |
| 10000 | 1527.4090565 | 262.993685 | 5.80778x | 1573.315379 | 299.334151 |

Wszystkie trzy rozmiary spełniają próg czasu >=1.20x i p95 <=1.05. Oba bezpieczne loadery zgodnie odrzuciły niedozwolone znaczniki Python w zbiorze testowym. Zgodność kategorii błędu nie oznacza identycznych komunikatów ani typów wszystkich potencjalnych wartości. Nie zbadano jeszcze izolowanego RSS, złośliwych rekurencyjnych aliasów ani pełnej ścieżki ładowania kursu. Decyzja: kontynuować pomiary i zachować SafeLoader w produkcji do odbioru. Nie zastępować bezpiecznego loadera przez Loader/CLoader. Nie przypisywać wyniku wydajności całego AI ani nowemu kodowi C++/Rust.
