# Moodle: nadpisanie pojedynczej oceny a blokada pozycji quizu

**Cel:** ustalić, czy rozbieżność między wynikiem próby a dziennikiem dotyczy jednej osoby, czy całej pozycji. Wszystkie dane są fikcyjne. W każdej symulacji sprawdź oba statusy zamiast zgadywać na podstawie wyświetlanej liczby.

| Przykład | Flaga przy ocenie danej osoby | Blokada pozycji quizu | Co dokumentujemy? |
| --- | --- | --- | --- |
| A | Nadpisano | Nie | Nadpisanie dotyczy tej oceny. Nie odnotowano blokady całej pozycji. |
| B | Brak nadpisania | Tak | Pozycja nie przyjmuje aktualizacji z modułu quizu. Nie ma dowodu ręcznego nadpisania tej oceny. |
| C | Nadpisano | Tak | Są dwa odrębne stany. Sama zmiana jednego nie uzasadnia wniosku, że drugi stan zniknął. |

**Klucz (3 punkty):** po 1 punkcie za wskazanie zakresu i osobne odnotowanie obu stanów w każdym wierszu. Status pozycji sprawdza się w ustawieniach dziennika, a nadpisanie przy konkretnej ocenie. Karta nie zaleca odblokowywania pozycji ani kasowania nadpisania; skutki takiej zmiany trzeba sprawdzić w fikcyjnym kursie.

**Źródła MoodleDocs:** [blokada pozycji dziennika (4.1)](https://docs.moodle.org/401/en/admin/setting/gradeitemsettings) i [nadpisanie oceny quizu w dzienniku (4.2)](https://docs.moodle.org/402/en/Quiz_FAQ). Test na działającej instancji nie został wykonany.
