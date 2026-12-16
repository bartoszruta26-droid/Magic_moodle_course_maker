# Moodle 4.1: pytanie losowe z kategorii lub z podkategoriami

**Cel:** w fikcyjnej kopii quizu endokrynologii sprawdzić, które pytania mogą wejść do puli, gdy zmienia się zakres kategorii. W kategorii A zapisano pytanie P. W podkategorii A1 zapisano Q i R. W niezależnej kategorii B zapisano S. Wszystkie pytania są dostępne do użycia. Quiz losuje jedno pytanie; nie ustawiono filtrów tagów.

| Ustawienie pozycji losowej | Pula do sprawdzenia |
| --- | --- |
| Wybrano kategorię A, bez włączania podkategorii. | Tylko P. Q i R są niżej w hierarchii. |
| Wybrano kategorię A z podkategoriami. | P, Q i R. Niezależna kategoria B nie jest częścią A. |
| Wybrano wyłącznie A1. | Q i R. Wybranie podkategorii nie dodaje pytań z kategorii nadrzędnej. |

**Klucz (3 punkty):** po 1 punkcie za każdą poprawną pulę. Odczytaj ustawienie kategorii i jej zakres, zanim wyciągniesz wnioski z testu uczestnika. Jedna wylosowana pozycja nie wystarcza do ustalenia pełnej puli. Test nie zmienia klucza ani oceny uczestnika.

Źródła: [MoodleDocs 4.1, budowanie quizu](https://docs.moodle.org/401/en/Building_Quiz) i [formularz pytań losowych Moodle 4.1](https://github.com/moodle/moodle/blob/MOODLE_401_STABLE/mod/quiz/addrandomform.php). Oczekiwania wynikają z dokumentacji i kodu formularza; nie zmieniano Moodle i nie uruchamiano losowania.
