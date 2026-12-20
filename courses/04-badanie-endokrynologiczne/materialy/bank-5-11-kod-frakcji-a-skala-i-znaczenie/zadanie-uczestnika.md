# 5.11. Czy ta sama liczba w masce oznacza tę samą frakcję?

**Cel:** przeliczyć zakodowaną wartość DICOM SEG FRACTIONAL i określić, co uzyskana frakcja opisuje. Dane są fikcyjne; nie używamy obrazów klinicznych.

## Teoria

W DICOM SEG typu FRACTIONAL liczbę zapisaną w próbce dzielimy przez wartość `Maximum Fractional Value` z tego obiektu. Metadane `Segmentation Fractional Type` określają znaczenie ilorazu: `PROBABILITY` opisuje prawdopodobieństwo zajęcia przestrzeni przez daną właściwość, a `OCCUPANCY` jej udział w objętości woksela. To nie są równoważne miary. Wartość większa niż zadeklarowane maksimum wykracza poza zakres i nie powinna być po cichu obcinana przez osobę interpretującą zapis.

## Przykład rozwiązany

Zapisana wartość 100 przy maksimum 200 odpowiada frakcji 0,50. Ta sama wartość 100 przy maksimum 125 odpowiada 0,80. Nawet przy równych frakcjach z dwóch masek trzeba sprawdzić, czy oba obiekty opisują tę samą wielkość.

## Zadanie (8 pkt)

| Fikcyjna maska | Typ frakcji | Wartość zapisana | Maksimum |
| --- | --- | ---: | ---: |
| A | OCCUPANCY | 60 | 120 |
| B | OCCUPANCY | 90 | 180 |
| C | PROBABILITY | 60 | 120 |
| D | OCCUPANCY | 121 | 120 |

1. Przelicz A, B i C. Wskaż parę o tej samej wartości i tym samym rodzaju miary.
2. Wyjaśnij różnicę między zapisami A i C mimo takiej samej liczby.
3. Oceń zakres D. Zapisz, którą informację trzeba zweryfikować u źródła, zamiast publikować wynik jako 100%.

Źródło: [DICOM PS3.3, typ frakcji i maksimum](https://dicom.nema.org/medical/dicom/2025d/output/chtml/part03/sect_C.8.20.2.3.html).
