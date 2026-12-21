# 1.3. Usuwanie przy średnim stężeniu a średnie tempo usuwania

**Cel:** sprawdzić, czy przy nasycającym się usuwaniu można najpierw uśrednić stężenie, a dopiero potem obliczyć tempo usuwania.

## Teoria

W fikcyjnym modelu sygnału tempo usuwania opisuje wzór R(C) = M × C/(K + C). Tempo rośnie ze stężeniem, ale zbliża się do górnej granicy M: taki sam przyrost stężenia przy większych wartościach daje mniejszy przyrost tempa. Dlatego w dwóch równie długich etapach trzeba osobno obliczyć tempa, a potem je uśrednić. Podstawienie średniego stężenia do wzoru zamienia kolejność tych operacji i może dać inny wynik.

## Rozwiązany przykład

Przy M = 12 i K = 2 model utrzymuje po jednej minucie kolejno C = 2 i C = 6. R(2) = 6 jednostek/min, a R(6) = 9 jednostek/min. Średnie tempo wynosi 7,5 jednostki/min. W innym przebiegu C jest stale równe 4. To ta sama średnia wartość C, ale R(4) = 8 jednostek/min. Po dwóch minutach usunięto w tych modelowych przebiegach odpowiednio 15 i 16 jednostek.

## Zadanie samodzielne

Teraz M = 18 i K = 2. Porównaj przebieg A: jedna minuta przy C = 1 i jedna przy C = 7, oraz przebieg B: dwie minuty przy C = 4. Policz średnie stężenie, średnie tempo i łączną usuniętą ilość w każdym przebiegu.

## Odpowiedź i uzasadnienie

Oba średnie stężenia wynoszą 4. W A mamy R(1) = 6 i R(7) = 14 jednostek/min; średnia to 10 i łącznie 20 jednostek. W B R(4) = 12 jednostek/min i po dwóch minutach 24 jednostki. Wysoki etap A dodaje tylko 2 jednostki/min względem stałego 4, a niski odejmuje 6. Te różnice się nie znoszą. Stężenia są tu narzucone na potrzeby obliczeń; to nie przebieg swobodnego zaniku ani opis konkretnego hormonu.
