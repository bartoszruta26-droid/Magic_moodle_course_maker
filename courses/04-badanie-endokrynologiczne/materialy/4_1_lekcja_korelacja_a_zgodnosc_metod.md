# Lekcja 4.1. Korelacja nie oznacza zgodności odczytów

**Cel:** Z par fikcyjnych odczytów obliczysz różnice i rozpoznasz, kiedy dwie metody zmieniają się razem, ale nie dają takich samych liczb.

Uzupełnienie [modułu 4.1](../course.md). Używamy kart z abstrakcyjnymi wynikami w tej samej jednostce umownej. Nie wykonujemy badań ani nie podejmujemy decyzji klinicznych.

## Teoria

Korelacja liniowa mówi, jak ściśle pary punktów układają się wzdłuż prostej. **Zgodność odczytów** dotyczy innego pytania: czy obie metody podają wystarczająco zbliżone wartości dla tej samej próbki? Idealna dodatnia korelacja oznacza, że punkty leżą na rosnącej prostej, ale niekoniecznie na prostej, na której A = B.

Żeby zobaczyć różnicę, odejmij odczyt A od odczytu B dla każdej próbki z osobna. W ocenie rzeczywistej zamienności ważne są m.in. wielkość i rozrzut różnic, zakres pomiarów oraz wcześniej określona dopuszczalna rozbieżność. Trzy wiersze z ćwiczenia niczego nie walidują.

## Przykład rozwiązany

Metoda A podaje kolejno 10, 20 i 30. Dla tych samych trzech próbek metoda B podaje 15, 25 i 35. Obie rosną w tym samym tempie i mają idealną dodatnią korelację, ale różnice B − A wynoszą +5, +5 i +5. Zastępując jeden odczyt drugim bez uwzględnienia różnicy, zmienilibyśmy każdą liczbę.

## Zrób samodzielnie

| Fikcyjna próbka | Metoda A | Metoda C | Metoda D |
| --- | ---: | ---: | ---: |
| 1 | 10 | 12 | 10 |
| 2 | 20 | 24 | 20 |
| 3 | 30 | 36 | 30 |

1. Oblicz C − A i D − A w każdym wierszu. Które różnice rosną razem z odczytem A?
2. Obie pary metod mają idealną dodatnią korelację. Czy mają identyczne różnice?
3. Czy identyczne odczyty D i A w trzech wierszach wystarczają do potwierdzenia zamienności metod w całym zakresie?

## Odpowiedź i uzasadnienie

1. C − A: +2, +4, +6; D − A: 0, 0, 0. Tylko różnice C − A rosną. W tej tabeli wynoszą 20% odczytu A.
2. Nie. Zarówno C = 1,2 × A, jak i D = A tworzą rosnącą prostą. Tylko D daje tutaj te same odczyty co A.
3. Nie. Wiemy jedynie, że w trzech pokazanych parach nie ma różnicy. Nie wiemy, co dzieje się poza tymi punktami ani jakie rozbieżności byłyby dopuszczalne w zamierzonym użyciu.

**Źródło:** [Bland i Altman, oryginalna praca o ocenie zgodności metod pomiarowych (1986)](https://pubmed.ncbi.nlm.nih.gov/2868172/).
