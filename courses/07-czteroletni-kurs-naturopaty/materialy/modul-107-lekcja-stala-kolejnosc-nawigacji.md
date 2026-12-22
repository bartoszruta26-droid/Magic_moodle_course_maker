# Moduł 107 · Stała kolejność nawigacji mimo nowych odsyłaczy

**Cel:** sprawdź, czy kolejność powtarzanych elementów nawigacji została zachowana na różnych stronach projektu.

## Teoria

W zestawie powiązanych stron odbiorca powinien móc przewidzieć, w jakiej kolejności znajdzie powtarzające się elementy nawigacji. WCAG 2.2, kryterium 3.2.3, wymaga zachowania ich kolejności **względem siebie**, chyba że to użytkownik inicjuje zmianę. Dodatkowy odsyłacz lub podmenu może zmienić numer pozycji na liście, nie zmieniając kolejności wspólnych pozycji. Nie chodzi o identyczną liczbę odsyłaczy ani o położenie co do piksela.

## Rozwiązany przykład

W fikcyjnym projekcie edukacyjnym na stronie „Wprowadzenie” widnieją kolejno: „Spis treści”, „Ćwiczenia”, „Materiały”. Na stronie „Rozdział” jest: „Spis treści”, „Słownik rozdziału”, „Ćwiczenia”, „Materiały”. Po pominięciu lokalnego „Słownika rozdziału” kolejność pozostaje taka sama. „Ćwiczenia” mają inną pozycję liczbową, ale nadal występują po „Spisie treści” i przed „Materiałami”.

## Samodzielna praktyka

Porównaj z kolejnością bazową: „Start”, „Lekcje”, „Kontakt”.

1. Strona A: „Start”, „Zapowiedź tygodnia”, „Lekcje”, „Kontakt”.
2. Strona B: „Start”, „Kontakt”, „Lekcje”. Tę kolejność narzucił szablon.
3. Na stronie C odbiorca wybiera w ustawieniach własną kolejność i przenosi „Kontakt” przed „Lekcje”.

Który przypadek wymaga poprawki z tego powodu? Zapisz sposób porównania dwóch stron projektu za pomocą klawiatury, uzupełniając go sprawdzeniem kolejności widocznej lub odczytywanej przez czytnik.

## Odpowiedź i uzasadnienie

A zachowuje kolejność wspólnych odsyłaczy. B odwraca parę „Lekcje” i „Kontakt”; w domyślnym menu trzeba przywrócić ich relację. C to zmiana zainicjowana przez odbiorcę, a nie inna kolejność wynikająca z przejścia na kolejną stronę. Na dwóch stronach przejdź klawiszem Tab po wspólnym menu i zapisz wspólne pozycje w napotkanej kolejności. Porównaj to z kolejnością prezentacji dla używanej metody odbioru. Osobno zaznacz pozycje lokalne i nie myl zachowania kolejności menu z pełnym audytem fokusu lub dostępności.

Źródło: [W3C, WCAG 2.2: 3.2.3 Consistent Navigation](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation). Ćwiczenie dotyczy fikcyjnych stron projektu, nie ustawień działającego kursu.
