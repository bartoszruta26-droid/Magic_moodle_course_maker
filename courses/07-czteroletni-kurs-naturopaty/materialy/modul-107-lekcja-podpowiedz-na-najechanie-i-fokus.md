# Moduł 107. Czy dodatkową podpowiedź da się przeczytać i zamknąć?

**Cel:** sprawdź trzy zachowania dodatkowej podpowiedzi w fikcyjnej lekcji internetowej i nazwij wykrytą barierę.

## Teoria

WCAG 2.2, kryterium 1.4.13 (AA), dotyczy dodatkowej treści wyświetlanej i ukrywanej w reakcji na najechanie wskaźnikiem lub fokus klawiatury. Własną podpowiedź zasłaniającą treść uczestnik powinien móc zamknąć bez przesuwania fokusu lub wskaźnika. Gdy pojawia się przez najechanie, powinien dać się przesunąć wskaźnik na samą podpowiedź bez jej ukrywania. Podpowiedź powinna też pozostać do chwili usunięcia wyzwalacza, świadomego zamknięcia albo utraty aktualności. W3C opisuje wyjątek od obowiązku zamykania, gdy dodatkowa treść informuje o błędzie danych lub niczego nie zasłania ani nie zastępuje. To nie zwalnia z pozostałych wymagań mających zastosowanie.

## Przykład rozwiązany

Po najechaniu na etykietę „Źródło” pojawia się autorska podpowiedź, która zasłania część akapitu. Można na nią najechać i nie znika sama, ale nie da się jej zamknąć bez odsunięcia wskaźnika. Spełnia warunki najechania i utrzymania treści w tym scenariuszu, lecz brakuje jej zamknięcia bez zmiany położenia. Można dodać np. obsługę Escape, która zamyka podpowiedź i pozostawia fokus tam, gdzie był.

## Praktyka samodzielna

Dwie własne podpowiedzi fikcyjnego kursu pojawiają się zarówno po najechaniu, jak i po ustawieniu fokusu. Ich informacje nie tracą aktualności podczas próby:

- **A:** niczego nie zasłania, ale znika po dwóch sekundach, mimo że fokus pozostaje na wyzwalaczu.
- **B:** zasłania fragment karty, można ją zamknąć Escape bez zmiany fokusu. Nie znika samoczynnie, ale znika podczas przesunięcia wskaźnika z przycisku na podpowiedź.

Wskaż inną usterkę w każdej wersji. Napisz, jak sprawdzisz poprawkę bez patrzenia wyłącznie na zrzut ekranu.

## Odpowiedź i uzasadnienie

A narusza utrzymanie treści. Brak zasłaniania może zwalniać z zamknięcia bez przenoszenia fokusu, nie uzasadnia jednak dwusekundowego limitu. B nie pozwala najechać na podpowiedź; poprawny Escape nie usuwa tej bariery. Dla A ustaw fokus klawiszem Tab, zostaw go i obserwuj, czy treść pozostaje. Dla B najedź na wyzwalacz, a następnie na podpowiedź; sprawdź też Escape bez przesuwania wskaźnika i utratę fokusu w osobnych próbach. Wynik potwierdza te scenariusze, nie całą dostępność lekcji.

Źródło: [W3C: WCAG 2.2, 1.4.13, Content on Hover or Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html).
