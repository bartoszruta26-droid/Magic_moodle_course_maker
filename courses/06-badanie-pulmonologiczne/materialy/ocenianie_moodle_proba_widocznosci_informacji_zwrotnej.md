# Ocenianie w Moodle: próba widoczności informacji zwrotnej

Karta odbioru do [konspektu kursu](../course.md) i [banku pytań o spirometrię](../question-bank/4_2.gift). Nie ustala zasad oceniania na produkcji. Celem jest sprawdzenie, czy próbny quiz pokazuje uczniowi odpowiedź w zamierzonym momencie i czy komentarz pasuje do wybranej opcji.

## Co sprawdzić w pliku, a co dopiero w podglądzie

- **GIFT:** w pytaniu `PUL_04_02_02` widoczny jest klucz i osobny komentarz po znaku `#` dla każdej opcji. To zapis treści, nie ustawienia momentu wyświetlenia.
- **Testowa aktywność Moodle:** w opcjach przeglądu próby sprawdź osobno widoczność odpowiedzi wzorcowej i komentarza do wybranej opcji. Gdy komentarz wyjaśnia właściwy tok rozumowania, może zdradzić klucz nawet przy wyłączonym polu odpowiedzi wzorcowej.

## Scenariusze odbioru

Wykonuj wyłącznie w kursie próbnym z osobnym kontem ucznia, bez danych rzeczywistych. Widok nauczyciela nie jest wynikiem próby ucznia.

| Scenariusz | Cel testu | Co zapisać |
| --- | --- | --- |
| Po oddaniu próby, przed zamknięciem testu zaliczeniowego | Przy założeniu opóźnionego ujawnienia uczeń nie widzi klucza ani komentarza, który go zdradza. | Sprawdź po oddaniu i ponownie później, ale wciąż przed zamknięciem. |
| Po zamknięciu testu zaliczeniowego | Jeśli scenariusz przewiduje udostępnienie klucza i komentarza po zamknięciu, oba są dostępne w przeglądzie. | Zapisz datę zamknięcia i faktycznie wyświetlone elementy. Jeżeli nie ustawiono zamknięcia, tego okna nie można odebrać. |
| Osobny quiz ćwiczeniowy | Dwie oddzielne próby z różnymi odpowiedziami pokazują właściwe komentarze, jeśli ten quiz ma je udostępniać. | Sprawdź treść dla właściwej i błędnej odpowiedzi; nie kopiuj ustawień do testu zaliczeniowego. |

**Wynik odbioru:** wersja Moodle · identyfikator pytania · rola testowa · faza · spodziewana widoczność · faktyczna widoczność · zaliczone / niezaliczone / nie sprawdzono.

**Stan tej karty:** odczytano pytanie w repozytorium i sprawdzono dokumentację. Nie importowano GIFT i nie wykonano prób na Moodle.

## Dokumentacja

- [MoodleDocs 5.2: opcje przeglądu quizu](https://docs.moodle.org/502/en/Quiz_settings).
- [MoodleDocs 5.2: informacja zwrotna w formacie GIFT](https://docs.moodle.org/502/en/GIFT_format#Feedback).
