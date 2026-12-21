# 1.3. Dwa ligandy i jedno miejsce wiązania

**Cel:** obliczysz, jak drugi ligand może zmniejszyć udział receptorów zajętych przez pierwszy, choć łączna zajętość rośnie.

## Teoria

Wyobraź sobie fikcyjny receptor z jednym miejscem: może być wolny albo zajęty przez A albo B, ale nie przez oba naraz. W równowadze najprostszy model stosuje prawo działania mas. Liczba receptorów z A względem wolnych receptorów to `a = [A]/KA`, a liczba receptorów z B względem wolnych to `b = [B]/KB`. Nawiasy oznaczają wolne stężenia, a `KA` i `KB` stałe dysocjacji w tych samych jednostkach. Jeśli na wolne receptory przypada umowna część 1, trzy części proporcji to `1 : a : b`. Dzieląc każdą przez `1 + a + b`, dostajesz udziały w całej puli. Ten model opisuje wiązanie, nie odpowiedź komórki.

## Rozwiązany przykład

W modelu A ma wolne stężenie 9 nM, a `KA = 3 nM`, więc a = 3. Bez B udział A wynosi 3/4 = 75%. Po dodaniu B w wolnym stężeniu 8 nM przy `KB = 4 nM` mamy b = 2. Części wynoszą 1 : 3 : 2: wolne jest 1/6 receptorów, A zajmuje 3/6 = 50%, a B 2/6. Łączna zajętość rośnie z 75% do 5/6 (około 83%), mimo że zajętość przez A spadła. Wolnego stężenia A w założeniach nie zmieniono.

## Zadanie

W drugim fikcyjnym modelu wolne stężenie A to 6 nM i `KA = 3 nM`. Wolne stężenie B wynosi najpierw 8 nM, potem 16 nM; `KB = 4 nM`. W obu chwilach osiągnięto równowagę.
1. Oblicz udział wolnych miejsc, miejsc z A i miejsc z B dla obu chwil.
2. Oceń zdanie: „Jeśli rośnie łączna zajętość, rośnie też zajętość przez A”. Czy z ułamków można wywnioskować zmianę odpowiedzi tkanki?

## Odpowiedź i uzasadnienie

1. Na początku a = 2, b = 2, więc odpowiednie udziały to 1/5, 2/5 i 2/5. Później a = 2, b = 4, więc otrzymujemy 1/7, 2/7 i 4/7.
2. Łączna zajętość rośnie z 4/5 do 6/7, a udział A maleje z 2/5 do 2/7. Więcej zajętych miejsc nie oznacza więcej miejsc zajętych przez konkretny ligand. Do wnioskowania o odpowiedzi tkanki potrzebna byłaby wiedza o skutkach związania każdego ligandu i przekazywaniu sygnału, której model nie dostarcza.

To model dydaktyczny z fikcyjnymi ligandami, nie opis działania konkretnego hormonu lub leku.
