# Moodle 4.1: zaliczenie a warunki ukończenia quizu

**Cel:** w fikcyjnej kopii quizu odróżnić otrzymanie oceny, osiągnięcie progu zaliczenia i ukończenie aktywności. Załóż próg 6/10, natychmiast widoczne oceny, pytanie oceniane automatycznie i brak dodatkowych warunków poza tymi opisanymi w danym wierszu.

| Wynik i ustawienie | Osiągnięcie progu | Oczekiwany stan ukończenia |
| --- | --- | --- |
| 5/10; włączono otrzymanie oceny, bez wymagania oceny zaliczającej. | Nie. | Sama wystawiona ocena spełnia warunek ukończenia; w raporcie można odróżnić ukończenie bez zaliczenia. |
| 5/10; włączono także wymaganie oceny zaliczającej, a uczestnik ma jeszcze dozwolone próby. | Nie. | Warunek oceny zaliczającej nie jest spełniony. W tym przypadku nie zaliczono aktywności jako ukończonej. |
| 6/10; włączono otrzymanie oceny i wymaganie oceny zaliczającej. | Tak, dokładnie na granicy. | W podanych warunkach aktywność jest ukończona z zaliczeniem. |

**Klucz (4 punkty):** po 1 punkcie za rozróżnienie progu i ukończenia w każdym wierszu. Dodatkowy punkt: w kopii testowej sprawdź osobno przypadek wyczerpania wszystkich prób, bo dokumentacja Moodle przewiduje ukończenie także bez osiągnięcia progu w ustawieniu liczby prób. W raporcie zapisz ocenę, stan ukończenia i ustawienia; nie wyciągaj wniosków z samej ikony.

Źródło: [MoodleDocs 4.1, Activity completion settings: Quiz completion settings](https://docs.moodle.org/401/en/Activity_completion_settings#Quiz_completion_settings). Karta jest planem odbioru z dokumentacji, nie wynikiem z działającej instancji.
