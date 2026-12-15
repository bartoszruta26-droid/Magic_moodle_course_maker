# Karta odbioru Moodle: limit próby a zamknięcie quizu

**Zakres:** fikcyjny quiz w kopii kursu, bez aktywnych prób. Karta sprawdza dwa ustawienia czasu i odrębne ustawienie zakończenia, nie ocenę treści medycznej.

## Ustawienie testowe

Quiz otwiera się o 14:00, zamyka o 15:00, a limit rozpoczętej próby to 20 minut. Ustaw i zanotuj regułę automatycznego przesłania po upływie czasu. Wszystkie godziny w poniższym przykładzie są z jednego dnia i tej samej strefy; nie ma innych wyjątków niż podany w C.

| Konto fikcyjne | Start i wyjątek | Planowany koniec do sprawdzenia |
| --- | --- | --- |
| A | Start 14:30, bez wyjątku | 14:50: wcześniej kończy się indywidualny limit. |
| B | Start 14:50, bez wyjątku | 15:00: wcześniej zamyka się quiz. |
| C | Start 14:50, zamknięcie przesunięte dla użytkownika na 15:15, limit nadal 20 minut | 15:10: późniejsze zamknięcie nie wydłużyło samego limitu. |

## Odbiór

1. Na każdym fikcyjnym koncie sprawdź konfigurację i czas rozpoczęcia. Odczytaj zegar próby, a po zakończeniu zapisz status przesłania i czas z raportu.
2. Przy rozbieżności najpierw sprawdź strefę czasową, aktywny wyjątek i ustawienie zachowania po upływie czasu. Nie uznawaj samego zniknięcia zegara za dowód przesłania odpowiedzi.
3. Jeżeli celem jest dostosowanie pełnego czasu, sprawdź **zarówno** zamknięcie quizu, jak i limit próby. Nie stosuj tej karty do nadpisania uprawnień lub ocen w działającym kursie.

**Źródło:** [MoodleDocs 4.5: Quiz settings](https://docs.moodle.org/405/en/Quiz_settings), sekcje „Timing” i „Group and User overrides”.
