# 5.6 · Enhanced CT: zapis objętości a sposób liczenia piksela

**Cel:** rozróżnisz informację o geometrii obrazu od informacji o metodzie, którą utworzono jego piksele.

## Teoria

DICOM używa dwóch różnych pól:

- **Volumetric Properties (0008,9206)** mówi, jak zapisane piksele odnoszą się do opisanej objętości. Na przykład `VOLUME` wskazuje reprezentację objętości, a `SAMPLED` może wskazywać wynik nieliniowego próbkowania, który nie przedstawia średniej w kierunku przekroju.
- **Volume Based Calculation Technique (0008,9207)** wskazuje metodę obliczenia obrazu na podstawie geometrii. `MPR` oznacza rekonstrukcję wielopłaszczyznową, a `MAX_IP` wybiera największą wartość wzdłuż promienia projekcji.

Kod `VOLUME` sam nie odróżnia wariantu z techniką `NONE` od wariantu `MPR`. Z kodu `SAMPLED` nie należy zgadywać jednej konkretnej metody. Odczytaj ją z drugiego pola.

## Rozwiązany przykład

W papierowym modelu wzdłuż drogi do jednego piksela zapisano fikcyjne wartości 2, 8 i 5. W projekcji `MAX_IP` piksel ma wartość 8. Średnia tych liczb to 5, ale nie jest tym pikselem. Z samej ósemki nie można odzyskać pozostałych liczb ani miejsca, w którym leżała największa wartość.

## Zadanie

Karta A zawiera `VOLUME` i `MPR`. Karta B zawiera `SAMPLED` i `MAX_IP`. Na karcie C w uproszczonym eksporcie widać jedynie `VOLUME`.

1. Czy A i C na pewno mają tę samą technikę obliczeniową?
2. Jaką wartość otrzymasz dla piksela B, gdy wzdłuż promienia są fikcyjne wartości 9, 3 i 6? Jaka byłaby średnia?
3. Czy z tego, że w innym pikselu B zapisano także 9, wynika taka sama kolejność i taki sam zestaw wartości źródłowych?

## Odpowiedź i uzasadnienie

1. Nie. A jawnie wskazuje `MPR`; dla C trzeba odczytać (0008,9207) w granicach właściwej klatki lub odpowiadającej jej grupy. Brak wartości w skrócie nie oznacza `NONE`.
2. Projekcja daje 9. Średnia wynosi (9 + 3 + 6) / 3 = 6.
3. Nie. Zestawy 9, 3, 6 oraz 1, 9, 2 mają to samo maksimum mimo innych liczb i innej pozycji maksimum. Piksel projekcji nie pozwala tych różnic odtworzyć.

Źródło: [DICOM PS3.3, C.8.16.2.1.2–3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.16.2.html). Liczby są umowne i nie są pomiarami HU ani podstawą rozpoznania.
