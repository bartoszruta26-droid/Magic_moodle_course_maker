# Moodle 4.1: komentarz do opcji a moment ujawnienia klucza

**Cel:** sprawdzić, czy wcześniejsze okno przeglądu ujawnia odpowiedź mimo wyłączenia pola „Prawidłowa odpowiedź”. W fikcyjnym quizie poprawna jest opcja C, a uczestnik wybrał A. Komentarz do opcji A brzmi: „W tym ćwiczeniu wskazówka prowadzi do podpisu pod tabelą”. Tylko opcja C odpowiada temu podpisowi.

| Wariant dla zatwierdzonej próby | Co może zobaczyć uczestnik |
| --- | --- |
| W przeglądzie bezpośrednio po oddaniu włączono „Próba” i komentarz specyficzny dla odpowiedzi, ale wyłączono klucz. | Komentarz może pośrednio wskazać C już wtedy, choć nie ma osobnego pola z kluczem. |
| Komentarz specyficzny dla odpowiedzi jest wyłączony bezpośrednio po oddaniu i później, gdy quiz jest otwarty. Włączono go razem z „Próba” dopiero po zamknięciu quizu. | Wczesne okna nie pokazują tego komentarza; po zamknięciu może on wskazać C. Inne źródła wskazówek oceniaj oddzielnie. |
| Ustawiono komentarz tylko po zamknięciu, ale quiz nie ma daty zamknięcia. | To okno nie rozpocznie się w takiej konfiguracji. Nie obiecuj późniejszego pojawienia się komentarza bez zmiany ustawień. |

**Klucz (3 punkty):** po 1 punkcie za rozpoznanie treści i jej dostępności w czasie. Na koncie uczestnika w kopii testowej oceniaj oba wcześniejsze okna osobno. Sam brak pola z kluczem nie czyni komentarza neutralnym.

Źródło: [MoodleDocs 4.1, opcje przeglądu quizu](https://docs.moodle.org/401/en/Quiz_settings#Review_options). Oczekiwane zachowanie wynika z dokumentacji; nie zmieniano Moodle i nie testowano konta uczestnika.
