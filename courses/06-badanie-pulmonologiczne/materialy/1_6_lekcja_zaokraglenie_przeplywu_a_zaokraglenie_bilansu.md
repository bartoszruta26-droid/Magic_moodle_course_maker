# 1.6. Zaokrąglenie przepływu przed sumą a zaokrąglenie wyniku

**Cel:** Policzysz objętość z odcinków przepływu i rozpoznasz, który krok utracił informację o małych zmianach sygnału.

## Teoria

Dla stałego przepływu na odcinku objętość to przepływ razy czas. Dla kilku odcinków dodaj objętości. Jeśli przepływ jest zaokrąglany już na wejściu, różnica w każdym odcinku wnosi się do sumy. Jeżeli odczyt wyświetlany ma krok 0,1 L/s i zwykłe zaokrąglenie do najbliższego kroku, maksymalny błąd samego zaokrąglenia wynosi 0,05 L/s na odcinek. Wspólny kierunek zaokrągleń może się utrzymywać; nie zakładaj, że błędy zniosą się automatycznie. To odrębne od błędów czujnika.

## Rozwiązany przykład

W fikcyjnej aparaturze przepływ przez dwie kolejne sekundy to po 0,24 L/s. Na danych przed zaokrągleniem otrzymasz 0,48 L, czyli **0,5 L** po zaokrągleniu gotowego wyniku do 0,1 L. Jeśli masz tylko dwa odczyty 0,2 L/s z ekranu, rachunek daje **0,4 L**. Różnica między dwiema liczbami końcowymi wynika z kolejności zaokrąglania, a nie z innego przepływu w aparaturze.

## Zadanie samodzielne

Trzy jednosekundowe odcinki mają po 0,26 L/s przed zaokrągleniem. Policz objętość z dokładniejszych danych i zaokrąglij ją na końcu. Policz też objętość używając wyłącznie odczytów zaokrąglonych do 0,1 L/s. Jaka jest maksymalna różnica wynikająca z samego zaokrąglenia wejść, jeśli znasz tylko regułę zaokrąglenia i łączny czas 3 s?

### Odpowiedź i uzasadnienie

Dokładniejsza suma to **0,78 L**, wyświetlana na końcu jako **0,8 L**. Z trzech odczytów 0,3 L/s otrzymasz **0,9 L**. W tym przykładzie różnica względem dokładniejszej sumy to 0,12 L, a maksymalny błąd samego zaokrąglenia wejść może wynieść **0,05 L/s × 3 s = 0,15 L**. Odczyty z podziałką 0,1 L/s nie pozwalają odtworzyć pełnej precyzji danych.

To fikcyjna aparatura, nie pomiar u człowieka.
