# 4.1. Jeden poprawny punkt nie potwierdza całego zakresu

**Cel:** obliczysz różnice między wskazaniem a wartością odniesienia i rozróżnisz stałe przesunięcie od błędu, który zmienia się wzdłuż skali.

## Teoria

Odczyt bliski odniesieniu w jednym punkcie mówi coś o tym punkcie. Nie pokazuje, czy podobna zgodność zachodzi przy niższych i wyższych wartościach. Zapisz **wskazanie minus wartość odniesienia** w tej samej jednostce. Podobne odchylenia w kilku punktach mogą wynikać ze stałego przesunięcia skali. Zmienny znak lub wielkość odchylenia oznacza, że sam stały dodatek nie opisuje wyników. Z kilku punktów nie wynika jeszcze zachowanie pomiędzy nimi ani przyczyna różnic.

## Rozwiązany przykład

Papierowa skala ma odniesienia 10, 20 i 30 jednostek. Model daje odpowiednio 9, 20 i 31. Różnice wynoszą −1, 0 i +1. Sprawdzenie tylko przy 20 dałoby idealną zgodność, a przeoczyłoby różne odchylenia na końcach. Nie trzeba tego nazywać nieliniowością: prosta o innym nachyleniu też może przecinać linię zgodności w środku zakresu.

## Ćwiczenie samodzielne

Użyj tych samych trzech wartości odniesienia: 10, 20 i 30. Zapisz podpisane różnice dla każdego modelu.

| Model | Odczyty dla 10, 20 i 30 |
| --- | --- |
| A | 12, 22, 32 |
| B | 8, 20, 32 |
| C | 10, 20, brak odczytu |

Czy można opisać każdy model jedną poprawką dodawaną w całym badanym zakresie? Czy model A z pewnością zachowuje się tak samo przy 25? Czy model C jest sprawdzony przy 30?

## Odpowiedź i uzasadnienie

- **A: +2, +2, +2.** Stałe przesunięcie opisuje trzy obserwacje. Nie znamy odczytu przy 25 ani poza badanymi punktami.
- **B: −2, 0, +2.** Żadna jedna poprawka dodana do wszystkich trzech wskazań nie usunie tych odchyleń. Punkt w środku sam by tego nie ujawnił.
- **C: 0, 0, brak danych.** Przy 30 nie wyliczamy zera ani nie stwierdzamy zgodności. Dwa poprawne odczyty nie zastępują trzeciego.

To uproszczona symulacja jakości pomiaru, nie procedura kalibracji aparatury ani kryterium kliniczne.

[Wróć do rozdziału 4.1](../course.md#41-wprowadzenie-do-diagnostyki-laboratoryjnej) · [NIST/SEMATECH: Linearity of the gauge](https://itl.nist.gov/div898/handbook/mpc/section4/mpc452.htm)
