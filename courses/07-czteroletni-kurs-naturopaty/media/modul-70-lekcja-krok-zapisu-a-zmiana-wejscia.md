# Moduł 70. Lekcja: krok zapisu a zmiana wejścia

**Cel:** na papierowym modelu sprawdzisz, czy identyczne odczyty dowodzą, że wejście się nie zmieniło.

## Teoria

Próbkowanie ustala **kiedy** pobieramy wartość; kwantyzacja ustala, do którego z dostępnych poziomów przypiszemy pobraną wartość. W tej lekcji papierowy model zapisuje najbliższą wielokrotność 0,5 jednostki, a dokładnie w połowie wybiera wyższą. Na przykład poziom 2,0 reprezentuje wszystkie wejścia od 1,75 włącznie do 2,25 bez tej górnej granicy. To przykład ze środka skali, a nie obcięcie na jej końcu.

## Przykład rozwiązany

- Wejście zmienia się z **2,12 na 2,23**: to różnica 0,11, lecz oba odczyty wynoszą **2,0**, bo obie liczby są w tym samym przedziale.
- Wejście zmienia się z **2,24 na 2,26**: to różnica tylko 0,02, lecz zapis skacze z **2,0 na 2,5**, bo para leży po dwóch stronach granicy 2,25. Skok zapisu o 0,5 nie oznacza skoku wejścia o 0,5.

## Ćwiczenie samodzielne

Narysuj na kartce progi **4,25** i **4,75**. Połóż na osi cztery kartki z wartościami **4,26**, **4,73**, **4,74** i **4,75**. Zapisz wynik z modelu dla każdej kartki. Porównaj zmianę wejścia i zapisu w parach 4,26 → 4,73 oraz 4,74 → 4,75. Na koniec zakryj kartki wejściowe: na podstawie dwóch kolejnych zapisów 4,5 podaj przedział możliwych wejść i powiedz, czy da się ustalić kierunek zmiany.

## Odpowiedź i uzasadnienie

Pierwsze trzy kartki dają **4,5**, czwarta **5,0**. W pierwszej parze wejście rośnie o 0,47, a zapis się nie zmienia. W drugiej wejście rośnie o 0,01, a zapis o 0,5; 4,75 leży na progu i zgodnie z regułą należy do wyższego poziomu. Każdy zapis 4,5 odpowiada przedziałowi **od 4,25 włącznie do 4,75 bez tej granicy**. Dwa takie zapisy nie pokazują, czy wejście wzrosło, zmalało, czy pozostało takie samo.

To ćwiczenie o interpretacji fikcyjnego zapisu. Nie określa dokładności żadnego rzeczywistego toru pomiarowego.

- [Program kursu: moduł 70](../course.md)
- [Analog Devices, MT-001, rys. 1: schodkowa charakterystyka idealnego przetwornika](https://www.analog.com/media/en/training-seminars/tutorials/MT-001.pdf#page=1)
