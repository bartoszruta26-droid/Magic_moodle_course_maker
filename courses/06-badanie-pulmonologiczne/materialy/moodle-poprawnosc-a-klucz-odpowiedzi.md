# Moodle 4.1: informacja o błędzie a pokazanie klucza

**Cel:** sprawdzić, czy uczestnik testowego quizu pulmonologii otrzymuje tylko ocenę swojego zaznaczenia, czy także wskazanie poprawnej opcji. Użyj fikcyjnego pytania z opcjami A, B i C; klucz to C, a uczestnik zaznaczył A. We wszystkich wariantach włączono „Próba” w tym samym okresie przeglądu, ale nie pokazuje się punktów ani komentarzy.

| Wariant | Co sprawdzić na koncie uczestnika |
| --- | --- |
| Włączono wskazanie poprawności, wyłączono prawidłową odpowiedź. | A jest oznaczone jako błędne. Samo to oznaczenie nie rozstrzyga, czy poprawne jest B, czy C. |
| Włączono wskazanie poprawności i prawidłową odpowiedź. | Widać, że A jest błędne oraz że klucz to C. |
| Wyłączono oba pola. | Nadal widać własne zaznaczenie A, bez oznaczenia jego poprawności i bez klucza. |

**Klucz (3 punkty):** po 1 punkcie za opisanie widoku w każdym wariancie. Zapisz osobno własne zaznaczenie, jego oznaczenie i ujawnioną opcję. Przy dwóch opcjach nawet sama informacja o błędzie może ujawnić klucz przez eliminację.

Źródło: [MoodleDocs 4.1, opcje przeglądu quizu](https://docs.moodle.org/401/en/Quiz_settings#Review_options). Oczekiwania wynikają z dokumentacji; nie sprawdzano ich na żywej instancji Moodle.
