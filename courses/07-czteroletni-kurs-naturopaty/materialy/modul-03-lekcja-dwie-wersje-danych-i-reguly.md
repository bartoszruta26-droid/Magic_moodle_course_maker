# Moduł 3. Nowsze dane a nowa reguła liczenia

**Cel:** Ustal, czy zmiana liczby w raporcie wynika ze zmiany danych, reguły analizy, czy z obu naraz.

## Teoria
Jedna wersja zbioru może posłużyć do kilku analiz. Z kolei jedną metodę można zastosować do dwóch wersji danych. Porównanie starego raportu z nowym nie pozwala oddzielić przyczyn, jeśli zmieniły się obie rzeczy. Zapisz identyfikatory danych i reguły. Na prostym, odtwarzalnym przykładzie porównaj dwa warianty, które różnią się tylko jednym z tych elementów.

## Przykład rozwiązany
Fikcyjne wyniki zadania edukacyjnego: D1 = 2, 3, 4; D2 = 2, 3, 4, 5. Reguła R1 liczy wyniki większe niż 3, R2 liczy 3 lub więcej. D1 z R1 daje 1, D1 z R2 daje 2. D2 z R1 daje 2, D2 z R2 daje 3. Różnica między pierwszym a ostatnim raportem wynosi 2, lecz dopiero porównania przy jednej stałej wskazują, co dołożyło każde przeliczenie w tych danych.

## Ćwiczenie samodzielne
Pierwszy raport zawiera 1 z wersji K1 (1, 4, 6), policzone przy regule „więcej niż 4”. Drugi podaje 4 z wersji K2 (1, 4, 6, 4, 7), przy regule „co najmniej 4”.
1. Uzupełnij dwa brakujące pola: K1 z nową regułą i K2 ze starą.
2. Przy której wersji danych zmiana reguły bardziej zmienia licznik? Czy różnicę między raportami można przypisać tylko nowej wersji zbioru?

## Odpowiedź i uzasadnienie
K1 z nową regułą daje **2**, K2 ze starą daje **2**. Zmiana reguły dodaje 1 w K1 i 2 w K2, ponieważ w drugiej wersji są dwie wartości równe 4. Zachowując starą regułę, nowe dane zmieniają licznik z 1 na 2; zachowując nową, z 2 na 4. Nie można przypisać całej różnicy 1→4 tylko danym i nie ma jednej wielkości wpływu reguły bez wskazania wersji danych. To kontrola dokumentacji obliczenia, nie niezależne potwierdzenie skuteczności.

Tło: [National Academies, Reproducibility and Replicability in Science](https://www.nationalacademies.org/read/25303/chapter/7) o zapisie wersji danych, kodu i warunków analizy. Dane są fikcyjne i nie są pomiarami zdrowotnymi.
