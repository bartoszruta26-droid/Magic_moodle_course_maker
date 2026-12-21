# Moduł 5.11. DICOM SEG: ten sam ułamek, dwa różne znaczenia

**Cel:** Odczytasz ułamek w segmentacji FRACTIONAL i odróżnisz prawdopodobieństwo od udziału zajętej objętości.

## Teoria

W segmentacji DICOM typu `FRACTIONAL` podziel zapisaną wartość przez `Maximum Fractional Value`. Następnie odczytaj typ ułamka. `OCCUPANCY` opisuje część objętości elementu obrazu, którą zajmuje zaznaczona cecha. `PROBABILITY` opisuje prawdopodobieństwo, że zaznaczona cecha znajduje się w obszarze elementu obrazu. Nie oznacza, że dokładnie taki odsetek objętości jest zajęty. W tym formacie zapisana wartość nie może przekraczać zadeklarowanego maksimum.

## Rozwiązany przykład

Dla liczby 60 przy maksimum 100 otrzymujemy 0,60. Z typem `OCCUPANCY` jest to 60% objętości elementu. Z typem `PROBABILITY` jest to prawdopodobieństwo 0,60 przypisane danemu obszarowi. W obu przypadkach rachunek jest ten sam, ale zdanie opisujące wynik jest inne.

## Zadanie (8 pkt)

W trzech fikcyjnych rekordach użyto typu `FRACTIONAL`:

| Rekord | Typ ułamka | Wartość zapisana | Maksimum |
|---|---|---:|---:|
| A | OCCUPANCY | 40 | 80 |
| B | PROBABILITY | 100 | 200 |
| C | OCCUPANCY | 91 | 90 |

1. Oblicz i zinterpretuj ułamek dla A. (2 pkt)
2. Oblicz i zinterpretuj ułamek dla B. (2 pkt)
3. Oceń zgodność zapisu C z regułą formatu. Czy wystarczy obciąć wynik do 1? (2 pkt)
4. Czy A i B potwierdzają ten sam udział objętości? Uzasadnij. (2 pkt)

To ćwiczenie o metadanych, bez rzeczywistych obrazów i decyzji klinicznych.

Źródło: [DICOM PS3.3, Segmentation Type and Fractional Type](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.2.3.html).
