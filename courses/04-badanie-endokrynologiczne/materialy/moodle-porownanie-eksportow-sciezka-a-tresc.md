# Moodle XML: zmiana ścieżki kategorii a zmiana treści pytania

**Cel:** przeprowadzić porównanie dwóch fikcyjnych eksportów części banku pytań z endokrynologii. Na potrzeby ćwiczenia klucze E-01, E-02 i E-03 pochodzą z pomocniczej listy redakcyjnej; nie są tytułami ani identyfikatorami, które Moodle ma gwarantować po imporcie.

| Klucz | Eksport A: kategoria; fragment treści | Eksport B: kategoria; fragment treści | Co się zmieniło? |
| --- | --- | --- | --- |
| E-01 | Endokrynologia/Laboratorium; „Podaj jednostkę z wydruku” | Endokrynologia/Laboratorium podstawowe; „Podaj jednostkę z wydruku” | Tylko ścieżka kategorii. |
| E-02 | Endokrynologia/Obrazowanie; „Odczytaj datę sporządzenia opisu” | Endokrynologia/Obrazowanie; „Odczytaj datę wykonania badania” | Zmieniło się polecenie mimo tej samej kategorii. |
| E-03 | Endokrynologia/Dokumentacja; „Wskaż autora zapisu” | Endokrynologia/Dokumentacja; „Wskaż autora zapisu” | W dwóch porównanych polach nie stwierdzono zmiany. |

**Klucz (3 punkty):** po 1 punkcie za poprawną klasyfikację każdej pary. Dwa eksporty mogą mieć tę samą liczność i zgodne tytuły, mimo że pytanie zmieniło znaczenie albo kategorię. Do pełnego odbioru zmian osobno sprawdź typ pytania, warianty i punktację odpowiedzi, jeżeli występują; ten przykład sprawdza tylko ścieżkę i treść. Nie utożsamiaj wpisu `type="category"` z pytaniem punktowanym.

**Źródło:** [MoodleDocs 4.1: Moodle XML](https://docs.moodle.org/401/en/Moodle_XML_format), znaczniki kategorii, nazwy i treści. To karta do porównania, nie gotowy plik importu. Nie sprawdzano ani nie modyfikowano aktywnego banku.
