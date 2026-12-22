# 4.12. Wszystkie odczyty z próby to nie wszystkie odczyty procesu

**Cel:** rozróżnić odsetek objęty przedziałem tolerancji statystycznej od poziomu ufności i sprawdzić, czy liczba niezależnych odczytów wystarcza do zadanej deklaracji.

## Teoria
Przedział od najmniejszego do największego odczytu obejmuje całą zebraną próbę. Nie oznacza to, że obejmie wszystkie wyniki z tego samego procesu. W przedziale tolerancji statystycznej ustalamy osobno docelowy udział wyników procesu, który przedział ma objąć, oraz poziom ufności tej deklaracji. To inne pytanie niż oszacowanie średniej albo prognoza jednego nowego wyniku.

Dla niezależnych losowych obserwacji z tego samego ciągłego rozkładu, jeśli granicami są minimum i maksimum, poziom ufności objęcia co najmniej części p wynosi `1 − n × p^(n−1) + (n−1) × p^n`. Parametr n oznacza liczbę niezależnych obserwacji, a p zapisujemy jako ułamek. Sens praktyczny: przy wielokrotnym pobieraniu prób określa to, jak często tak zbudowany przedział obejmie co najmniej zadany udział rozkładu.

## Przykład rozwiązany
W fikcyjnej symulacji przyrządu 10 niezależnych odczytów ma minimum 42 i maksimum 58 j.u. W próbie przedział 42–58 obejmuje 10 z 10 wyników. Dla celu p = 0,80 wzór daje jednak `1 − 10 × 0,8^9 + 9 × 0,8^10 ≈ 0,6242`, czyli około **62,4% ufności**, a nie 100%. Przedział ma zbyt małą ufność, aby raport deklarował „co najmniej 80% z ufnością 95%”.

## Zadanie
Dwie nowe, fikcyjne serie z tego samego stabilnego modelu mają takie same granice 42–58 j.u.; pierwsza zawiera 20, druga 22 niezależne odczyty. Dla celu 80% oblicz poziom ufności każdej serii. Która spełnia założone 95%? Czy ponowne wpisanie dwóch wyników z pierwszej serii zmieni odpowiedź?

## Odpowiedź i uzasadnienie
Dla n = 20 wychodzi około **93,1%**, dla n = 22 około **95,2%**. Tylko druga seria spełnia wymóg przy podanych założeniach. Kopie nie są nowymi obserwacjami, więc w pierwszej serii n nadal wynosi 20. Nie zmieniaj też modelu po obejrzeniu granic: zaokrąglone dane o skokowej skali, skorelowane powtórzenia i zmiana warunków wymagają ponownego sprawdzenia założeń.

To model dydaktyczny, nie zakres referencyjny, próg rozpoznania ani kryterium przyjęcia próbki. [NIST: przedział tolerancji z minimum i maksimum](https://itl.nist.gov/div898/handbook/prc/section2/prc264.htm).
