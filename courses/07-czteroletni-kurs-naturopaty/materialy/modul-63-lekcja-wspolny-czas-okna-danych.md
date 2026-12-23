# Moduł 63. Wspólna oś czasu przy wyborze danych do oceny

**Cel:** przeliczyć daty z przesunięciem względem UTC i ustalić, które rekordy spełniają wcześniej określone kryterium czasowe.

## Teoria

Godzinę z przesunięciem `+02:00` przeliczamy na UTC, odejmując dwie godziny; dla `−03:00` dodajemy trzy godziny. Może się zmienić także data. W tym ćwiczeniu okno jest lewostronnie domknięte: obejmuje początek, ale nie chwilę końca. Godziny bez informacji o przesunięciu nie traktujemy jako UTC ani nie odgadujemy jej na podstawie innych rekordów.

## Rozwiązany przykład

Okno zaczyna się 10 czerwca o 23:30 UTC i kończy 11 czerwca o 00:30 UTC. Wpis „11 czerwca 01:30 +02:00” to 10 czerwca 23:30 UTC i należy do okna. Wpis „10 czerwca 21:30 −03:00” to 11 czerwca 00:30 UTC i nie należy do okna. W obu przypadkach data lokalna różni się od daty po przeliczeniu.

## Zadanie

W fikcyjnym przeglądzie dokumentacji pakietu szkoleniowego tym samym oknem objęto potwierdzone odczyty ze znanym przesunięciem. Kolumna „kompletny” odnosi się do informacji o wersji dokumentu, nie do jakości klinicznej.

| Wpis | Czas w zapisie źródłowym | Kompletny |
|---|---|---|
| A | 11 czerwca 01:45 +02:00 | tak |
| B | 10 czerwca 21:10 −03:00 | nie |
| C | 11 czerwca 00:15 UTC | tak |
| D | 11 czerwca 02:30 +02:00 | nie |
| E | 11 czerwca 00:05, przesunięcie nieznane | nie |

Przelicz znane czasy na UTC. Wskaż rekordy w oknie i podaj udział kompletnych wśród nich. Co zmieni się, jeśli źródło potwierdzi, że czas E był zapisany w UTC?

## Odpowiedź i uzasadnienie

A przypada 10 czerwca o 23:45 UTC; B 11 czerwca o 00:10 UTC; C pozostaje o 00:15 UTC. Wszystkie trzy należą do okna, więc kompletne są **2 z 3**. D wypada dokładnie o 00:30 UTC, poza oknem według ustalonej reguły. Status E pozostaje nieustalony, a nie „poza oknem”. Po potwierdzeniu UTC E wchodzi do mianownika i wynik wynosi **2 z 4**. To zmiana zbioru uwzględnionego w ocenie, nie poprawa ani pogorszenie danych już sprawdzonych.

Źródło: [RFC 3339, sekcja 4.2, przesunięcia numeryczne względem UTC](https://www.rfc-editor.org/rfc/rfc3339.html#section-4.2). Wszystkie dane są fikcyjne.
