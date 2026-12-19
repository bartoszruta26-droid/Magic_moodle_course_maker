# 5.4. Liczba zaznaczonych pól a powierzchnia na przekroju

**Cel:** przeliczyć pełne pola prostokątnej siatki na mm² i rozpoznać, kiedy skali brakuje.

## Teoria

W DICOM `Pixel Spacing` podaje fizyczne odstępy między środkami pikseli: najpierw odstęp między sąsiednimi wierszami, potem między kolumnami. Dla tej fikcyjnej, regularnej i prostopadłej siatki przyjmujemy, że każde zaznaczone pełne pole ma powierzchnię równą iloczynowi tych dwóch odstępów. Pole całego zaznaczenia to liczba pełnych pól razy pole jednego. To model dyskretnej maski 2D, a nie objętość ani pomiar anatomiczny. Sama proporcja boków nie wystarcza do wyznaczenia skali.

## Rozwiązany przykład

W siatce o odstępach 0,5 i 0,8 mm jedno pole ma 0,40 mm². Dziesięć pełnych pól daje 4,0 mm². Jeśli liczba zaznaczonych pól się nie zmieni, ale odstęp w obu kierunkach będzie dwa razy większy, pole wzrośnie czterokrotnie, do 16,0 mm².

## Zadanie samodzielne (8 pkt)

Trzy fikcyjne eksporty przedstawiają wyłącznie maski pełnych pól. Nie ma wartości częściowych ani nakładania pól.

| Eksport | Liczba pełnych pól | Dane o siatce |
|---|---:|---|
| A | 30 | odstęp wierszy 0,40 mm, odstęp kolumn 0,50 mm |
| B | 20 | odstęp wierszy 0,75 mm, odstęp kolumn 0,40 mm |
| C | 30 | tylko proporcja pion:poziom 4:5, brak odstępów w mm |

1. Oblicz pole jednego pola i całego zaznaczenia osobno dla A i B. Podaj jednostki.
2. Oceń twierdzenie: „A jest większe od B, bo zaznaczono więcej pól”. Wyjaśnij też, czy jednakowe pole oznacza jednakowy kształt.
3. Czy można wypełnić wartość mm² dla C, przepisując skalę z A? Wskaż, jakiej informacji brakuje i co wpisać zamiast liczby.

**Źródło definicji odstępów:** [DICOM PS3.3, moduł płaszczyzny obrazu C.7.6.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.7.6.2.html).
