# 4.1. Wynik nie zmienił się, ale przedział niepewności jest szerszy

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Rozrzut odczytów a odniesienie](4_1_lekcja_rozrzut_a_odniesienie.md).

## Cel

Z fikcyjnej karty pomiaru obliczysz niepewność rozszerzoną i odróżnisz wpływ współczynnika rozszerzenia od zmiany samego wyniku.

## Teoria

Niepewność standardowa złożona (**u₍c₎**) opisuje niepewność wyniku w sposób odpowiadający odchyleniu standardowemu modelu pomiaru. Nie jest różnicą między wynikiem a znaną wartością wzorca. Niepewność rozszerzoną (**U**) oblicza się jako **k × u₍c₎**, gdzie **k** jest współczynnikiem rozszerzenia i nie ma jednostki. W tym ćwiczeniu wszystkie karty stosują symetryczny zapis **wynik ± U**. Nie zakładamy, że każdy raport ma taki format.

Większe **k** przy tej samej niepewności standardowej rozszerza zapisany przedział, ale nie przesuwa jego środka. Nie przypisuj przedziałowi konkretnego prawdopodobieństwa bez informacji o modelu i sposobie jego wyznaczenia. Przedział niepewności pojedynczego pomiaru nie jest zakresem referencyjnym danej populacji.

## Rozwiązany przykład

| Fikcyjna karta | Wynik | u₍c₎ | k | U | Przedział |
|---|---:|---:|---:|---:|---|
| A | 60 j.u. | 2 j.u. | 2 | 4 j.u. | 56–64 j.u. |
| B | 60 j.u. | 2 j.u. | 3 | 6 j.u. | 54–66 j.u. |

B ma szerszy przedział, mimo że wynik i niepewność standardowa są identyczne. Zmienił się tylko współczynnik zapisu niepewności rozszerzonej.

## Zadanie do samodzielnego wykonania

| Fikcyjna karta | Wynik | u₍c₎ | k |
|---|---:|---:|---:|
| C | 40 j.u. | 3 j.u. | 2 |
| D | 40 j.u. | 2 j.u. | 3 |
| E | 40 j.u. | 2 j.u. | nie podano |

1. Oblicz U i oba końce przedziału dla C oraz D. Porównaj niepewności standardowe.
2. Czy ten sam przedział dowodzi, że użyto tej samej metody albo że przedziały mają to samo prawdopodobieństwo pokrycia?
3. Co można zapisać dla E bez podstawiania domyślnego k?

## Odpowiedź i uzasadnienie

1. C i D dają **U = 6 j.u.** i przedział **34–46 j.u.**. C ma jednak większą niepewność standardową: 3 wobec 2 j.u. Inne pary współczynników dają ten sam iloczyn.
2. Nie. Równe końce to równość liczb w tym zapisie, nie dowód tej samej metody ani modelu. Żadna karta nie podaje prawdopodobieństwa pokrycia.
3. Można zapisać **wynik 40 j.u. i u₍c₎ = 2 j.u.**. Nie można obliczyć U ani końców przedziału bez brakującego k lub gotowego wyniku U.

Wszystkie liczby są umowne; ćwiczenie nie dotyczy norm, decyzji klinicznych ani zaleceń dla pacjenta.

Źródło: [JCGM/BIPM, VIM 2.35: niepewność rozszerzona](https://jcgm.bipm.org/vim/en/2.35.html) oraz [VIM 2.38: współczynnik rozszerzenia](https://jcgm.bipm.org/vim/en/2.38.html).
