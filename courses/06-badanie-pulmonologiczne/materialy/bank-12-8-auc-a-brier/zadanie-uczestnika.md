# 12.8. Zadanie: ten sam ranking AUC, inny błąd prawdopodobieństw

**Cel:** policzyć binarny wynik Briera i wyjaśnić, dlaczego taki sam AUC nie oznacza takiego samego błędu prognoz.

## Teoria

AUC zależy od uporządkowania ocen dla dodatnich i ujemnych przypadków, nie od odległości ich wartości od 0 lub 1. Binarny wynik Briera w skali 0–1 to średnia (p − y)², gdzie p jest prognozowanym prawdopodobieństwem, a y ma wartość 1 przy zajściu zdarzenia i 0 w przeciwnym razie. Mniejszy wynik oznacza mniejszy średni błąd kwadratowy w tym zbiorze. Nie jest samodzielnym dowodem, że prognozy są dobrze skalibrowane w innej populacji.

## Rozwiązany przykład

Dwa fikcyjne zdarzenia mają wyniki 0 i 1. Prognozy 0,30 i 0,70 dają wynik Briera 0,09; prognozy 0,10 i 0,90 dają 0,01. Oba zestawy dają AUC = 1, bo jedyną parę porządkują poprawnie. Różnią się wielkością błędu prawdopodobieństw.

## Zadanie samodzielne

Prognozujemy w ćwiczeniu, czy zapis z fikcyjnego urządzenia opuści zdefiniowany zakres kontrolny:

| Zapis | Wynik y | Prognoza P | Prognoza Q |
|---|---:|---:|---:|
| A | 0 | 0,20 | 0,05 |
| B | 1 | 0,40 | 0,10 |
| C | 0 | 0,60 | 0,90 |
| D | 1 | 0,80 | 0,95 |

1. Uporządkuj zapisy rosnąco według P i według Q. Oblicz AUC dla obu.
2. Policz binarny wynik Briera dla P.
3. Policz wynik Briera dla Q i wskaż, które rekordy najmocniej pogorszyły wynik Q.
4. Czy te cztery rekordy pozwalają stwierdzić, że P jest dobrze skalibrowany w rzeczywistych badaniach? Uzasadnij.

Źródła: [porównywanie prognoz metodą Briera](https://journals.ametsoc.org/doi/abs/10.1175/WAF1034.1) oraz [interpretacja AUC](https://pubmed.ncbi.nlm.nih.gov/7063747/). Dane są sztuczne; to nie walidacja metody klinicznej.
