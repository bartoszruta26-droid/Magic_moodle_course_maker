# 5.6. Liczba zapisana w TK a wynik po przeliczeniu

**Cel:** w fikcyjnych rekordach odtworzyć wartość po przeliczeniu i rozpoznać, kiedy nie można przypisać jednostki HU. **8 pkt.** Nie używamy obrazu pacjenta i nie ustalamy rozpoznania.

## Teoria

Moduł obrazu TK standardu DICOM opisuje zależność między liczbą zapisaną SV a wynikiem po liniowym przeliczeniu: **wynik = m × SV + b**. Współczynniki (m) i (b) należą do danego rekordu. Jednostkę trzeba znać z odpowiedniego opisu lub informacji o typie obrazu. W zadaniu typ obrazu nie jest podany: w tabeli „?” przy jednostce oznacza, że nie mamy podstaw do napisania HU. Przeliczenie liczb to inna czynność niż ustawienie jasności na ekranie.

## Rozwiązany przykład

W modelu A zapisano 1024, mnożnik 1 i przesunięcie −1024: otrzymujemy 0 HU. W modelu B ta sama liczba 1024 przy mnożniku 0,5 i przesunięciu −600 daje −88 HU. Równy zapis nie oznacza równego wyniku.

## Zadanie

| Rekord | SV | m | b | Jednostka wyniku |
|---|---:|---:|---:|---|
| P | 1100 | 1 | −1000 | HU |
| Q | 1100 | 2 | −2100 | HU |
| R | 1050 | 1 | −1000 | HU |
| S | 1100 | 1 | −1000 | ? |

1. Oblicz wynik dla każdego rekordu i przypisz jednostkę tylko tam, gdzie jest znana. (4 pkt)
2. Które spośród P, Q i R mają taki sam wynik w HU? O ile P przewyższa R? (2 pkt)
3. Czy można dopisać HU do S, skoro liczba po przeliczeniu zgadza się z P? Czy zmiana jasności ekranu wyjaśni brak jednostki? Uzasadnij każdą odpowiedź. (2 pkt)

[Źródło: DICOM PS3.3, moduł obrazu TK C.8.2.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.html).
