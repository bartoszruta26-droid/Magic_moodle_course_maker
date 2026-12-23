# Moduł 34. Większa kowariancja po zmianie jednostki

**Cel:** Rozpoznasz, kiedy wzrost liczbowej kowariancji wynika ze zmiany jednostki, a nie ze zmiany związku liniowego.

## Teoria

Kowariancja zależy od jednostek obu cech. Jeśli tę samą długość w centymetrach zapiszesz w milimetrach, każdy odczyt długości pomnożysz przez 10. Kowariancja z drugą, niezmienioną cechą również wzrośnie dziesięciokrotnie. Odchylenie standardowe długości wzrośnie tak samo. Współczynnik Pearsona liczymy jako kowariancję podzieloną przez iloczyn odchyleń standardowych, dlatego dodatni przelicznik jednostek się skraca. Jeżeli któraś cecha jest stała, jej odchylenie standardowe wynosi zero i współczynnik Pearsona jest niezdefiniowany, nie zerowy.

## Rozwiązany przykład

Trzy fikcyjne pary ze stanowiska kalibracyjnego to (1 cm, 1 j.u.), (2 cm, 3 j.u.) i (3 cm, 2 j.u.). Średnie wynoszą 2 i 2, a suma iloczynów odchyleń od średnich to 1. Kowariancja próbki wynosi 1/(3−1) = 0,5 cm·j.u. Oba odchylenia standardowe wynoszą po 1 w swoich jednostkach; r = 0,5. Po zapisie tych samych długości jako 10, 20 i 30 mm kowariancja to 5 mm·j.u., a r = 5/(10 × 1) = 0,5. Nie dodano żadnej nowej pary.

## Ćwiczenie samodzielne

W serii A kowariancja to −2 cm·j.u., odchylenie standardowe długości wynosi 2 cm, a drugiej cechy 2 j.u. W niezależnej serii B kowariancja jest również −2 cm·j.u., ale odchylenia wynoszą 4 cm i 2 j.u.

1. Oblicz r w obu seriach.
2. Przelicz tylko długości A na milimetry i oblicz jej kowariancję oraz r jeszcze raz.
3. Czy można porównać siłę związku, mówiąc tylko, że „w A kowariancja ma teraz wartość bezwzględną dziesięć razy większą niż w B”? Co wpiszesz zamiast tego?

## Odpowiedź i uzasadnienie

A ma r = −2/(2 × 2) = **−0,5**, a B ma r = −2/(4 × 2) = **−0,25**. Po konwersji A ma kowariancję **−20 mm·j.u.**, odchylenie długości **20 mm** i nadal r = −20/(20 × 2) = **−0,5**. Porównanie samych liczb −20 i −2 w różnych jednostkach jest mylące. W opisanych próbkach wartość bezwzględna korelacji liniowej A jest większa niż w B; to opis tych par, nie dowód przyczynowości ani trafności pomiaru.

Źródło: [Penn State STAT 414, definicja współczynnika korelacji i jednostki kowariancji](https://online.stat.psu.edu/stat414/Lesson18). Dane są fikcyjne i nie są wynikami pacjenta.
