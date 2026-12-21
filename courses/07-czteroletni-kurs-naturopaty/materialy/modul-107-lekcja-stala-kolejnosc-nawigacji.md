# Moduł 107. Stała kolejność nawigacji w kursie

**Cel:** sprawdzisz, czy powtarzające się elementy nawigacji zachowują tę samą kolejność na różnych stronach kursu, także wtedy, gdy jedna strona ma dodatkowe menu.

## Teoria

Osoba, która nauczyła się szukać „Zadań” za „Lekcjami”, nie powinna szukać ich od początku przy każdym przejściu na inną stronę. Kryterium WCAG 2.2 **3.2.3 Spójna nawigacja** dotyczy względnej kolejności mechanizmów nawigacji powtarzających się w zbiorze stron. Nie wymaga identycznego układu całej strony. Dodatkowe podmenu nie musi naruszać kryterium, o ile nie zamienia kolejności wspólnych elementów. Innym przypadkiem jest zmiana kolejności zainicjowana przez samego użytkownika, np. przez wybrane ustawienie.

## Przykład rozwiązany

Porównujesz trzy tekstowe makiety. Kwadratowe nawiasy oznaczają odsyłacz występujący tylko na danej stronie.

- Strona wstępna: **Spis → Lekcje → Zadania**.
- Strona lekcji: **Spis → Lekcje → [W tej lekcji] → Zadania**.
- Strona zadania: **Spis → Zadania → Lekcje**.

Pomiń jednorazowy odsyłacz tylko na potrzeby porównania kolejności. Na pierwszych dwóch stronach wspólna sekwencja jest identyczna. Trzecia zamienia Zadania i Lekcje bez decyzji użytkownika. Przywróć ich kolejność; nie usuwaj potrzebnego podmenu z drugiej strony.

## Zadanie samodzielne

W fikcyjnym kursie powtarzają się mechanizmy „Plan”, „Indeks” i „Kontakt”.

1. Na stronie X widzisz: **Plan → [Rozdziały tej strony] → Indeks → Kontakt**.
2. Na stronie Y widzisz: **Plan → Kontakt → [Na skróty w tym ćwiczeniu] → Indeks**.
3. Na stronie Z uczestnik świadomie włączył osobiste ustawienie „Kontakt na początku”, po czym widzi: **Kontakt → Plan → Indeks**.

Która strona w domyślnym widoku wymaga poprawki względem X? Czy trzeba usuwać odsyłacze lokalne lub odbierać uczestnikowi ustawienie? Podaj też jedną czynność kontrolną po naprawie.

## Odpowiedź i uzasadnienie

Na X wspólna kolejność to **Plan → Indeks → Kontakt**. Na Y odwrócono kolejność Indeksu i Kontaktu: przywróć ją, zachowując potrzebny odsyłacz lokalny. Na Z zmiana wynika z wyboru użytkownika; sprawdź, czy po wyłączeniu ustawienia wraca kolejność domyślna. Po naprawie przejdź po nawigacji na kilku stronach klawiaturą i sprawdź też jej widoczną kolejność: identyczny wygląd sam nie dowodzi identycznego przebiegu nawigacji. To sprawdzenie jednego kryterium, nie pełny audyt dostępności.

Źródło: [W3C WAI, WCAG 2.2 – Consistent Navigation](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation.html).
