# Moduł 47. Stała czasowa a napięcie końcowe

**Cel:** rozpoznać, czy zmieniło się tempo narastania sygnału, jego wartość końcowa, czy obie wielkości.

## Teoria

W idealnym modelu RC opór i pojemność wyznaczają stałą czasową `τ = R × C`. Po czasie równym jednej stałej czasowej napięcie początkowo nie naładowanego kondensatora osiąga około **63% swojej wartości końcowej**. Stała czasowa mówi, jak szybko zbliżamy się do celu, a nie jak wysoka jest wartość końcowa. Przy podwojeniu stałego napięcia źródła i zachowaniu R i C kształt krzywej jako ułamek wartości końcowej się nie zmienia, choć odczyt napięcia jest inny. To wyłącznie model do czytania wykresów.

## Przykład rozwiązany

Krzywe A i B zmierzają do 4 umownych jednostek. A ma `τ = 1 s`, B `τ = 2 s`. Obie osiągają około `0,63 × 4 = 2,52` jednostki po swojej stałej czasowej: A po 1 s, B po 2 s. Różnią się tempem, nie wartością końcową.

## Ćwiczenie samodzielne

Krzywa C ma `τ = 2 s` i wartość końcową 8 jednostek. Krzywa D ma `τ = 4 s` i tę samą wartość końcową 8 jednostek.

1. Porównaj B i C: kiedy każda osiąga około 63% wartości końcowej i jaki wtedy ma odczyt?
2. Porównaj C i D: kiedy osiągają około 63% i czy należy spodziewać się różnych wartości końcowych?
3. Ktoś napisał „po jednej stałej czasowej ładowanie jest zakończone”. Popraw to zdanie.

## Odpowiedź i uzasadnienie

1. Obie osiągają ten sam **ułamek po 2 s**. B ma wtedy około **2,52**, a C **5,04** jednostki.
2. C osiąga ten ułamek po **2 s**, D po **4 s**. Obie zbliżają się do tej samej wartości końcowej 8.
3. Po jednej stałej czasowej sygnał osiąga około 63% wartości końcowej, więc wciąż jest od niej niższy.

Ćwiczenie jest rachunkiem na papierze, nie instrukcją budowy obwodu, ustawiania aparatury ani wykonywania zabiegu.

[Program kursu](../course.md) · [OpenStax, University Physics, §10.5: obwody RC](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits).
