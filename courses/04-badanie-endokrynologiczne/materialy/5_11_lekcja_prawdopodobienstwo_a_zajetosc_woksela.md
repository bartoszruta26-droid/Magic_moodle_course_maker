# Lekcja 5.11. Prawdopodobieństwo a zajęta część woksela

**Cel:** W fikcyjnej masce DICOM odczytasz liczbę ułamkową i ustalisz, czy oznacza prawdopodobieństwo, czy część objętości.

Uzupełnienie [modułu 5.11](../course.md) i [lekcji o masce i konturze](5_11_lekcja_kontur_a_obszar_maski.md). Zamiast obrazów medycznych używamy papierowych kostek. Woksel to przestrzenna komórka siatki obrazu.

## Teoria

Maska ułamkowa może zapisać więcej niż proste „tak” albo „nie”. Gdy typ segmentacji to `FRACTIONAL`, dzielimy zapisaną wartość przez `Maximum Fractional Value`. Znaczenie wyniku zależy od pola `Segmentation Fractional Type`:

- `OCCUPANCY`: odsetek objętości woksela zajęty przez oznaczoną cechę.
- `PROBABILITY`: prawdopodobieństwo, że oznaczona cecha zajmuje obszar odpowiadający wokselowi. Nie jest ułamkiem fizycznej objętości w tym wokselu.

Wyświetlenie obu masek tym samym kolorem nie czyni ich równoważnymi. Sama liczba bez typu nie mówi, którą interpretację wybrać.

## Przykład rozwiązany

W fikcyjnej siatce woksel ma objętość 8 mm³. Zapisano wartość 25, maksimum 100 i typ `OCCUPANCY`. Ułamek to 25/100 = 0,25. Oznaczona część modelowego woksela to 8 × 0,25 = **2 mm³**. Jeśli zamiast tego karta mówi `PROBABILITY`, wynik 0,25 oznacza prawdopodobieństwo, a z tej liczby nie wyznaczamy zajętej objętości woksela.

## Zrób samodzielnie

Każdy z modelowych wokseli A i B ma objętość 6 mm³. W masce zapisano 30 dla A i 80 dla B, a maksimum wynosi 100.

1. Oblicz oba ułamki. Jeżeli typ to `OCCUPANCY`, ile zajętej objętości przypada łącznie na te dwa rozłączne woksele?
2. Gdy typ to `PROBABILITY`, czy możesz przedstawić tę samą sumę jako zmierzoną zajętą objętość?
3. Karta powtarza wartości i maksimum, ale pomija typ ułamka. Jaką część odpowiedzi da się nadal podać?

## Odpowiedź i uzasadnienie

1. A: 0,30, czyli 1,8 mm³. B: 0,80, czyli 4,8 mm³. Razem **6,6 mm³** według modelowej maski zajętości.
2. Nie. 0,30 i 0,80 to wtedy prawdopodobieństwa dotyczące dwóch wokseli, nie ułamki ich objętości.
3. Można obliczyć 30/100 i 80/100. Nie można ustalić ich znaczenia z tych danych. Zapis oddaje deklarację maski, nie potwierdza jej trafności ani rozpoznania klinicznego.

**Źródło:** [DICOM PS3.3, C.8.20.2.3.2: FRACTIONAL Segmentation Type](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.2.3.html#sect_C.8.20.2.3.2).
