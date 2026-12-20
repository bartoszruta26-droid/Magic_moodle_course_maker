# Moduł 49. Liczba Biota: kiedy jedna temperatura jest dobrym przybliżeniem?

## Cel
Po lekcji obliczysz liczbę Biota dla modelowego przedmiotu i zdecydujesz, czy uprościć opis stygnięcia do jednej temperatury całego ciała.

## Teoria
Model jednej temperatury przyjmuje, że wnętrze przedmiotu jest prawie tak ciepłe jak jego powierzchnia w danej chwili. To przybliżenie jest użyteczne, gdy przewodzenie wewnątrz wyrównuje temperaturę sprawnie w porównaniu z oddawaniem ciepła na zewnątrz. Liczba Biota **Bi = hL₍c₎/k** zestawia te dwa procesy. Współczynnik h opisuje konwekcję na powierzchni, k przewodność materiału, a L₍c₎ = V/A jest długością charakterystyczną: objętość podzielona przez powierzchnię wymiany. Wynik nie ma jednostki. W tym modelu stosujemy roboczą regułę **Bi < 0,1** jako przesłankę za użyciem jednej temperatury. Duża liczba Bi nie jest miarą temperatury przedmiotu ani czasu stygnięcia.

## Rozwiązany przykład
Dwa fikcyjne sześciany oddają ciepło przez wszystkie sześć ścian. Dla boku a długość charakterystyczna to a³/(6a²) = a/6. Przy h = 10 W/(m²·K) i k = 1 W/(m·K) kostka o boku 0,03 m ma L₍c₎ = 0,005 m i **Bi = 0,05**. Dla boku 0,12 m otrzymujemy L₍c₎ = 0,02 m i **Bi = 0,20**. Model jednej temperatury jest lepiej uzasadniony dla mniejszej kostki, choć obie wykonano z tego samego materiału.

## Ćwiczenie samodzielne
Ten sam fikcyjny przedmiot ma V = 0,004 m³, A = 0,20 m² i k = 2 W/(m·K). W wariancie P współczynnik powierzchniowy wynosi 5 W/(m²·K), a w Q 20 W/(m²·K). Oblicz L₍c₎ i obie liczby Biota. W którym wariancie model jednej temperatury jest lepiej uzasadniony? Czy zmieniła się przewodność materiału?

## Odpowiedź i uzasadnienie
L₍c₎ = **0,02 m**. W P: **Bi = 0,05**. W Q: **Bi = 0,20**. Według przyjętej reguły lepszym kandydatem do uproszczenia jest P. W Q powierzchnia wymienia ciepło sprawniej względem przewodzenia w środku, więc nie należy pomijać możliwego gradientu temperatury. Przewodność materiału k pozostała taka sama.

Źródło: [MIT, model skupionej pojemności cieplnej i kryterium Biota](https://web.mit.edu/snively/www/2_005%20Coursenotes-1.pdf#page=260). To modele przedmiotów, nie tkanek; liczby nie służą do wyznaczania parametrów zabiegów.
