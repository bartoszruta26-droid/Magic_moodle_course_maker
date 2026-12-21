# 4.12. Układ ABBA nie wystarczy, jeśli odstępy czasu są nierówne

**Cel:** sprawdzisz, czy zrównoważona kolejność odczytów usuwa wpływ liniowego dryfu w fikcyjnej kontroli przyrządu. To ćwiczenie rachunkowe, a nie zalecenie dotyczące oznaczeń medycznych.

## Teoria

Załóżmy, że dwa wzorce A i B są stałe, a do każdego odczytu dodaje się ten sam liniowy dryf: k × t. Jeśli porównujemy średnią B minus średnią A, do szukanej różnicy dodaje się k × (średni czas odczytu B − średni czas odczytu A). W układzie ABBA przy równych odstępach czasu obie średnie chwile są takie same i liniowy dryf znika z różnicy. Jeśli wystąpi opóźnienie lub dryf nie jest liniowy, sama kolejność nie zapewnia takiego wyniku.

## Rozwiązany przykład

Wzorce mają wartości A = 50 i B = 54. Dryf wynosi +1 jednostkę na minutę. Przy minutach 0, 1, 2 i 3:

| Kolejność | Odczyty | Średnia B minus średnia A |
|---|---|---:|
| ABBA | 50; 55; 56; 53 | 55,5 − 51,5 = 4 |
| AABB | 50; 51; 56; 57 | 56,5 − 50,5 = 6 |

W ABBA średni czas obu wzorców to 1,5 minuty, a w AABB wzorzec B jest odczytywany średnio o 2 minuty później. Dlatego w drugim układzie wynik różni się od rzeczywistej wartości 4 w tym modelu.

## Zadanie

Zachowaj wartości A = 50, B = 54 i ten sam dryf. Kolejność to ABBA, ale ostatni odczyt nastąpił w minucie 5, a pozostałe w minutach 0, 1 i 2. Oblicz średnie czasy A i B, cztery odczyty i różnicę średnich. Czy literowy wzór ABBA dowodzi, że wpływ dryfu został usunięty?

## Odpowiedź i uzasadnienie

Średni czas A wynosi (0 + 5)/2 = **2,5 min**, a B (1 + 2)/2 = **1,5 min**. Odczyty to **50, 55, 56, 55**. Średnia B minus średnia A wynosi 55,5 − 52,5 = **3**, czyli o 1 mniej od wartości wzorcowej 4. Dryf w różnicy wynosi +1 × (1,5 − 2,5) = −1. Trzeba sprawdzić rzeczywiste chwile pomiarów oraz założenie o postaci dryfu, nie tylko litery kolejności.

Źródło: [NIST Engineering Statistics Handbook, §2.3.3.1.2, Bias caused by instrument drift](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc3312.htm).
