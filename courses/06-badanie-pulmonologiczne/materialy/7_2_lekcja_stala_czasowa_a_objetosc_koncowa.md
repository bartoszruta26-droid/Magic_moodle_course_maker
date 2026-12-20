# 7.2. Taka sama stała czasowa nie oznacza takiej samej zmiany objętości

[Wróć do programu](../course.md) · [Podatność a opór](7_2_lekcja_podatnosc_a_opor.md)

**Cel:** W modelu papierowym odróżnisz czas potrzebny do osiągnięcia określonej części zmiany od wielkości zmiany po ustaleniu.

## Teoria

W prostym liniowym modelu pojedynczej komory opór R ogranicza tempo przepływu, a podatność C określa, o ile zmieni się objętość po ustaleniu przy jednostkowej zmianie ciśnienia. Po skoku ciśnienia ΔP docelowa zmiana objętości wynosi C × ΔP. Stała czasowa τ = R × C opisuje tempo dochodzenia do tego celu. Po jednej stałej czasowej komora osiąga około 63,2% **własnej** zmiany docelowej. To nie jest 63,2% objętości innej komory ani jej całkowitej objętości.

## Rozwiązany przykład

Dwie niezależne komory fikcyjnego symulatora dostają taki sam skok 2 jednostek ciśnienia. Opór jest wyrażony w jednostkach ciśnienia × s/l, a podatność w l na jednostkę ciśnienia.

| Komora | R | C | Stała czasowa | Docelowa zmiana | Zmiana po upływie τ |
|---|---:|---:|---:|---:|---:|
| A | 2 | 0,50 | 1 s | 1,00 l | ok. 0,63 l |
| B | 4 | 0,25 | 1 s | 0,50 l | ok. 0,32 l |

Po sekundzie obie osiągają ten sam **ułamek celu**, ale A zmieniła objętość o dwa razy więcej niż B, zanim zaokrąglimy liczby.

## Ćwiczenie samodzielne

W nowym modelu A ma R = 3 i C = 0,40, a B ma R = 6 i C = 0,20. Skok ciśnienia w obu wynosi 5 jednostek. Oblicz stałe czasowe, docelowe zmiany objętości i zmiany w obu komorach po 1,2 s. Co stanie się z czasem i celem komory B, jeśli zwiększymy jej opór do 12, nie zmieniając pozostałych danych?

## Odpowiedź i uzasadnienie

Obie stałe to **1,2 s**. Cele wynoszą **2 l i 1 l**, więc po 1,2 s zmiany wynoszą odpowiednio około **1,26 l i 0,63 l**. Po zwiększeniu R w B nowa stała to **2,4 s**, ale cel pozostaje równy **1 l**, bo docelową zmianę wyznaczają C i skok ciśnienia. W tym ćwiczeniu nie modelujemy wysiłku oddechowego ani oddziaływań między częściami płuca.

**Źródło:** [A Simple Model Illustrating the Respiratory System’s Time Constant Concept, Advances in Physiology Education](https://doi.org/10.1152/advan.00011.2006). To zadanie rachunkowe, a nie instrukcja pomiaru ani doboru nastaw.
