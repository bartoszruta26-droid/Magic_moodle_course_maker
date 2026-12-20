# Moduł 49. Taki sam czas bezwymiarowy nie gwarantuje takiego samego chłodzenia

**Cel:** oblicz liczbę Fouriera i sprawdź, kiedy sama zgodność tej liczby nie wystarcza do porównania dwóch płyt.

## Teoria

Liczba Fouriera `Fo = αt/L²` porównuje upływ czasu `t` z charakterystycznym czasem dyfuzji ciepła `L²/α`. W tym modelu dwie duże płaskie płyty chłodzą się symetrycznie z obu stron. Jako `L` bierzemy połowę grubości. Dyfuzyjność cieplną `α` wyrażamy w m²/s.

Przy chłodzeniu konwekcyjnym liczy się również warunek na powierzchni. Liczba Biota `Bi = hL/k` porównuje wpływ przewodzenia w płycie i wymiany ciepła na zewnątrz. Dwie płyty z tym samym `Fo`, ale różnym `Bi`, nie muszą mieć tej samej krzywej temperatury względnej. Porównanie zakłada tę samą geometrię bezwymiarową, warunki początkowe i model wymiany.

## Rozwiązany przykład

W symulatorze obie płyty mają `α = 0,000001 m²/s` i `k = 0,5 W/(m·K)`. Cieńsza ma `L = 0,01 m`, więc po 100 s osiąga `Fo = 1`. Grubsza o `L = 0,02 m` potrzebuje 400 s do tego samego `Fo`: podwojenie długości daje czterokrotny czas. Jeśli `h` wynosi odpowiednio 20 i 10 W/(m²·K), obie mają też `Bi = 0,40`. W tym uproszczonym modelu można wtedy porównać względną temperaturę w tych samych względnych położeniach, np. w środku obu płyt.

## Zadanie

Zostaw te same grubości, czasy i właściwości płyt, ale ustaw `h = 20 W/(m²·K)` dla obu. Oblicz `Fo` i `Bi` dla każdej płyty. Czy z tych warunków wynika ta sama temperatura względna w środku? Jak zmieniłbyś `h` grubszej płyty w modelu, aby zrównać również `Bi`?

## Odpowiedź i uzasadnienie

Obie mają **Fo = 1**, ale cieńsza ma **Bi = 0,40**, a grubsza **Bi = 0,80**. Z samej zgodności `Fo` nie wynika zgodna temperatura względna. Ustawienie **h = 10 W/(m²·K)** dla grubszej przywraca `Bi = 0,40` bez zmiany jej `Fo`.

Źródło: [MIT OpenCourseWare, zestawienie liczb bezwymiarowych w transporcie](https://ocw.mit.edu/courses/3-185-transport-phenomena-in-materials-engineering-fall-2003/a55c74dc21def01fc0054de35574d1e5_3_21.pdf#page=26). To model materiałowy, nie ćwiczenie z ogrzewania lub chłodzenia ciała.
