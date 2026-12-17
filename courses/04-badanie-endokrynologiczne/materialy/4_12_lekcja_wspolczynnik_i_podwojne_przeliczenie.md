# 4.12. Współczynnik w raporcie: czy już go zastosowano?

**Cel:** rozpoznasz, który odczyt wymaga przeliczenia, obliczysz wartość końcową i zatrzymasz się, gdy raport nie pozwala ustalić etapu przeliczenia. Ćwiczenie używa danych z fikcyjnego symulatora, nie opisuje procedury laboratoryjnej ani progów klinicznych.

## Teoria

W tym modelu raport może zawierać odczyt roboczy albo wartość końcową. Jeśli instrukcja symulatora podaje, że wartość końcowa to odczyt roboczy pomnożony przez współczynnik, wykonujemy mnożenie tylko dla pola oznaczonego jako robocze. Jeżeli raport podaje wartość końcową, współczynnik zapisany obok może dokumentować wcześniejsze przeliczenie, a nie nakazywać następne. Sama obecność współczynnika nie pozwala ustalić, który wariant zachodzi.

## Rozwiązany przykład

Wiersz „odczyt roboczy 7, współczynnik 4” daje wartość końcową 28 jednostek umownych. Wiersz „wartość końcowa 28, zastosowano współczynnik 4” daje tę samą wartość końcową 28. Drugie mnożenie do 112 byłoby błędem.

## Praktyka

W każdym wierszu ustal, co można zapisać jako wartość końcową. Zanotuj działanie albo brakującą informację.

| Wiersz | Pole raportu | Liczba | Współczynnik | Informacja o użyciu |
| --- | --- | ---: | ---: | --- |
| A | Odczyt roboczy | 9 | 3 | Jeszcze nie zastosowano |
| B | Wartość końcowa | 27 | 3 | Już zastosowano |
| C | Odczyt, bez etykiety etapu | 12 | 2 | Brak zapisu |

Czy można stwierdzić, że wartość końcowa z wiersza C jest większa niż 20? Uzasadnij nie więcej niż dwoma zdaniami.

## Sprawdź odpowiedź

- A: 9 × 3 = 27. Wiersz wyraźnie opisuje nieprzeliczony odczyt.
- B: 27. Zastosowany współczynnik jest informacją o pochodzeniu wartości.
- C: nie można podać jednej wartości końcowej. Jeśli 12 jest odczytem roboczym, model daje 24; jeśli to już wartość końcowa, pozostaje 12. Porównanie z 20 zależy więc od brakującej etykiety. Trzeba ustalić etap przeliczenia w raporcie źródłowym.

W zapisie końcowym rozdziel wartość, współczynnik i potwierdzony etap przeliczenia. Nie zamieniaj jednej z dopuszczalnych interpretacji w pewny wynik.
