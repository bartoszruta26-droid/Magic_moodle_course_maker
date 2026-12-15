# Moodle 4.1: czy pytania GIFT trafiły do właściwej kategorii?

**Karta odbioru banku pytań.** Próba dotyczy wyłącznie pustej kopii szkoleniowej z dwiema fikcyjnymi kategoriami, nie importu do istniejącego kursu. Treść pytań jest organizacyjna, bez danych ani wiedzy klinicznej.

[Oficjalna dokumentacja formatu GIFT dla Moodle 4.1](https://docs.moodle.org/401/en/GIFT_format#Specifying_Categories) opisuje osobno kategorię wybraną na ekranie importu oraz dyrektywę kategorii w pliku. Przed pierwszą dyrektywą używana jest kategoria z ekranu. Aby dyrektywa zmieniła kategorię kolejnych pytań, trzeba włączyć odczyt kategorii z pliku.

Próbka do przepisania do osobnego pliku UTF-8 w kopii testowej:

~~~gift
::ENDO-FIX-A::Która odpowiedź ma literę A? {=A ~B}

$CATEGORY: Endo-fixture-druga

::ENDO-FIX-B::Która odpowiedź ma literę B? {~A =B}
~~~

| Próba | Oczekiwane rozmieszczenie |
| --- | --- |
| A. Wybierz na ekranie „Endo-fixture-pierwsza” i włącz kategorię z pliku. | A trafia do pierwszej kategorii; B do „Endo-fixture-druga” wskazanej w pliku. |
| B. W świeżej kopii znowu wybierz pierwszą kategorię i wyłącz kategorię z pliku. | Oba pytania pozostają w kategorii wybranej na ekranie. |
| C. Raport importu podaje „2”, ale oba pytania są w pierwszej kategorii w wariancie A. | Nie zaliczaj próby na podstawie samej liczby. Sprawdź ustawienie i ścieżkę kategorii; nie ponawiaj importu w tej samej kopii bez usunięcia przyczyny. |

**Odbiór:** zapisz wersję Moodle, ustawienie, kategorie oraz obie nazwy pytań. Sprawdź klucz przez podgląd obydwu pozycji. Kartę zweryfikowano jako zapis scenariusza; nie zastępuje importu w Moodle.
