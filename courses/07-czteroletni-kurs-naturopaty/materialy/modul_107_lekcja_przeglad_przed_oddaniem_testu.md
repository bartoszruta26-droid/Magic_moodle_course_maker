# Moduł 107. Przed wysłaniem testu: zobacz odpowiedzi, popraw, potwierdź

## Cel
Po tej lekcji rozpoznasz, czy ekran przed ostatecznym oddaniem testu pozwala faktycznie przejrzeć i poprawić odpowiedzi, czy tylko prosi o potwierdzenie.

## Teoria
WCAG 2.2, kryterium 3.3.4 (poziom AA), obejmuje między innymi strony wysyłające odpowiedzi uczestnika testu. Wystarczy co najmniej jedna z trzech dróg: wysłanie można odwrócić, system sprawdza dane wejściowe pod kątem błędów i pozwala je poprawić albo przed ostatecznym wysłaniem można przejrzeć, poprawić i potwierdzić informacje. To ostatnie nie oznacza wyświetlania klucza odpowiedzi. Uczestnik ma widzieć, **co sam zaznaczył**, i móc to zmienić.

## Przykład rozwiązany
W fikcyjnym teście uczestnik przez pomyłkę zaznaczył B przy pytaniu 2 zamiast C. Wersja A przed wysłaniem pokazuje tylko „Czy na pewno?” i przyciski „Tak” i „Nie”. Nie wyświetla odpowiedzi, niczego nie sprawdza, a wysłania nie da się cofnąć. Samo „Tak” nie dowodzi spełnienia kryterium. Wersja B pokazuje „Pytanie 2: B”, ma odsyłacz „Zmień odpowiedź na pytanie 2”, a po poprawce pokazuje „Pytanie 2: C”. Wysyła dopiero po osobnej aktywacji przycisku „Oddaj test”. W tym scenariuszu wersja B realizuje drogę przeglądu, poprawy i potwierdzenia.

## Zadanie
W projekcie końcowym kursu sprawdzasz fikcyjny test klawiaturą. Przegląd pokazuje wybraną odpowiedź w pytaniu 1 oraz brak odpowiedzi w pytaniu 2. Odsyłacz „Popraw pytanie 2” otwiera pole, ale po wpisaniu odpowiedzi formularz natychmiast wysyła cały test. Nie ma cofnięcia ani automatycznego sprawdzania danych. Czy to pełna droga przeglądu i potwierdzenia? Zaproponuj zmianę i podaj moment, w którym sprawdzisz, że test jeszcze nie został wysłany.

## Odpowiedź i uzasadnienie
Nie. Uczestnik może zobaczyć i poprawić odpowiedź, ale poprawka sama finalizuje wysłanie. Po zmianie należy wrócić do przeglądu bez wysyłania, pokazać nową odpowiedź i umożliwić osobne potwierdzenie. W próbie klawiaturą po wpisaniu odpowiedzi wróć do przeglądu: ma pokazać nową odpowiedź, a test nadal ma być niewysłany. Dopiero aktywacja „Oddaj test” ma zakończyć próbę. Ta kontrola dotyczy jednej ścieżki, nie pełnego audytu dostępności kursu.

Źródło: [W3C, WCAG 2.2, objaśnienie kryterium 3.3.4](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html).
