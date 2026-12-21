# 1.3. Ten sam średni dopływ, inny przebieg sygnału

**Cel:** porównasz stały poziom i stan okresowy w prostym modelu, który zachowuje połowę sygnału z poprzedniego kroku.

## Teoria

W fikcyjnym modelu jeden krok wygląda tak: **nowy stan = połowa poprzedniego stanu + dopływ w danym kroku**. W stanie ustalonym stały dopływ d daje stan x spełniający x = 0,5x + d. Przy dopływie naprzemiennym stan może być również ustalony, ale okresowo: dwie różne wartości odtwarzają się w każdym cyklu. Średnia z tych dwóch stanów nie pokazuje rozpiętości. Model jest liniowy i dotyczy odczytów na końcu równych kroków; nie opisuje stężeń między nimi.

## Rozwiązany przykład

Stały dopływ 3 j.u. odpowiada stanowi 6 j.u. Naprzemiennie dopływa 0 i 6 j.u., czyli również średnio 3 j.u. Po ustaleniu cyklu stany to **4** i **8**: połowa z 8 plus 0 daje 4, a połowa z 4 plus 6 daje 8. Średnia w cyklu to 6, lecz pojedynczy odczyt daje 4 lub 8.

## Zadanie

Porównaj stały dopływ 6 j.u. z dopływem po 3 i 9 j.u. w kolejnych krokach. Oblicz stan dla stałego dopływu, obie wartości powtarzającego się cyklu i średnią cyklu. Sprawdź wartości przez podstawienie do równania.

## Odpowiedź i uzasadnienie

Stały stan to **12 j.u.** W cyklu niższy stan to **10 j.u.** (połowa z 14 plus 3), a wyższy **14 j.u.** (połowa z 10 plus 9). Średnia również wynosi **12 j.u.** Zbieżność średnich nie oznacza zbieżności przebiegów. Jest to zabawowy model przepływu sygnału, nie model dawkowania ani interpretacja wyników pacjenta.
