# 4.12 · Zadanie: jeden przyszły odczyt czy średnia nowej serii?

**Cel:** dobierz zakres predykcji do tego, co ma zostać zmierzone po raz kolejny, i odróżnij go od przedziału dla średniej procesu.

W modelu niezależnych odczytów z tej samej stabilnej populacji o rozkładzie normalnym połowa szerokości przedziału predykcji dla średniej z `m` przyszłych odczytów to `t × s × √(1/n + 1/m)`. Parametry `n` i `s` pochodzą z wcześniejszej serii. Dla pojedynczego odczytu `m = 1`. Przy przedziale ufności dla średniej procesu połowa szerokości wynosi `t × s/√n` i nie używa się `m`.

**Rozwiązany przykład:** jeżeli w poprzedniej serii było 9 odczytów, to dla pojedynczej nowej obserwacji składnik pod pierwiastkiem wynosi 1/9 + 1; dla średniej z czterech niezależnych nowych obserwacji wynosi 1/9 + 1/4. Drugie pytanie daje węższą predykcję, choć wcześniejsza seria jest ta sama.

## Przypadek testowy

Fikcyjna karta ma 16 niezależnych wcześniejszych odczytów, średnią 50 i odchylenie 4. Użyj `t = 2,131`. Masz ocenić raporty o jednym kolejnym odczycie oraz o średniej z 4 nowych niezależnych odczytów.

1. Oblicz i podpisz trzy przedziały: dla średniej procesu, dla jednego przyszłego odczytu, dla średniej czterech przyszłych odczytów.
2. Wskaż, czy 56 mieści się w każdym z nich. Czy odpowiedź może się zmienić w zależności od tego, czy w raporcie 56 było jedną obserwacją czy średnią z czterech?
3. Co zrobisz, jeśli cztery wartości to cztery kopie jednego odczytu, a nie niezależne obserwacje?

Oddaj obliczenia oraz krótkie uzasadnienie. Maksymalnie 8 pkt.

Źródła: [NIST, przedział predykcji dla średniej przyszłych odczytów](https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/predlimi.htm) i [NIST, przedział ufności dla średniej](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm). Przykłady nie dotyczą wyników pacjentów.
