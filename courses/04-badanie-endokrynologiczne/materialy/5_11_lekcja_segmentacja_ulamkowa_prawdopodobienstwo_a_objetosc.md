# 5.11. Segmentacja ułamkowa: prawdopodobieństwo to nie część objętości

**Cel:** obliczysz wartość ułamkową i odczytasz, czy opisuje prawdopodobieństwo obecności segmentu, czy zajętą część objętości wokselu.

## Teoria

Woksel to mała komórka obrazu przestrzennego. W obiekcie segmentacji DICOM typu `FRACTIONAL` podziel zakodowaną wartość przez `Maximum Fractional Value` (wartość odpowiadającą pełnemu udziałowi lub prawdopodobieństwu 1). Dopiero `Segmentation Fractional Type` określa znaczenie ilorazu:

- `PROBABILITY`: prawdopodobieństwo, że zaznaczana cecha jest obecna w przestrzeni tego wokselu. Nie mówi, jaką część wokselu zajmuje.
- `OCCUPANCY`: udział objętości wokselu zajęty przez zaznaczaną cechę. Nie mówi, z jakim prawdopodobieństwem cecha jest obecna.

Źródło: [DICOM PS3.3, C.8.20.2.3.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.2.3.html#sect_C.8.20.2.3.2).

## Rozwiązany przykład

W dwóch fikcyjnych nakładkach zapisano wartość 60 przy maksimum 100. W A typ to `PROBABILITY`: 60/100 = 0,60, czyli prawdopodobieństwo obecności wynosi 60% według zapisanej segmentacji. W B typ to `OCCUPANCY`: ten sam iloraz oznacza 60% objętości komórki. Jeżeli komórka ma 10 mm³, tylko w B udział można przeliczyć na 6 mm³ w tej komórce. Wynik nie określa objętości całej struktury ani rozpoznania.

## Zadanie samodzielne

Trzy fikcyjne rekordy opisują komórki o objętości 8 mm³.

| Rekord | Wartość | Maksimum | Typ ułamkowy |
|---|---:|---:|---|
| C | 30 | 120 | `OCCUPANCY` |
| D | 50 | 200 | `PROBABILITY` |
| E | 30 | 120 | brak w otrzymanym opisie |

Podaj ilorazy i ich znaczenie, wskaż, w którym rekordzie można obliczyć zajętą objętość, oraz napisz, o co poprosisz, żeby objaśnić E.

## Odpowiedź i uzasadnienie

- C: 30/120 = 0,25. Zaznaczona cecha zajmuje według zapisu 25% komórki, czyli 2 mm³.
- D: 50/200 = 0,25. To prawdopodobieństwo 25% według zapisu. Nie daje podstawy do wyniku 2 mm³.
- E: iloraz to 0,25, ale bez typu nie wiadomo, co oznacza. Poproś o pełne metadane oryginalnego obiektu segmentacji lub o wyjaśnienie brakującego pola. Nie wybieraj znaczenia na podstawie samej liczby.

To ćwiczenie z odczytu metadanych. Nie zawiera danych, obrazów ani wniosków klinicznych.
