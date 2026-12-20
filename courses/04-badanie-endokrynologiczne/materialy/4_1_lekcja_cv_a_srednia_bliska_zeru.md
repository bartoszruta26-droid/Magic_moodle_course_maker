# 4.1. Współczynnik zmienności a średnia bliska zeru

**Cel:** policzysz współczynnik zmienności na fikcyjnych danych i wyjaśnisz, kiedy lepiej podać rozrzut w jednostkach pomiaru.

## Teoria

Odchylenie standardowe s opisuje rozrzut w jednostkach pomiaru. Współczynnik zmienności (CV) w procentach to **100% × s/średnia**. Przy sensownym zerze skali i dodatniej średniej pozwala opisać rozrzut w odniesieniu do poziomu pomiaru. Jeśli jednak średnia jest bardzo mała, niewielka zmiana mianownika silnie zmienia procent, nawet jeśli odchylenie pozostaje stałe. Przy średniej równej zero iloraz nie jest określony. CV nie zastępuje odchylenia standardowego ani oceny jakości przy dolnej granicy metody.

## Rozwiązany przykład

| Fikcyjna seria | Średnia | Odchylenie standardowe | CV |
|---|---:|---:|---:|
| A | 20,0 | 0,20 | 1% |
| B | 2,0 | 0,20 | 10% |

W B procent jest dziesięciokrotnie większy, lecz rozrzut bezwzględny wynosi w obu seriach 0,20 umownej jednostki. Różnica wynika wyłącznie z mianownika. Nie oznacza, że w B wyniki różnią się o dziesięć razy więcej jednostek.

## Zrób samodzielnie

W drugiej karcie każda seria ma s = 0,04 umownej jednostki. Średnie wynoszą kolejno: C = 0,20; D = 0,10; E = 0,00. Wartości są pokazane bez zaokrąglania wpływającego na zadanie.

1. Oblicz CV w C i D. Co zmieniło się w obliczeniu?
2. Czy w E można zapisać CV = 0%? Zaproponuj krótką notatkę obok wyniku.
3. Czy z tych trzech wierszy można określić granicę oznaczalności metody albo wiarygodność wyniku konkretnej osoby?

### Odpowiedź i uzasadnienie

1. **C: 20%, D: 40%.** Średnia zmalała o połowę, odchylenie standardowe się nie zmieniło.
2. **Nie.** Przykładowa notatka: „s = 0,04 jednostki; CV nieokreślony, ponieważ średnia wynosi 0”. Nie jest to brak rozrzutu.
3. **Nie.** Nie ma projektu badania jakości, informacji o metodzie ani danych potrzebnych do wyznaczenia granicy oznaczalności. W karcie sprawdzamy tylko zachowanie dwóch miar rozrzutu.

Dane nie pochodzą z oznaczeń hormonalnych ani od pacjentów. Źródło: [NIST Dataplot, Coefficient of Variation](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/coefvari.htm).
