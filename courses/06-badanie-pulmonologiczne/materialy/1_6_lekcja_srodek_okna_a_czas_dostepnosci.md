# 1.6. Środek okna a chwila, w której znamy średnią

**Cel:** przypisz tę samą średnią trzech kolejnych próbek do środka lub końca okna i odróżnij czas na wykresie od chwili dostępności wyniku.

## Teoria

Średnią z trzech kolejnych próbek możemy przypisać do czasu środkowej próbki albo do końca okna. Jeśli używamy dokładnie tych samych trzech liczb, wysokość punktu na wykresie się nie zmienia. Zmienia się jego położenie na osi czasu.

W zapisie analizowanym później można narysować średnią w środku okna. W podglądzie na żywo ta liczba nie jest znana w środku okna, bo ostatnia próbka jeszcze nie nadeszła. Do ujawnienia tej różnicy nie potrzeba żadnych norm zdrowotnych, tylko kolejności próbek.

## Rozwiązany przykład

W fikcyjnym przebiegu przepływu odczyty w sekundach 0, 1 i 2 wynoszą 0, 0 i 9 jednostek. Ich średnia to 3. Wykres wycentrowany pokaże ją w **1 s**, a wykres z wartością na końcu okna w **2 s**. W obu przypadkach obliczenie jest możliwe dopiero po odczycie z 2 s. Punkt o wysokości 3 przy 1 s nie dowodzi, że surowy sygnał wzrósł już w tej sekundzie: surowy odczyt wynosił wtedy 0.

## Zadanie

W sekundach 1, 2, 3 i 4 fikcyjny czujnik podaje odpowiednio **0, 0, 6, 12**. Oblicz średnie dla okien 1–3 s i 2–4 s. Osobno zaznacz czas punktu na obu wykresach i najwcześniejszą chwilę, w której wynik jest dostępny. Czy średnia w środku drugiego okna jest dostępna na żywo w 3 s?

## Odpowiedź i uzasadnienie

| Okno | Średnia | Punkt w środku | Punkt na końcu | Najwcześniej dostępna |
| --- | ---: | ---: | ---: | ---: |
| 1–3 s | 2 | 2 s | 3 s | 3 s |
| 2–4 s | 6 | 3 s | 4 s | 4 s |

**Nie.** Średnia drugiego okna zawiera odczyt 12 z 4 s i możemy ją zapisać pod etykietą 3 s dopiero po jego otrzymaniu. Porównując wykresy, sprawdź sposób przypisania czasu, zanim nazwiesz różnicę opóźnieniem czujnika.

Źródło: [NIST, średnia krocząca centrowana](https://itl.nist.gov/div898/handbook/pmc/section4/pmc422.htm). Przykłady to syntetyczna demonstracja przetwarzania danych, nie ocena badania.
