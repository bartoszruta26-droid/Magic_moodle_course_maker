# 4.12. Rozcieńczenie może przywrócić odczyt do zakresu, ale nie potwierdza wyniku samo z siebie

**Cel:** sprawdzić, czy dwa odczyty z tabeli pozwalają oszacować tę samą wartość wyjściową przy różnych współczynnikach.

## Teoria

Zakres roboczy opisuje przedział, w którym dana metoda daje wyniki o odpowiedniej jakości w jej określonych warunkach. Jeśli odczyt po rozcieńczeniu jest w tym przedziale, a zastosowane przeliczenie jest dla tej metody zwalidowane, wartość wyjściową szacuje się przez pomnożenie wyniku przez współczynnik rozcieńczenia. To, że każdy odczyt osobno mieści się w przedziale, nie dowodzi zgodności przeliczeń. Wyniku poniżej dolnej granicy nie zamieniamy w dokładną liczbę tylko dlatego, że można wykonać mnożenie.

[Przewodnik Eurachem: The Fitness for Purpose of Analytical Methods, wyd. 3, §5.4](https://www.eurachem.org/images/stories/Guides/pdf/MV_guide_3rd_ed_V1_EN.pdf) omawia sprawdzanie zakresu całej metody, w tym etapów rozcieńczania, a nie tylko zakresu przyrządu. Tu nie wykonujemy rozcieńczeń; pracujemy na fikcyjnej karcie papierowej.

## Rozwiązany przykład

Kartka podaje zakres odczytu 5–40 j.u. W jednym wariancie współczynnik wynosi 2, a odczyt 28. W drugim współczynnik wynosi 4 i odczyt to 14. Obie liczby są w zakresie. Szacunki wyjściowe wynoszą 2 × 28 = 56 i 4 × 14 = 56. Ta zgodność jest dobrą kontrolą rachunku, ale nie zastępuje walidacji metody na właściwym materiale.

## Samodzielne zadanie

Papierowa karta ma ten sam zakres roboczy: **5–40 j.u.** W ćwiczeniu przeliczenia porównuje się według fikcyjnej zasady: różnica między dwoma szacunkami nie może przekraczać 4 j.u. Nie jest to kryterium kliniczne.

| Wariant | Współczynnik | Odczyt |
|---|---:|---:|
| A | 2 | 32 |
| B | 4 | 14 |
| C | 16 | < 5 |

1. Oblicz szacunki A i B i oceń zgodność według reguły ćwiczenia.
2. Czy w C wolno zapisać dokładne 80 j.u.? Uzasadnij.
3. Napisz jedno zdanie do notatki o A i B, które odnotowuje problem, ale nie rozstrzyga jego przyczyny.

## Odpowiedź i uzasadnienie

1. **A = 64, B = 56, różnica = 8 j.u.** Oba odczyty były w zakresie, ale przeliczenia nie spełniają umownego warunku 4 j.u.
2. **Nie.** Nie odczytano dokładnej liczby 5. Zapis „< 5” należy zachować; mnożenie granicy nie daje zmierzonej wartości wyjściowej.
3. „Dwa przeliczenia dały 64 i 56 j.u.; różnica przekracza kryterium ćwiczenia, więc należy sprawdzić dane wejściowe i warunki metody przed podaniem wartości”. Z samej niezgodności nie wiemy, czy przyczyną jest współczynnik, zapis, wpływ próbki czy ograniczenie metody.

Liczby są demonstracyjne, nie służą do interpretacji oznaczeń pacjenta ani wyboru procedury.
