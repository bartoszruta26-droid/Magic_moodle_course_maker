# 4.1 · Granica specyfikacji a granica akceptacji wyniku

**Cel:** w papierowej próbie kontroli odróżnisz granicę dopuszczalnej wartości od warunku, przy którym zapis wspiera stwierdzenie zgodności.

## Teoria

Granica specyfikacji mówi, jakie wartości są dopuszczalne. Granica akceptacji należy do reguły decyzji: określa, przy jakim odczycie uznamy zgodność, biorąc pod uwagę niepewność. Nie istnieje jedna reguła odpowiednia dla każdego celu. W tym ćwiczeniu wybieramy z góry zasadę: zgodność, gdy **cały** pokazany przedział leży w dopuszczalnym zakresie; niezgodność, gdy cały leży poza nim; w pozostałych przypadkach wynik nierozstrzygający. To umowna reguła tego zadania, nie próg badań medycznych.

## Rozwiązany przykład

Dopuszczalne są wartości **do 50 j.u. włącznie**. Każdy odczyt ma w tej symulacji przedział od `x − 2` do `x + 2`. Największy odczyt pozwalający potwierdzić zgodność to **48 j.u.**, bo 48 + 2 = 50. Odczyt 49 nadal leży poniżej liczby 50, ale przedział 47–51 przekracza granicę. Wynik jest nierozstrzygający, nie automatycznie niezgodny.

## Zadanie

W nowej karcie górna granica specyfikacji to **80 j.u. włącznie**, a przedział ma postać `x ± 3 j.u.`. Wyznacz najwyższy odczyt pozwalający stwierdzić zgodność i oceń trzy odczyty: **77, 83 oraz 84 j.u.** W którym przypadku dolny koniec przedziału jest dokładnie równy granicy?

## Odpowiedź i uzasadnienie

Najwyższy odczyt do jednoznacznej akceptacji w tym modelu to **77 j.u.**.
- **77:** przedział 74–80, zgodność (80 jest dozwolone).
- **83:** przedział 80–86, nierozstrzygający (tylko dolny koniec jest jeszcze dozwolony).
- **84:** przedział 81–87, niezgodność według reguły ćwiczenia (cały przedział jest powyżej granicy).

Zwróć uwagę, że nie zmieniła się granica specyfikacji 80. Zmieniło się to, jak dużo dowodu wymagamy od odczytu. Źródło pojęć: [ILAC G8:09/2019, wytyczne dotyczące reguł decyzji i deklaracji zgodności](https://ilac.org/publications-and-resources/ilac-guidance-series/).
