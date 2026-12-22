# 7.1. Wiemy, że krzywe się przecięły. Czy wiemy gdzie?

**Cel:** Z dwóch par odczytów wyznaczysz przedział przecięcia i odróżnisz go od punktu oszacowanego przez liniowe połączenie danych.

## Teoria

Porównujesz spadki ciśnienia A i B dla tego samego przepływu Q. Policz różnicę D = A − B. Jeśli między pomiarami różnica zmienia się ciągle i na krańcach przedziału ma przeciwne znaki, to gdzieś pomiędzy nimi osiąga zero. Z samych dwóch punktów nie wynika, gdzie dokładnie ani czy był to jedyny taki moment.

**Interpolacja liniowa** zastępuje nieznany przebieg między pomiarami odcinkiem. Jej punkt zerowy jest oszacowaniem zależnym od modelu, nie dodatkowym pomiarem. W przykładach używamy wyłącznie umownych torów przepływu.

## Rozwiązany przykład

| Przepływ Q | Spadek A | Spadek B | Różnica D |
| ---: | ---: | ---: | ---: |
| 1 | 8 | 6 | +2 |
| 3 | 18 | 20 | −2 |

Z ciągłości wynika przynajmniej jedno przecięcie w (1, 3). Łącząc różnice odcinkiem, dostajesz Q = 2, pośrodku. Jednak jeśli przy Q = 2 rzeczywista różnica nadal wynosi +2, odcinkowy model z trzech pomiarów daje Q = 2,5. Gdyby dodatkowy pomiar miał różnicę −2, analogiczny model dałby Q = 1,5. Obie możliwości są zgodne z początkowymi danymi na krańcach.

## Zadanie do samodzielnego wykonania

Dla Q = 2 zmierzono A = 12 i B = 9; dla Q = 4 otrzymano A = 23 i B = 24. Podaj przedział przecięcia i punkt z interpolacji liniowej. Później przy Q = 3 zmierzono A = 15,5 i B = 16. Jaki węższy przedział na pewno zawiera przynajmniej jedno przecięcie, jeśli różnica jest ciągła? Czy dodatkowy pomiar udowadnia, że w pozostałej części nie ma innych przecięć?

### Odpowiedź i uzasadnienie

Pierwsze dwie różnice to +3 i −1, więc istnieje przecięcie w **(2, 4)**. Na linii prostej przejście od +3 do zera stanowi 3/4 zmiany o 4 jednostki. Wypada to przy **Q = 2 + (3/4) × 2 = 3,5**. Trzeci pomiar daje −0,5 przy Q = 3; zatem co najmniej jedno przecięcie jest w **(2, 3)**. Sam fakt, że różnica jest ujemna przy Q = 3 i 4, nie wyklucza kolejnych przecięć pomiędzy tymi punktami. Nie dopisuj oszacowania 3,5 do tabeli jako zmierzonej wartości.

**Źródła:** [NIST DLMF §3.3, interpolacja](https://dlmf.nist.gov/3.3) oraz [przykład laboratoryjny nieliniowej zależności ciśnienie–przepływ, DOI 10.1186/s40635-025-00846-5](https://link.springer.com/article/10.1186/s40635-025-00846-5). Liczby są fikcyjne i nie są wskazówkami do ustawiania urządzenia ani oceny osoby.
