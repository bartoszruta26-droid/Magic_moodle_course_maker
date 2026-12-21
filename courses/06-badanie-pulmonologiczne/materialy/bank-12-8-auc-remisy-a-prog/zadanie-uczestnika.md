# 12.8. Zadanie: AUC, remisy i jeden próg klasyfikacji

**Cel:** obliczyć empiryczne AUC metodą porównań par i odróżnić tę miarę od czułości i swoistości przy zadanym progu.

## Teoria

Krzywa ROC zestawia czułość i odsetek wyników fałszywie dodatnich przy różnych progach. Empiryczne pole pod krzywą (AUC, przy standardowej interpolacji trapezowej) można obliczyć z par złożonych z jednego rekordu z etykietą „tak” i jednego z „nie”. Gdy większa ocena wskazuje „tak”, para daje 1 za wyższą ocenę rekordu „tak”, ½ za remis i 0 za niższą. Wynik dzielimy przez liczbę wszystkich takich par. Czułość i swoistość przy konkretnym progu liczy się natomiast z klasyfikacji pojedynczych rekordów.

## Przykład rozwiązany

Oceny dwóch fikcyjnych rekordów „tak” to 4 i 2, a dwóch „nie” to 2 i 1. Cztery pary dają 1, 1, ½ i 1, zatem AUC = 3,5/4 = 0,875. Przy progu ≥3 uzyskujemy czułość 1/2 i swoistość 2/2. AUC nie jest czułością przy tym progu.

## Zadanie samodzielne

W fikcyjnym badaniu zgodności odczytu wykresów punkty rekordów „tak” to 4, 3 i 2, a rekordów „nie” to 3, 2 i 1.

1. Porównaj wszystkie pary „tak”–„nie”. Podaj liczbę wygranych, remisów i przegranych oceny „tak”.
2. Oblicz empiryczne AUC z połową punktu za remis.
3. Dla reguły „wynik dodatni, jeśli ocena ≥3” oblicz czułość i swoistość.
4. Każdej ocenie dodano dokładnie 10 punktów, ale próg pozostał ≥3. Czy zmieniają się AUC, czułość lub swoistość? Uzasadnij.

To ćwiczenie rachunkowe na sztucznych etykietach, nie ocena metody klinicznej ani propozycja progu do diagnostyki.

Źródło: [Hanley i McNeil, interpretacja pola pod krzywą ROC](https://pubmed.ncbi.nlm.nih.gov/7063747/).
