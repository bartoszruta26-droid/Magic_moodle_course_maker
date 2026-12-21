# 1.6. Sygnał przepływu: bilans netto a ruch w obie strony

**Cel:** policzysz bilans przepływu i ilość przemieszczoną w obu kierunkach, gdy sygnał w modelu przechodzi przez zero.

## Teoria

Przepływ w l/s ze znakiem opisuje kierunek. Pole nad osią czasu dodaje się do bilansu objętości, a pole pod osią odejmuje. Jeżeli pytamy o sumę objętości przemieszczonych niezależnie od kierunku, dodajemy **wartości bezwzględne obu pól**. W modelu, w którym między próbkami przyjmujemy linię prostą, odcinek przecinający zero dzielimy w punkcie przecięcia. Bez założenia o przebiegu między próbkami nie znamy rzeczywistej wartości pól.

## Rozwiązany przykład

W fikcyjnym przebiegu przepływ rośnie liniowo od −2 do +2 l/s w ciągu 4 s. Zero wypada po 2 s. Każdy z dwóch trójkątów ma pole 2 l. Bilans to **−2 + 2 = 0 l**, ale suma ruchu w obu kierunkach wynosi **4 l**.

## Zadanie

W innym przebiegu przepływ rośnie liniowo od −2 do +4 l/s w ciągu 3 s. Kiedy przechodzi przez zero? Oblicz objętości w obu kierunkach, bilans netto i sumę niezależną od kierunku. Czy można tych wyników używać jako objętości płuc konkretnej osoby?

## Odpowiedź i uzasadnienie

Sygnał rośnie o 2 l/s w każdej sekundzie, więc zero wypada po **1 s**. W kierunku ujemnym przemieszcza się **1 l** (½ × 1 × 2), w dodatnim **4 l** (½ × 2 × 4). Bilans to **+3 l**, suma **5 l**. Wartości są wynikiem fikcyjnej interpolacji, nie pomiarami konkretnej osoby.
