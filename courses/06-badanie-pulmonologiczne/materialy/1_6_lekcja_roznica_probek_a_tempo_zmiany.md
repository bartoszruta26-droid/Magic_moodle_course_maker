# 1.6. Sygnał oddechowy w symulacji: różnica próbek a tempo zmiany

**Cel:** porównasz średnie tempo zmiany sygnału zapisanego w nierównych odstępach czasu.

## Teoria

Różnica dwóch odczytów mówi, o ile zmienił się sygnał. Średnie tempo na odcinku to ta różnica podzielona przez czas między odczytami: **(x₂ − x₁)/(t₂ − t₁)**. Dla sygnału w jednostkach umownych i znacznika czasu w sekundach wynik ma jednostkę j.u./s. Nie obliczaj tempa, gdy znaczniki czasu są identyczne. Średnie tempo nie pokazuje skoków ani zmian kierunku między próbkami.

## Rozwiązany przykład

W fikcyjnej symulacji sygnał ma wartości 4, 8, 14 j.u. przy czasach odpowiednio 0, 0,5 i 2,5 s. Pierwsza zmiana to +4 j.u., czyli **+8 j.u./s**. Druga to +6 j.u., ale w 2 s, czyli **+3 j.u./s**. Większa zmiana wystąpiła na drugim odcinku; większe tempo na pierwszym.

## Zadanie

Kolejne odczyty to 12, 9 i 3 j.u., przy czasach 0, 0,25 i 1,75 s. Oblicz średnie tempo każdego odcinka. Na którym odcinku spadek był większy, a na którym szybszy? Co zrobisz, jeśli ostatni odczyt błędnie otrzymał czas 0,25 s?

## Odpowiedź i uzasadnienie

Pierwszy odcinek: −3/0,25 = **−12 j.u./s**. Drugi: −6/1,5 = **−4 j.u./s**. Większy spadek, 6 j.u., wystąpił w drugim odcinku; szybszy spadek w pierwszym, bo 12 > 4 po pominięciu znaku. Przy powtórzonym znaczniku drugiego tempa nie da się obliczyć: opisz problem z czasem zamiast dzielić przez zero. Przykład nie służy do oceny oddychania konkretnej osoby.
