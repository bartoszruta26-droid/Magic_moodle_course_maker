# Lekcja 4.1. Niepewność wejścia a jego wpływ na wynik

**Cel:** W fikcyjnym modelu liniowym obliczysz, która składowa bardziej wpływa na niepewność wyniku, i sprawdzisz, gdzie ulepszenie pomiaru najbardziej pomaga.

Uzupełnienie [modułu 4.1](../course.md) i [lekcji o wspólnej składowej dwóch odczytów](4_1_lekcja_wspolna_skladowa_a_niepewnosc_roznicy.md). Używamy umownych jednostek, bez zakresów klinicznych.

## Teoria

Samo porównanie niepewności danych wejściowych nie mówi, która z nich najbardziej wpływa na wynik. Trzeba uwzględnić, **o ile zmienia się wynik**, kiedy wejście zmieni się o jednostkę. To jest rola współczynnika czułości. Dla wzoru liniowego y = a × x + b × z, ze stałymi a i b i bez kowariancji x oraz z, wkłady standardowe mają wielkości |a| × u(x) i |b| × u(z). Niepewność wyniku to pierwiastek z sumy ich kwadratów. Znak mnożnika określa kierunek zmiany wyniku, ale nie znak wkładu do wariancji.

## Przykład rozwiązany

W fikcyjnym wzorze y = 3x − z, u(x) = 1, a u(z) = 2. Większą niepewność wejściową ma z, lecz wkłady do wyniku wynoszą odpowiednio **3** i **2**. Niepewność wyniku to √(9 + 4) = **około 3,61**. W tym modelu bardziej wpływa pomiar x.

## Zrób samodzielnie

W drugiej procedurze y = 0,5x + 4z. Wyniki wejściowe nie mają wspólnej składowej niepewności w przyjętym modelu, a u(x) = 4 i u(z) = 1.

1. Oblicz oba wkłady i niepewność wyniku bez udoskonalenia.
2. Można o połowę zmniejszyć niepewność albo x, albo z, pozostawiając wszystkie inne warunki bez zmian. Oblicz obie możliwości i wskaż lepszą dla niepewności wyniku.
3. Czy można użyć tej samej sumy kwadratów bez sprawdzenia, jeśli oba pomiary zależą od tego samego wzorca?

## Odpowiedź i uzasadnienie

1. Wkłady to **2** dla x i **4** dla z. Razem √(4 + 16) = **około 4,47**.
2. Po zmniejszeniu u(x) wkłady wynoszą 1 i 4, więc wynik to √17 ≈ **4,12**. Po zmniejszeniu u(z) oba wkłady wynoszą 2, więc wynik to √8 ≈ **2,83**. W modelu lepiej zmniejszyć u(z), choć początkowo było mniejsze.
3. **Nie.** Wspólny wzorzec może powodować kowariancję. Trzeba sprawdzić, czy i jak ją uwzględnić, zanim zastosuje się uproszczony wzór. To rachunek jakości pomiaru, nie interpretacja kliniczna.

**Źródło:** [NIST Technical Note 1297, dodatek A: współczynniki czułości i przenoszenie niepewności](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty).
