# Moduł 10. Ta sama moc ładowania może wystąpić w dwóch chwilach

**Cel:** z odczytu mocy w papierowym modelu RC wyznaczysz dwa możliwe napięcia i rozpoznasz, który odczyt jest wcześniejszy. Nie budujemy obwodu.

## Teoria

Dla początkowo rozładowanego kondensatora w szeregowym RC i stałego źródła U napięcie V rośnie od 0 do U. Moc kondensatora to P = V(U − V)/R. Napięcia dające ten sam odczyt po dwóch stronach maksimum sumują się do U: czynniki V i U − V zamieniają się miejscami. Napięcie niższe od U/2 przypada wcześniej. Czas wynosi t = −RC × ln(1 − V/U). Symetria mocy względem napięcia nie oznacza symetrii dwóch chwil względem chwili maksimum.

## Rozwiązany przykład

U = 10 V, R = 5 kΩ, C = 400 µF, więc RC = 2 s. Odczyt P = 3,2 mW oznacza, że iloczyn V(U − V) wynosi 16 w jednostkach V². Pasują **2 V i 8 V**. Czasy to około **0,45 s** i **3,22 s**. Maksimum jest przy 5 V po około 1,39 s; obie chwile nie są od niego równie odległe.

## Zadanie

U = 20 V, R = 10 kΩ, C = 300 µF. Odczytano P = 7,5 mW. Sprawdź, czy pasują V = 5 V i V = 15 V. Dla obu wariantów oblicz prąd i czas. Czy sama moc określa, po której stronie maksimum jest układ?

## Odpowiedź i uzasadnienie

- 5 V: P = 5 × 15 / 10 = **7,5 mW**, I = **1,5 mA**, t ≈ **0,86 s**.
- 15 V: P = 15 × 5 / 10 = **7,5 mW**, I = **0,5 mA**, t ≈ **4,16 s**.
- Moc nie rozstrzyga. Pierwszy wariant jest przed maksimum (U/2 = 10 V), drugi po nim. Niezależny odczyt napięcia albo prądu rozróżniłby przypadki.

Źródło: [OpenStax, University Physics Volume 2, §10.5 RC Circuits](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits).
