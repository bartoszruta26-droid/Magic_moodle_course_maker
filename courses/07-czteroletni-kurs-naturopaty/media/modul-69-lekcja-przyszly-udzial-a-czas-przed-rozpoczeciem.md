# Moduł 69. Nie przypisuj programu do dni sprzed jego rozpoczęcia

**Cel:** rozpoznać błąd przypisania czasu przed rozpoczęciem programu i poprawnie rozdzielić osobodni w fikcyjnych danych.

## Teoria

Wyobraź sobie obserwację, która dla wszystkich zaczyna się w dniu 0 i kończy wraz z pierwszym zdarzeniem albo w dniu 30. Część osób zaczyna program później. Żeby znaleźć się w grupie „kiedykolwiek uczestniczył”, trzeba dotrwać bez zdarzenia do dnia rozpoczęcia. Jeśli z góry zaliczymy cały wcześniejszy czas tych osób do czasu uczestnictwa, dopiszemy programowi dni, w których jeszcze nie działał i w których z definicji nie mogło wystąpić zdarzenie kończące obserwację u późniejszego uczestnika. To przykład błędu związanego z tzw. czasem nieśmiertelnym.

## Przykład rozwiązany

Jedna osoba rozpoczyna fikcyjny program w dniu 10 i kończy obserwację ze zdarzeniem w dniu 18. Zapis opisowy daje **10 osobodni przed rozpoczęciem i 8 osobodni po rozpoczęciu**. Zdarzenie przypada na drugi odcinek. Błędne przypisanie wszystkich 18 dni jako „w programie” dodaje do tego odcinka 10 dni spoza programu.

## Zadanie samodzielne

Liczymy długości odcinków jako różnice dni. Żadne zdarzenie nie następuje w dniu rozpoczęcia programu.

| Osoba | Rozpoczęcie programu | Koniec obserwacji |
|---|---:|---|
| A | dzień 10 | dzień 30, bez zdarzenia |
| B | nie rozpoczęła | dzień 5, zdarzenie |
| C | dzień 20 | dzień 25, zdarzenie |
| D | nie rozpoczęła | dzień 30, bez zdarzenia |

1. Podaj sumę osobodni przed rozpoczęciem (w tym czas osób, które nigdy nie zaczęły) i po rozpoczęciu. Ile zdarzeń przypada na każdy z tych czasów?
2. Ile osobodni błędnie trafiłoby do grupy „w programie”, gdyby A i C przypisać do niej od dnia 0?
3. Czy samo prawidłowe rozdzielenie osobodni wystarcza do ustalenia, że program spowodował różnicę?

### Odpowiedź i uzasadnienie

1. **65 osobodni bez programu** (10 + 5 + 20 + 30), jedno zdarzenie B; **25 osobodni po rozpoczęciu** (20 + 5), jedno zdarzenie C.
2. **30 osobodni** (10 dla A i 20 dla C). Błędna grupa miałaby 55 zamiast 25 osobodni po rozpoczęciu.
3. **Nie.** Przypisanie czasu naprawia błąd w tabeli opisowej, ale decyzja o rozpoczęciu może zależeć od innych cech osób lub zdarzeń w czasie. Analiza przyczynowa wymaga określenia porównywanych strategii i spójnego momentu kwalifikacji, przypisania oraz początku obserwacji.

**Źródło metodologiczne:** [Hernán i wsp., A structural description of biases that generate immortal time](https://pmc.ncbi.nlm.nih.gov/articles/PMC11598638/). Wszystkie dane ćwiczenia są fikcyjne.
