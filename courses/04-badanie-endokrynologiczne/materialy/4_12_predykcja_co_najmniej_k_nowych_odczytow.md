# 4.12. „Co najmniej dwa z trzech” nie znaczy „cała seria”

**Cel:** Z rang obliczysz, jak często ustalona reguła progowa obejmuje co najmniej k z m nowych odczytów, i odróżnisz to od objęcia wszystkich.

## Teoria

W ćwiczeniu próg to maksimum n wcześniejszych odczytów. Przyjmujemy, że wcześniejsze i nowe wyniki są wymienne: przed pomiarem żadna etykieta nie ma przewagi w kolejności wyników. Zakładamy też brak remisów. Dla całego zestawu n + m wyników etykiety „wcześniejszy” i „nowy” można wtedy traktować jako losowo rozmieszczone po uporządkowaniu od największego.

Żeby **co najmniej k nowych odczytów** było poniżej wcześniejszego maksimum, najwyżej m − k nowych może leżeć nad nim. Niepowodzenie oznacza więc, że wszystkie spośród **r = m − k + 1 najwyższych rang** zajęły odczyty nowe. Prawdopodobieństwo tego niepowodzenia wynosi C(m,r)/C(n+m,r), gdzie C(a,b) oznacza liczbę wyborów b elementów spośród a. Odjęcie od 1 daje pokrycie reguły. Dla k = m mamy r = 1, czyli znów n/(n+m).

To pokrycie w powtórzeniach, w których od nowa powstają zarówno wcześniejsza próbka, jak i seria następna. Nie jest ono gwarancją dla znanej, konkretnej wartości progu ani stwierdzeniem o przedziale referencyjnym.

## Rozwiązany przykład

Mamy n = 9 wcześniejszych odczytów i m = 3 nowe. Chcemy objąć co najmniej 2 nowe. Warunek zawodzi tylko wtedy, gdy oba najwyższe wyniki wśród 12 są nowe. Dwie najwyższe rangi można obsadzić 3 parami nowych etykiet spośród 66 par wszystkich etykiet. Pokrycie wynosi **1 − 3/66 = 21/22 ≈ 95,45%**. Dla wszystkich trzech nowych odczytów jest to **9/12 = 75%**. To różne zdarzenia, choć używamy tego samego progu.

## Zadanie do samodzielnego wykonania

Przyjmij n = 6 wcześniejszych i m = 4 nowe odczyty z fikcyjnego stanowiska. Oblicz pokrycie dla co najmniej 3 nowych odczytów i dla wszystkich 4. Czy ten sam rachunek wystarczy, jeśli wcześniej używano innego przyrządu, wprowadzającego stałe przesunięcie?

### Odpowiedź i uzasadnienie

Dla co najmniej 3 wystarczą co najwyżej jeden nowy wynik ponad maksimum. Niepowodzenie to obie najwyższe rangi nowe, co ma prawdopodobieństwo C(4,2)/C(10,2) = 6/45. Zatem pokrycie wynosi **13/15 ≈ 86,67%**. Dla wszystkich 4 to **6/10 = 60%**. Jeżeli przyrządy różnią się stałym przesunięciem, nie można założyć wymienności rang bez dodatkowych podstaw. Rachunek nie potwierdza wówczas obu wartości dla takiego porównania.

**Źródło tła:** [Durham University: Nonparametric predictive inference for future order statistics](https://durham-repository.worktribe.com/output/1358216/nonparametric-predictive-inference-for-future-order-statistics). Powyższy rachunek to własne wyprowadzenie z równomiernego przydziału etykiet do rang. Przykłady nie są progami klinicznymi.
