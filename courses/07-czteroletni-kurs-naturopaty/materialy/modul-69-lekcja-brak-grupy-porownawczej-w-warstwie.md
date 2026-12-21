# Moduł 69. Standaryzacja, gdy w jednej podgrupie brakuje porównania

**Cel:** rozpoznasz brakujące porównanie i wyznaczysz możliwe granice wyniku zamiast wpisać zero za brakującą daną.

## Teoria

Aby obliczyć odsetki dwóch metod dla tego samego składu grupy, potrzebujemy odsetka każdej metody w każdej podgrupie o dodatniej wadze. Jeżeli w jednej warstwie nikt nie użył metody Y, jej odsetek jest **nieznany**, a nie równy zero. Jeśli nie dodajemy założeń, można w obliczeniu sprawdzić skrajne możliwe odsetki 0% i 100%. Granice pokazują, co pozostaje możliwe w tym ćwiczeniu, przy ustalonych pozostałych odsetkach. Nie są przedziałem ufności ani dowodem przyczynowym.

## Rozwiązany przykład

W fikcyjnym zadaniu uczestnicy początkujący mają wagę 60%, pozostali 40%. Odsetki poprawnych odpowiedzi przy X to 60% i 70%, więc ujednolicony odsetek X to **64%**. Przy Y wiemy tylko, że początkujący osiągnęli 50%. Odsetek Y mieści się między 0,6 × 50% + 0,4 × 0% = **30%** a 0,6 × 50% + 0,4 × 100% = **70%**. Różnica X minus Y mieści się od **−6 do +34 punktów procentowych**. Nie wiemy nawet, po której stronie jest większy wynik.

## Zadanie

W nowej symulacji waga A wynosi 75%, B 25%. W A odsetki X i Y to 50% i 40%. W B odsetek X to 80%, a metody Y w ogóle nie użyto. Oblicz odsetek X, granice Y i granice różnicy X minus Y. Czy wynik wyznacza dokładną wielkość różnicy?

## Odpowiedź i uzasadnienie

X: **57,5%**. Y: **30–55%**. Różnica: **od +2,5 do +27,5 punktu procentowego** przy ustalonych liczbach zadania. Kierunek w tym modelu się nie odwraca, ale dokładna wielkość pozostaje nieznana. Usunięcie podgrupy B dałoby porównanie tylko dla A, czyli odpowiedź na inne pytanie.

Źródło pojęcia: [Hernán i Robins, Causal Inference: What If, rozdział 3.3 „Positivity”](https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/01/hernanrobins_WhatIf_2jan24.pdf#page=41).
