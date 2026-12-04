# Stan źródeł i bramki wydania — 2026-12-04

Odczyt źródeł na d51b5a1a511521d9b94aad48955d47617d34587d. GitHub API releases?per_page=5 zwróciło pustą listę; nie jest to dowód braku tagów ani wdrożeń. Nie wykonywano publikacji.

| Komponent | Wersja źródłowa | Dowód |
|---|---|---|
| Python | 0.2.0 | magic_moodle/__init__.py; dynamiczna wersja setuptools |
| Moodle | 0.1.19 alpha; 2026120403 | version.php, wymaga Moodle >=4.1.0 |
| ChatGPT | 0.2.0 | plugin.json i .codex-plugin/plugin.json |

Macierz rzeczywiście zweryfikowana na 0927c2d35941bc51c427cf09df3bc38a3f068286:
- [Core CI 47402947240](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47402947240): sukces Python 3.10/3.12.
- [Moodle CI 47402947414](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47402947414): sukces PHP 8.1, Moodle 4.1, MariaDB 10.6; odczyt kroków potwierdził test integracyjny, natywny backup, restore, inspekcję oraz odtworzenie full/compact.
- Stan produkcyjnego Moodle: nieodczytany. Test nie jest deklaracją zgodności wszystkich wersji PHP/Moodle.

Dodano test zgodności nazw i wersji obu manifestów ChatGPT oraz trzech niezależnych wierszy wersji w README. Weryfikacja pakietu wymaga oddzielnego build i odczytu metadanych artefaktu; publikacja wymaga zgody, pełnego CI aktualnego SHA i kontroli pakietów. Kamień milowy 0.2.1 pozostaje otwarty do pełnego odbioru. Nie zmieniono istniejących harmonogramów ani checkpointów.
