# Moduł 107. Większe odstępy w tekście bez utraty treści i działania

**Cel:** Sprawdzisz, czy fikcyjna strona kursu zachowuje treść i działanie po zmianie czterech odstępów w tekście.

## Teoria

Nie każdy uczestnik wygodnie czyta tekst z domyślnymi odstępami. Część osób zwiększa odstęp między literami, słowami, akapitami i wierszami. Kryterium WCAG 2.2 1.4.12 mówi o tym, co się dzieje po zmianie, a nie nakazuje autorowi jednego wyglądu na starcie. Dla polskiej strony w HTML sprawdzamy jednocześnie cztery wartości odniesione do wielkości pisma: wysokość wiersza co najmniej 1,5 raza, odstęp po akapicie co najmniej 2 razy, odstęp między literami co najmniej 0,12 raza, a między słowami co najmniej 0,16 raza. W tej próbie nie zmieniamy wielkości pisma ani innych stylów.

Układ może się zmienić: podpis przycisku może zająć dwa wiersze, a karta być wyższa. Utrata tekstu, nałożenie etykiety na inną treść lub niedostępna czynność to inny wynik niż samo przestawienie elementów.

## Przykład rozwiązany

Na próbnej stronie z tekstem 16 px ustawiamy kolejno 24 px, 32 px, 1,92 px i 2,56 px. Po zastosowaniu wszystkich ustawień podpis „Zobacz uzasadnienie” przechodzi do dwóch wierszy. Jest czytelny, przycisk rośnie i nadal otwiera tę samą treść. W tej próbie nie ma utraty treści ani funkcji. Gdyby sztywna wysokość obcięła słowo „uzasadnienie”, sam fakt, że nadal można kliknąć, nie wystarczyłby do zaliczenia.

## Ćwiczenie samodzielne

Na drugiej makiecie tekst ma 20 px. Po zastosowaniu wszystkich czterech wartości A pokazuje pełne polecenie i ma działający przycisk. W B końcówka polecenia znika pod kartą. W C polecenie widać całe, ale nałożony pasek blokuje przycisk.

1. Oblicz cztery wartości w pikselach.
2. Oceń A, B i C osobno. Jeśli jest problem, nazwij, czy dotyczy treści, czy działania.
3. Czy domyślnie luźne odstępy zastąpią samą próbę zmiany? Uzasadnij.

## Odpowiedź i uzasadnienie

1. **30 px** wiersz, **40 px** po akapicie, **2,4 px** między literami, **3,2 px** między słowami.
2. A przechodzi pokazaną próbę; B traci część treści, C traci możliwość wykonania czynności. To ocena trzech podanych stanów, nie pełny audyt całego kursu.
3. Nie. Sprawdzamy reakcję na wszystkie cztery zmiany jednocześnie. W prawdziwej stronie trzeba następnie odczytać treść i wykonać czynność, także wtedy, gdy komponent zmieni rozmiar.

[Program kursu, moduł 107](../course.md#rok-iv--semestr-viii) · [W3C: WCAG 2.2, zrozumienie kryterium 1.4.12](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html). Ćwiczenie opisuje fikcyjne makiety; nie zastępuje testu Moodle w przeglądarce.
