# 4.12. Ile wyników potrzeba, by maksimum było górną granicą tolerancji?

**Cel:** sprawdzisz, czy maksimum fikcyjnej serii pozwala użyć zadanego pokrycia i poziomu ufności, zamiast uznać sam najwyższy wynik za pewną granicę.

## Teoria

W tym modelu mamy *n* niezależnych losowań z tej samej ciągłej populacji. Maksimum z próby oznaczmy *M*. Jeżeli szukamy górnej granicy obejmującej co najmniej udział *p* populacji, maksimum musi dojść co najmniej do kwantyla *p*. Szansa, że wszystkie losowania znajdą się poniżej tego kwantyla, to *p* do potęgi *n*. Stąd poziom ufności tej procedury wynosi **1 − pⁿ**. Poziom pokrycia populacji i poziom ufności procedury to różne liczby. [California Water Boards: jednostronne nieparametryczne granice tolerancji, rozdz. 10.1](https://water.waterboards.ca.gov/water_issues/programs/tmdl/docs/303d_policydocs/273.pdf#page=1).

## Przykład rozwiązany

W fikcyjnym modelu chcemy, aby maksimum wyznaczało górną granicę obejmującą co najmniej 80% populacji z ufnością co najmniej 95%. Przy 13 losowaniach mamy **1 − 0,8¹³ ≈ 94,50%**; przy 14 mamy **1 − 0,8¹⁴ ≈ 95,60%**. Pierwszą liczebnością spełniającą cel jest 14, bo poziom ufności rośnie wraz z liczbą niezależnych losowań. To obliczenie projektu, nie gwarancja dotycząca każdej wykonanej próby.

## Ćwiczenie samodzielne

Dla innej symulacji celem jest pokrycie co najmniej 90% przy poziomie ufności co najmniej 90%. W serii A mamy 21 niezależnych wyników, w serii B 22. Obie mają takie samo zaobserwowane maksimum: 46 jednostek umownych.

1. Oblicz poziom ufności dla A i B i wskaż, która liczebność spełnia cel.
2. Czy można powtórzyć odczyt tego samego wyniku z A i policzyć go jako 22. niezależne losowanie?
3. Czy spełnienie celu w B dowodzi, że w populacji nie ma wyniku przekraczającego 46?

## Odpowiedź i uzasadnienie

1. **A: około 89,06%; B: około 90,15%.** Cel osiąga B; A go nie osiąga mimo takiego samego maksimum.
2. **Nie.** Skopiowanie odczytu nie spełnia założenia o dodatkowym niezależnym losowaniu.
3. **Nie.** To jednostronna granica zaprojektowana dla określonej części populacji, nie jej największa możliwa wartość ani pewność dotycząca wykonanej próby. Nie stosujemy tego rachunku automatycznie do powtórzeń, zaokrąglonych rozkładów dyskretnych albo innych celów pokrycia.

Wyłącznie model dydaktyczny kontroli pomiarów, bez wartości referencyjnych, diagnozy i procedur laboratoryjnych. [Program kursu](../course.md).
