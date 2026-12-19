# 5.4. Oceniane zadanie: indeks obrazu a położenie w modelu

**Cel:** przeliczysz indeksy fikcyjnej siatki na położenie punktu i rozpoznasz, czego nie da się ustalić po utracie początku lub kierunku osi. Maksymalnie 8 punktów.

## Teoria i przykład

DICOM odróżnia położenie środka pierwszego piksela w przestrzeni, kierunki rosnących indeksów i odstępy. Numer komórki nie jest jej współrzędną w milimetrach. Tu używamy płaskiego modelu z indeksami n i m liczonymi od zera: n rośnie przy zmianie kolumny, m przy zmianie wiersza. Początek oznacza środek piksela (0,0). Przykład: początek (10,20) mm, krok kolumny +2 mm po x, krok wiersza +3 mm po y. Piksel (n=1,m=2) leży w (12,26) mm.

## Zadanie

Karty A i B opisują tę samą numerację i te same dodatnie wielkości odstępów (2 oraz 3 mm), ale mają różne kierunki kolumn. Odczyty są fikcyjne.

| Karta | Początek (x,y) mm | Krok kolumny | Krok wiersza |
| --- | --- | --- | --- |
| A | (10,20) | +2 mm po x | +3 mm po y |
| B | (20,20) | −2 mm po x | +3 mm po y |
| C | nie podano | −2 mm po x | +3 mm po y |
| D | (20,20) | 2 mm, nie podano kierunku po osi x | +3 mm po y |

1. Znajdź w A i B położenie piksela (n=3,m=1). Czy ten sam indeks wskazuje ten sam punkt modelu?
2. Znajdź w B przesunięcie (Δx,Δy) od piksela (1,1) do piksela (3,1). Czy ten sam rachunek przesunięcia jest możliwy w C? A czy można w C wyznaczyć bezwzględne położenie piksela (3,1)?
3. Czy można z karty D ustalić znak Δx dla przejścia z (1,1) do (3,1)? Podaj możliwe wartości.

Nie używamy prawdziwych obrazów ani opisów. Wynik pokazuje jedynie geometrię modelu.

Źródło: [DICOM PS3.3, C.7.6.2 Image Plane Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html).
