# 1.3. Stała czasowa a końcowa zmiana objętości

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Podatność a opór w modelu](1_3_lekcja_podatnosc_a_opor_modelu.md).

## Cel

W prostym modelu obliczysz stałą czasową układu i odróżnisz tempo jego napełniania od wielkości końcowej zmiany objętości.

## Teoria

W papierowym modelu przedział płucny jest elastyczny, a dopływ powietrza ma opór. Większa podatność **C** oznacza większą końcową zmianę objętości po takim samym trwałym skoku ciśnienia. Opór **R** wpływa na szybkość dochodzenia do tego stanu. W liniowym modelu jednego przedziału, przy stałych R i C, **stała czasowa τ = R × C**. Po czasie równym jednej stałej czasowej osiąga się około **63% własnej końcowej zmiany**, a nie 63% dowolnej wspólnej objętości.

W modelu stosujemy umowne jednostki spójne z sekundami: R w jednostkach ciśnienia razy sekunda na jednostkę objętości, a C w jednostkach objętości na jednostkę ciśnienia. Ich iloczyn ma jednostkę sekundy. Model nie wyznacza nastaw sprzętu ani parametrów pacjenta.

## Rozwiązany przykład

| Model | R | C | Stała czasowa | Końcowa zmiana przy skoku ciśnienia o 2 |
|---|---:|---:|---:|---:|
| A | 2 | 2 | 4 s | 4 jednostki objętości |
| B | 1 | 4 | 4 s | 8 jednostek objętości |

Po 4 s oba modele osiągnęły około 63% **własnej** końcowej zmiany: A około **2,5 jednostki**, B około **5,0 jednostek**. Jednakowa stała czasowa nie oznacza jednakowej objętości.

## Zadanie do samodzielnego wykonania

W obu nowych modelach ten sam trwały skok ciśnienia wynosi 3 jednostki. Model C ma R = 1 i C = 2. Model D ma R = 3 i C = 2.

1. Oblicz obie stałe czasowe i końcowe zmiany objętości.
2. Ile w przybliżeniu osiągnie model C po 2 s? Czy model D po tym samym czasie osiągnie większą, równą czy mniejszą część własnej zmiany końcowej?
3. Czy z faktu, że D dochodzi wolniej, wynika mniejsza zmiana objętości po dostatecznie długim czasie w tym modelu?

## Odpowiedź i uzasadnienie

1. C: **2 s**, D: **6 s**. W obu końcowa zmiana wynosi **3 × 2 = 6 jednostek**.
2. C osiągnie około **0,63 × 6 = 3,8 jednostki**. Po 2 s D nie osiągnął jeszcze jednej swojej stałej czasowej, więc jego udział jest mniejszy niż 63%.
3. Nie. Podatności i trwały skok ciśnienia są równe, więc końcowe zmiany w tym modelu są równe. Różni się dojście do końca.

Źródła: [Otis i wsp., oryginalny model mechanicznych czynników rozkładu wentylacji](https://doi.org/10.1152/jappl.1956.8.4.427) oraz [Respiratory Mechanics, wyjaśnienie stałej czasowej](https://pmc.ncbi.nlm.nih.gov/articles/PMC8360707/).
