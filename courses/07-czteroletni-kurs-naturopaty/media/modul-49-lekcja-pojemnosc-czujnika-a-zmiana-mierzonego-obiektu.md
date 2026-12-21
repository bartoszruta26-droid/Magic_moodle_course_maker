# Moduł 49. Czujnik może zmienić temperaturę mierzonego obiektu

**Cel:** Z bilansu ciepła obliczysz końcową temperaturę fikcyjnego czujnika i obiektu oraz odróżnisz wpływ pomiaru od opóźnienia odczytu.

## Teoria

Samo opóźnienie czujnika mówi o tym, kiedy odczyt zbliża się do temperatury otoczenia. Jeśli jednak czujnik ogrzewa się kosztem małego obiektu w izolowanym układzie, może zmienić również temperaturę obiektu. Gdy ich pojemności cieplne C₁ i C₂ są stałe, nie ma strat ani innych źródeł ciepła, a układ osiąga wspólną temperaturę T, bilans ma postać **C₁(T − T₁) + C₂(T − T₂) = 0**. Temperatura końcowa jest średnią ważoną pojemnościami, nie zwykłą średnią dwóch liczb.

## Rozwiązany przykład

W fikcyjnym modelu obiekt ma 40°C i pojemność cieplną 10 J/K, a chłodny czujnik 16°C i 2 J/K. Wspólna temperatura wynosi **(10 × 40 + 2 × 16)/(10 + 2) = 36°C**. Obiekt oddał 40 J (10 × 4 K), a czujnik przyjął 40 J (2 × 20 K). Odczekanie na ustalenie odczytu nie odzyska początkowych 40°C: w tym modelu sam obiekt naprawdę ostygł.

## Zadanie samodzielne

Obiekt ma początkowo 30°C i pojemność 9 J/K. Dwa czujniki mają początkowo 18°C. W osobnych powtórzeniach z takim samym odtworzonym stanem początkowym użyj czujnika A o pojemności 3 J/K, a potem czujnika B o pojemności 1 J/K. Policz wspólną temperaturę dla obu prób. Który czujnik mniej wpływa na obiekt? Czy z tego rachunku wiadomo, który szybciej się ustali?

### Odpowiedź i uzasadnienie

Z czujnikiem A temperatura wyniesie **27°C**, czyli spadnie o 3°C. Z B będzie to **28,8°C**, czyli spadek o 1,2°C. W tych warunkach B mniej zmienia obiekt. Sam bilans nie podaje czasu: tempo zależy także od warunków wymiany ciepła między obiektem i czujnikiem.

To model rachunkowy bez ogrzewania osób, doboru zabiegów i interpretacji temperatury ciała.
