# Moduł 34. Zmiana wskazania: zmieniła się próbka czy warunek odczytu?

**Cel:** rozpoznasz w fikcyjnych danych porównanie, które pozwala oszacować zmianę wskazania po zmianie warunku odczytu.

## Teoria

Wielkość wpływająca to w tym ćwiczeniu warunek, który zmienia zależność między wskazaniem przyrządu a badaną wielkością, choć nie zmienia samej badanej wielkości. Przykładowo temperatura elektroniki może zmienić wskazanie wagi, nawet gdy używamy tego samego stabilnego odważnika. Porównanie ma sens, jeśli użyjemy tej samej wartości odniesienia, zmienimy wybrany warunek i będziemy kontrolować inne różnice. Obliczona różnica dotyczy tych dwóch warunków, nie wszystkich możliwych temperatur.

Źródła: [JCGM VIM 2.52: wielkość wpływająca](https://jcgm.bipm.org/vim/en/2.52.html) i [VIM 4.22: zmiana powodowana wielkością wpływającą](https://jcgm.bipm.org/vim/en/4.22.html).

## Rozwiązany przykład

W fikcyjnym modelu ta sama masa odniesienia 100 g daje wskazanie 100,1 g przy stanie elektroniki A i 100,4 g przy stanie B. Pozostałe warunki są w modelu jednakowe. Różnica wskazań B−A wynosi +0,3 g. Nie twierdzimy, że odważnik przybrał na masie ani że +0,3 g to poprawka dla całej wagi.

## Zadanie samodzielne

Z dwóch porównań ustal, w którym można odczytać różnicę spowodowaną zmianą warunku A→B w tym modelu. Oblicz ją i zaproponuj brakującą próbę w drugim porównaniu.

| Porównanie | A: masa odniesienia → wskazanie | B: masa odniesienia → wskazanie |
|---|---|---|
| 1 | 200 g → 200,2 g | 200 g → 199,8 g |
| 2 | 200 g → 200,2 g | 210 g → 209,8 g |

## Odpowiedź i uzasadnienie

W porównaniu 1 odważnik pozostaje ten sam: 199,8 − 200,2 = −0,4 g. Przy B wskazanie jest o 0,4 g niższe. W porównaniu 2 zmieniono także masę odniesienia. Nawet jeśli różnica błędów liczonych względem dwóch osobnych mas również wynosi −0,4 g, nie rozdziela to wpływu warunku i wpływu masy na błąd wskazania. Użyj w B masy odniesienia 200 g albo wykonaj pomiar 210 g także w A. Wszystkie liczby pochodzą z fikcyjnego modelu, nie z pomiaru klinicznego.
