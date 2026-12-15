# Moodle 4.1: blokada oceny a widoczność w dzienniku

**Cel:** rozróżnić zakaz aktualizacji oceny od wstrzymania jej pokazywania uczestnikowi. Przykłady z fikcyjnego kursu dotyczą jednej pozycji quizu w dzienniku. Nie ma ręcznych nadpisań, dodatkowych ograniczeń ani blokady na poziomie indywidualnej oceny.

| Przykład | Blokada pozycji | Ukrycie pozycji | Oczekiwany wynik w dzienniku |
| --- | --- | --- | --- |
| A | Tak | Nie | Uczestnik widzi zapisaną ocenę; quiz nie może jej zaktualizować w tej pozycji. |
| B | Nie | Tak | Uczestnik nie widzi oceny; samo ukrycie nie blokuje aktualizacji z quizu. |
| C | Tak | Tak | Uczestnik nie widzi oceny, a quiz nie aktualizuje pozycji. Wyłączenie ukrycia pokaże zapisaną wartość, lecz nie usunie blokady. |

**Klucz (3 punkty):** po jednym punkcie za wiersz, jeżeli odpowiedź osobno uwzględnia widoczność i aktualizację. Widok przeglądu próby quizu ma własne ustawienia; ćwiczenie nie rozstrzyga, co widać w przeglądzie próby.

**Weryfikacja w kopii testowej:** jako prowadzący zapisz przykładową ocenę i odnotuj ustawienia pozycji. Na fikcyjnym koncie uczestnika sprawdź raport ocen. Po kontrolowanej zmianie wyniku w aktywności sprawdź oddzielnie, czy zmieniła się zapisana ocena w dzienniku. Nie wykonuj próby na rzeczywistych ocenach.

Źródła: [MoodleDocs: blokowanie ocen](https://docs.moodle.org/401/en/Grade_locking), [MoodleDocs: ukrywanie ocen](https://docs.moodle.org/401/en/Grade_hiding). Oczekiwane wyniki zestawiono na podstawie dokumentacji; nie testowano działającego kursu.
