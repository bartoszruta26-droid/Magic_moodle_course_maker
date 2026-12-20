# Zadanie oceniane: Indeks wymiaru a rzeczywisty czas echa

Moduł 5.11 · Zasady interpretacji wyników badań obrazowych · 8 pkt · ok. 15 minut  
[Wróć do programu](../../course.md)

## Cel i teoria

Uporządkujesz fikcyjne klatki wieloklatkowego obiektu DICOM i odczytasz ich metadane. Kolejność elementów `Dimension Index Sequence` określa znaczenie kolejnych liczb w `Dimension Index Values`. Są to indeksy logiczne od 1, nie fizyczne wartości atrybutu wskazanego przez `Dimension Index Pointer`. Jeśli aplikacja stosuje określony w sekwencji porządek prezentacji, pierwszy wymiar ma najwyższy priorytet. Kolejność zapisu klatek nie musi być taka sama.

## Przykład rozwiązany

Jeśli lista wymiarów to **[pozycja w stosie, efektywny czas echa]**, para **(2, 1)** wskazuje drugi indeks pozycji i pierwszy indeks czasu echa. Gdy wskazany atrybut klatki zawiera **15 ms**, zapisujesz „15 ms”, a nie „1 ms”.

## Wykonaj samodzielnie

W syntetycznym obiekcie wymiary występują w kolejności **[efektywny czas echa, pozycja w stosie]**. Tabela pokazuje kolejność klatek w pliku. Wszystkie wiersze pochodzą z jednej organizacji wymiarów.

| Klatka | Dimension Index Values | Wskazany atrybut Effective Echo Time |
|---|---|---:|
| A | (2, 1) | 35 ms |
| B | (1, 2) | 12 ms |
| C | (1, 1) | 12 ms |
| D | (2, 2) | 35 ms |

1. Rozpisz oba indeksy klatki A i podaj rzeczywisty czas echa. **2 pkt**
2. Ułóż klatki do prezentacji rosnąco według pierwszego wymiaru, a przy remisie według drugiego. Wyjaśnij, dlaczego lista może się różnić od kolejności pliku. **2 pkt**
3. Oblicz różnicę czasów echa między D i B. Wyjaśnij, co oznacza różnica między ich pierwszymi indeksami i dlaczego nie podaje różnicy w milisekundach. **2 pkt**
4. Inny obiekt podaje kolejność **[pozycja w stosie, efektywny czas echa]** i parę **(2, 1)**, lecz wyciąg nie zawiera atrybutu z czasem echa. Co wiesz o indeksach, a czego nie możesz wpisać jako odczytanej wartości? **2 pkt**

Źródło: [DICOM PS3.3, C.7.6.17 i C.7.6.17.1: Multi-frame Dimension Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.17.html). Przykłady służą wyłącznie czytaniu metadanych.
