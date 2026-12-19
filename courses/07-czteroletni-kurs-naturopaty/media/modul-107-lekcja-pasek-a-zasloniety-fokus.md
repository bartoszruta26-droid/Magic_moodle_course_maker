# Moduł 107. Lekcja: pasek na stronie a zasłonięty przycisk

**Cel:** sprawdzisz za pomocą klawiatury, czy element z fokusem został całkowicie zasłonięty przez treść strony, i odróżnisz to od częściowego zasłonięcia.

## Teoria

Fokus oznacza element, na którym zadziała teraz klawiatura. Przycisk może znajdować się we właściwym miejscu kolejności Tab, a mimo to zniknąć pod przyklejonym paskiem lub wysuwanym panelem. Kryterium WCAG 2.2 **2.4.11 (AA)** wymaga, aby element otrzymujący fokus nie został całkowicie zakryty przez treść utworzoną przez autora. Warunek **2.4.12 (AAA)** jest surowszy: nie powinna zostać zakryta żadna część elementu. To inna kontrola niż sprawdzenie, czy obrys fokusu jest widoczny.

Położenie przesuwalnego panelu oceń w jego ustawieniu początkowym. Jeżeli to uczestnik otworzył nakładkę, a element da się odsłonić bez przechodzenia do innego elementu fokusem, w ocenie 2.4.11 tej sytuacji nie traktuje się jak całkowitego ukrycia przez autora.

## Przykład rozwiązany

Na papierowym schemacie lekcji przycisk „Sprawdź odpowiedź” ma wysokość 40 jednostek. Automatyczny pasek u dołu zasłania przy pierwszym przejściu Tab dolne 15 jednostek. Pozostałe 25 jest widoczne: w tej próbie przycisk nie narusza 2.4.11, ale jest częściowo zasłonięty, więc nie spełnia 2.4.12. Gdy w węższym widoku ten sam pasek zasłoni całe 40 jednostek, 2.4.11 nie jest spełnione. Uczestnik nadal może użyć klawisza Enter, ale to nie znaczy, że widzi, który przycisk uruchamia.

## Ćwiczenie samodzielne

Narysuj przycisk jako prostokąt i przykryj go kartką, która reprezentuje nakładkę. Wyobraź sobie, że przycisk właśnie otrzymał fokus. Dla każdej sytuacji oceń **tylko 2.4.11** i wskaż fakt przesądzający o wyniku.

1. Stały nagłówek zasłania cały przycisk „Dalej”. Uczestnik sam nie otwierał nagłówka.
2. Uczestnik otworzył pomoc. Zakrywa ona cały przycisk „Dalej”, ale Escape zamyka pomoc, pozostawiając fokus na tym samym przycisku.
3. Panel zasłania cały przycisk w położeniu początkowym; można go odsunąć myszą, lecz początkowo pozostaje nieruchomy.

Następnie w fikcyjnej lekcji testowej zaproponuj jedną zmianę usuwającą problem z punktu 1 i opisz, jak sprawdzisz ją za pomocą Tab i Shift+Tab w szerokim i wąskim widoku.

## Odpowiedź i uzasadnienie

1. **Nie spełnia** 2.4.11: element jest całkowicie zasłonięty przez stałą treść strony.
2. **To nie jest naruszenie 2.4.11** w podanych warunkach: nakładkę otworzył sam uczestnik i może ją zamknąć bez zmiany fokusu. Gdyby Escape przenosił fokus na inny element, tego uzasadnienia nie można by użyć.
3. **Nie spełnia** 2.4.11: rozstrzyga początkowe położenie, nie rezultat ręcznego odsunięcia.

Przykładowa poprawka: umieść nagłówek w zwykłym przepływie strony zamiast nakładać go na treść. Przejdź do „Dalej” z poprzedniego elementu przez Tab i z następnego przez Shift+Tab. Powtórz w obu szerokościach widoku. W każdym przejściu sprawdź, czy fokus jest na właściwym przycisku, czy przycisk jest widoczny i czy widać oznaczenie fokusu. To próba jednego fragmentu lekcji, a nie audyt całego kursu.

- [Program kursu: moduł 107](../course.md)
- [W3C: WCAG 2.2, kryterium 2.4.11 i uwagi o nakładkach](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum)
- [W3C: WCAG 2.2, kryterium 2.4.12](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-enhanced.html)
