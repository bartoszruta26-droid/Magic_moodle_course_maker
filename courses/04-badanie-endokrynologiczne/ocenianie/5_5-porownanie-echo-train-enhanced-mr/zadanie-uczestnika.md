# 5.5 · Zadanie: czy jeden licznik wystarczy do porównania klatek MRI?

**Cel:** odróżnij liczbę linii na pobudzenie od liczby ech dla jednej klatki i zauważ stratę informacji w eksporcie.

W Enhanced MR `Echo Train Length` (0018,0091) opisuje linie przestrzeni k na pobudzenie tej samej objętości. Pola `RF Echo Train Length` (0018,9240) i `Gradient Echo Train Length` (0018,9241) opisują bieżącą klatkę. To nie są czasy.

**Rozwiązany przykład:** dwa echa spinowe tworzą po jednej linii dla dwóch różnych klatek. W każdej klatce pierwsze pole ma wartość 2, pole RF ma 1, a pole gradientowe 0. Dodanie dwóch ostatnich liczb nie odtwarza całkowitej liczby linii.

## Przypadek testowy

Fikcyjny przebieg A daje sześć ech spinowych i sześć linii na pobudzenie. Każda z trzech klatek korzysta z dwóch osobnych linii. Przebieg B daje sześć ech spinowych i wszystkie sześć linii trafia do jednej klatki. Nie ma ech gradientowych. Obie rozpatrywane klatki są `ORIGINAL`. Eksport do tabeli zostawił po jednej kolumnie „długość: 6”.

1. Uzupełnij trzy wartości osobno dla jednej klatki A i dla klatki B.
2. Oceń twierdzenie: „Obie klatki użyły tej samej liczby ech, bo obie mają długość 6”. Co dokładnie zginęło w eksporcie?
3. W pełnym zapisie klatki B nie znaleziono pola (0018,9241). Czy brak może zastąpić jawne 0? Co zapiszesz w protokole sprawdzenia?

Odpowiedz tabelą i krótkim uzasadnieniem. Maksymalnie 8 pkt.

Źródło: [DICOM PS3.3, C.8.13.5.2 oraz przykłady w C.8.13.5.2.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.2.html). Zadanie nie dotyczy diagnostyki klinicznej.
