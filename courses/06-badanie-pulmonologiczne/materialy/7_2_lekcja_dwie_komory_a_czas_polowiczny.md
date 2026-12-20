# 7.2. Dwie komory: kiedy nie wystarczy jeden czas połowiczny?

**Cel:** rozpoznać, czy suma odpowiedzi dwóch komór traci tę samą część pozostałej objętości w kolejnych równych odstępach czasu.

## Teoria

W prostym liniowym modelu pojedynczej komory czas połowiczny to czas, po którym pozostaje połowa początkowej nadwyżki objętości względem poziomu równowagi. Po następnym takim samym odcinku zostaje połowa tego, co zostało poprzednio. W dwóch niezależnych, równoległych komorach po ustalonym skoku ciśnienia sumujemy objętości pozostałe **w tej samej chwili**, nie czasy połowiczne. Jeżeli komory opróżniają się z różną szybkością, wolniejsza z czasem stanowi coraz większą część sumy. Wtedy jeden czas połowiczny nie opisuje całego przebiegu.

## Rozwiązany przykład

W fikcyjnym modelu A i B zaczynają z nadwyżką po 8 jednostek. W każdej rundzie A zachowuje połowę swojej poprzedniej nadwyżki, B trzy czwarte.

| Runda | A | B | Suma |
|---|---:|---:|---:|
| 0 | 8 | 8 | 16 |
| 1 | 4 | 6 | 10 |
| 2 | 2 | 4,5 | 6,5 |

Pierwszy ułamek pozostałej sumy to 10/16 = 62,5%, a drugi 6,5/10 = 65%. Gdyby suma zachowywała się jak jedna komora, oba ułamki byłyby takie same. Wolniejsza B odpowiada za 50% sumy na początku, ale za około 69% po drugiej rundzie.

## Zadanie

A zaczyna z 12 jednostkami, B z 4. Zachowaj współczynniki z przykładu. Uzupełnij obie rundy, oblicz ułamki pozostałej sumy i sprawdź, czy uśrednienie współczynników A i B da wynik już po pierwszej rundzie. Następnie powtórz tylko obliczenie ułamków dla przypadku, w którym **obie** komory zachowują połowę objętości na rundę.

## Odpowiedź i uzasadnienie

Po pierwszej rundzie A = 6 i B = 3, zatem suma wynosi 9, czyli 56,25% z 16. Po drugiej A = 3 i B = 2,25, a suma wynosi 5,25, czyli około 58,33% z 9. Średnia 62,5% z dwóch współczynników przewiduje 10 zamiast 9, bo początkowe objętości nie są równe. Gdy obie komory zachowują połowę, suma spada z 16 do 8 i do 4: oba ułamki wynoszą 50%, mimo że objętości składowe są różne.

To papierowy model z wymyślonymi wielkościami, bez wspólnego oporu i innych sprzężeń. Nie służy do określenia rozpoznania, parametrów pacjenta ani nastaw urządzenia.

Źródło modelu: [A Simple Model Illustrating the Respiratory System’s Time Constant Concept](https://doi.org/10.1152/advan.00011.2006), *Advances in Physiology Education*.
