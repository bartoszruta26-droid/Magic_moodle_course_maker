# 1.3. Usuwanie sygnału: odsetek pozostały zależy od długości kroku

**Cel:** przeliczysz odsetek pozostający po pełnym kroku na odsetek pozostający po połowie kroku w prostym modelu zaniku.

## Teoria

Załóżmy jeden dobrze wymieszany zasób, brak dopływu i stałą względną szybkość usuwania. Wtedy w równych odstępach czasu pozostaje ten sam ułamek aktualnej ilości. Jeżeli po pełnym kroku pozostaje ułamek **r**, po każdym z dwóch równych półkroków pozostaje **√r**. Dwa takie mnożniki muszą bowiem dać razem r. Nie dzielimy po prostu procentu ubytku przez dwa: drugi ubytek jest liczony od już zmniejszonej ilości.

## Rozwiązany przykład

W fikcyjnym modelu po 10 minutach pozostaje 64% sygnału. Po 5 minutach pozostaje √0,64 = **0,8**, czyli 80%. Ze 100 jednostek robi się najpierw 80, potem 64. Dwie kolejne straty po 18% dałyby 100 × 0,82² = 67,24, a nie 64.

## Zadanie

Od początku jest 200 jednostek umownego sygnału. Po 12 minutach pozostaje 81% jego wcześniejszej ilości. Oblicz ilość po 6 i 12 minutach przy założeniach powyżej. Czy z samego odsetka po 12 minutach można poznać odsetek po 6 minutach, gdy dopuszczamy zmienną szybkość usuwania?

## Odpowiedź i uzasadnienie

Po 6 minutach: 200 × √0,81 = **180 jednostek**. Po 12: 180 × 0,9 = **162 jednostki**. Gdy względna szybkość może się zmieniać, wynik końcowy nie wyznacza wyniku pośredniego. Na przykład ułamki 0,81 i 1 też dają iloczyn 0,81, ale po pierwszym półkroku byłoby 162, nie 180. Są to dane fikcyjne, nie model dawkowania ani interpretacja badania konkretnej osoby.

Źródło modelu: [OpenStax, wykładniczy wzrost i zanik](https://openstax.org/books/calculus-volume-1/pages/6-8-exponential-growth-and-decay).
