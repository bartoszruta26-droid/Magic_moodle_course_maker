# Zadanie oceniane: wynik NUM i zapis ułamka w DICOM SR

**Cel:** rozpoznasz, które informacje są obowiązkowe przy zapisanym pomiarze, i sprawdzisz dodatkową reprezentację wymierną. **Punktacja: 8 pkt.**

## Przypomnienie i rozwiązany przykład

W makrze `Numeric Measurement` element zawierający wynik ma pojedynczą wartość `Numeric Value` oraz kod jednostki. Dodatkową reprezentację wymierną zapisuje się jako całkowity licznik i niezerowy mianownik bez znaku. Para nie zastępuje obowiązkowej wartości w polu `Numeric Value`.

**Przykład:** jeśli fikcyjny bezwymiarowy udział wynosi 0,125, to można go zapisać dokładnie w `Numeric Value`. Dodatkowa para 1 i 8 oznacza tę samą liczbę. Liczby w tabeli są podane po polsku; nie są dosłownymi ciągami znaków zakodowanymi w DICOM.

## Samodzielna ocena

Każdy wiersz opisuje fikcyjny wpis NUM z **jednym** elementem sekwencji pomiarowej i poprawnie wpisaną jednostką. Nie oceniaj innych pól raportu.

| Wpis | Numeric Value | Licznik | Mianownik |
| --- | ---: | ---: | ---: |
| A | 0,35 | brak | brak |
| B | brak | 7 | 20 |
| C | 0,35 | 7 | 0 |
| D | 0,35 | 7 | 20 |

1. Oceń każdy wpis na podstawie reguł z zadania. Uzasadnij.
2. Oblicz, jaką wartość przedstawia para w D. Zaproponuj po jednej minimalnej korekcie B i C, jeśli oba mają zachować zamierzony wynik 7/20.

**Źródło:** [DICOM PS3.3, C.18.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.html#sect_C.18.1). To analiza metadanych fikcyjnego raportu, nie interpretacja kliniczna.
