# 5.6. Liczność klatek w wielu instancjach – zadanie (8 pkt)

**Cel:** rozróżnisz liczbę odczytów, liczbę unikatowych klatek i minimalną liczność klatek w zestawie różnych instancji. To ćwiczenie wyłącznie na papierowych, fikcyjnych metadanych tomografii, nie interpretacja obrazów.

## Teoria i przykład

Numer klatki w DICOM odnosi się do określonej instancji SOP i zaczyna się od 1. Skrót X:2 w ćwiczeniu oznacza parę (instancja X, klatka 2). Jeżeli udokumentowano trzy odczyty X:2, X:2, Y:2, to są trzy zdarzenia odczytu, lecz dwa różne adresy. Gdy nie znamy pełnych liczności, zweryfikowany odczyt klatki 2 w X oznacza co najmniej dwie klatki X; analogicznie dla Y. Łączna dolna granica wynosi 2+2=4, nie 2 ani nie 3. Odsyłacz bez niezależnego potwierdzenia nie ustanawia takiej granicy.

## Zadanie samodzielne

Rejestr rozróżnia trzy różne instancje A, B i C. Odczyt oznacza tutaj potwierdzenie wskazanej klatki dokładnie tej instancji. W polu brak danych nie zakładaj zera.

| Instancja | Potwierdzona pełna liczność | Potwierdzone odczyty klatek (kolejno) | Odsyłacz, którego jeszcze nie sprawdzono |
|---|---:|---|---|
| A | 5 | 1, 4, 4 | — |
| B | brak | 2, 5 | — |
| C | brak | brak | 7 |

1. Oblicz liczbę zdarzeń odczytu i liczbę unikatowych odczytanych adresów; zapisz te adresy.
2. Dla A i B podaj pełną liczność lub dolną granicę liczności. Oblicz dolną granicę łącznej liczby klatek A+B.
3. Czy odsyłacz C:7 wystarcza do zwiększenia tej potwierdzonej granicy o 7? Czy brak odczytów C dowodzi, że C ma zero klatek? Uzasadnij.
4. W osobnej sytuacji niezależnie potwierdzono poprawny odczyt klatki C:7. Ile wynosi teraz dolna granica liczności w A+B+C? Ile różnych adresów rzeczywiście odczytano? Czy znasz całkowitą liczność?

Podstawa techniczna: [DICOM PS3.3, C.18.4 Image Reference Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.4.html). Nie wnioskuj o stanie klinicznym na podstawie liczności klatek.
