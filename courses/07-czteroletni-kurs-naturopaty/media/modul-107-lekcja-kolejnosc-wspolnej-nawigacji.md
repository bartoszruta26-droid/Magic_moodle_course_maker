# Moduł 107. Ta sama nawigacja nie musi mieć tylu samych pozycji

**Cel:** sprawdzić, czy powtarzające się elementy menu zachowują względną kolejność między stronami kursu.

## Teoria

Osoba korzystająca z klawiatury, czytnika ekranu lub dużego powiększenia nie powinna szukać znanego menu od nowa na każdej podstronie. WCAG 2.2, kryterium **3.2.3 (AA)**, wymaga, aby nawigacja powtarzana na stronach tego samego zestawu zachowywała kolejność względem innych powtarzających się elementów, chyba że zmianę zainicjuje użytkownik. Nie znaczy to, że menu na każdej stronie musi mieć identyczną liczbę pozycji.

## Przykład rozwiązany

Na stronie „Projekt” menu ma kolejność: **Plan → Materiały → Kontakt**. Na stronie „Instrukcja”: **Plan → Słownik tej lekcji → Materiały → Kontakt**. Po odłożeniu na bok odsyłacza lokalnego pozostaje ten sam ciąg: Plan, Materiały, Kontakt. Samo dodanie Słownika nie narusza tej kolejności. Gdyby kurs sam przeniósł Kontakt przed Materiały na stronie „Instrukcja”, odwróciłby kolejność dwóch powtarzających się pozycji.

## Zadanie samodzielne

Domyślne menu kursu to **Start → Lekcje → Zaliczenie**. Oceń trzy niezależne warianty na innej podstronie tego samego kursu:

1. **Start → Ćwiczenie tej lekcji → Lekcje → Zaliczenie**.
2. **Start → Zaliczenie → Lekcje**, bo autor strony chce podkreślić zbliżający się termin.
3. **Zaliczenie → Start → Lekcje**, po tym jak uczestnik sam włączył ustawienie „Zaliczenie na początku”.

Zapisz, w którym wariancie widzisz naruszenie 3.2.3. Zaproponuj zmianę, która wyróżni termin bez przestawiania stałej nawigacji.

### Odpowiedź i uzasadnienie

1. **Nie ma naruszenia z powodu wstawienia elementu.** Trzy wspólne pozycje mają tę samą kolejność.
2. **Naruszenie:** Lekcje i Zaliczenie zamieniły się miejscami, a zmianę wprowadził autor, nie uczestnik. Termin można pokazać w osobnym komunikacie pod menu, zostawiając stałą kolejność.
3. **Nie ma naruszenia z powodu tej zmiany:** zainicjował ją uczestnik. Wyjątek nie obejmuje domyślnych przestawień narzuconych bez jego działania.

W projekcie końcowym porównaj co najmniej dwie rzeczywiste podstrony w kolejności widocznej i w odczycie sekwencyjnym. Ćwiczenie ocenia tylko jedno kryterium, nie całą dostępność serwisu.

**Źródło:** [W3C, WCAG 2.2, wyjaśnienie 3.2.3: Consistent Navigation](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation.html).
