# Moduł 70. Średnia ze znakiem a RMS: kiedy zero nie znaczy braku sygnału

**Cel:** obliczysz dwie miary dla krótkiego zapisu i wskażesz, na które pytanie każda z nich odpowiada.

## Teoria

Wyobraź sobie czujnik modelu sprężyny: po jednej stronie umownego zera pokazuje wartości dodatnie, po drugiej ujemne. Przy równych odstępach między próbkami średnia arytmetyczna mówi o przeciętnym położeniu względem zera. Wartości o przeciwnych znakach mogą się w niej znosić.

RMS to pierwiastek ze średniej kwadratów próbek. Kwadraty dodatniej i ujemnej wartości tej samej wielkości są równe, więc w RMS znaki się nie znoszą. Wynik ma tę samą jednostkę co próbki. RMS nie mówi jednak, po której stronie zera znajdował się sygnał ani czy się zmieniał: także stały zapis różny od zera ma niezerowy RMS.

## Rozwiązany przykład

Z kart papierowego symulatora odczytano kolejno −2, +2, −2, +2 jednostki. Średnia to (−2 + 2 − 2 + 2) / 4 = 0. Po podniesieniu do kwadratu każda próbka daje 4; RMS = √(16/4) = 2 jednostki. Równa zeru średnia nie oznacza zatem, że wszystkie próbki były zerowe.

## Ćwiczenie samodzielne

Dla każdego zapisu oblicz średnią i RMS. Potem zdecyduj, które dwa zapisy mają ten sam RMS, choć w jednym wartości się zmieniają, a w drugim nie. Który zapis ma zerową średnią mimo niezerowych wskazań?

| Zapis | Cztery próbki w umownych jednostkach |
| --- | --- |
| A | −3, 0, 0, +3 |
| B | +2, +2, +2, +2 |
| C | −2, +2, −2, +2 |

## Odpowiedź i uzasadnienie

- A: średnia 0; RMS = √(18/4) = √4,5 ≈ 2,12. Dwa zera nie znoszą wkładu pozostałych próbek.
- B: średnia +2; RMS 2. Sygnał w czterech próbkach jest stały.
- C: średnia 0; RMS 2. Sygnał zmienia znak. B i C mają ten sam RMS mimo innego przebiegu, a A i C mają średnią zerową mimo niezerowych wskazań.

W notatce zapisz, której miary użyto i wobec jakiego zera. To ćwiczenie rachunkowe z fikcyjnym czujnikiem, nie interpretacja zapisu osoby ani dobór ustawień biofeedbacku.

Źródło pojęcia: [OpenStax, College Physics, 20.5: Alternating Current versus Direct Current](https://openstax.org/books/college-physics/pages/20-5-alternating-current-versus-direct-current).
