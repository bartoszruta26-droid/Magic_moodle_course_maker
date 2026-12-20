# 4.1. Lekcja: średnia reszt a ich układ

**Cel:** policzyć reszty modelu kalibracyjnego i pokazać, dlaczego średnia bliska zeru nie wystarcza do zweryfikowania dopasowania.

## Teoria

Reszta to różnica **odczyt minus wartość przewidziana**. Dodatnia oznacza odczyt wyższy od przewidywania, ujemna niższy. Przy liczeniu średniej znaki mogą się znieść. Dlatego warto rozpatrywać także układ reszt w kolejności poziomów odniesienia. Gdy na obu krańcach są dodatnie, a w środku ujemne, prosty model może pomijać krzywiznę. Taki wzorzec skłania do przeglądu dopasowania; nie wystarcza sam do wyboru innego modelu.

## Przykład rozwiązany

Model przewiduje 10, 20 i 30 jednostek sygnału, a fikcyjny zapis ma 12, 16 i 32. Reszty to **+2, −4, +2**; ich średnia jest zerowa. Model mimo to niedoszacowuje obu krańców i przeszacowuje środek. Nie można opisać tych trzech wartości jako „brak rozbieżności”.

## Ćwiczenie samodzielne

Poziomy przedstawiono w kolejności rosnącej. Dane są bez jednostek klinicznych.

| Poziom | Przewidywanie | Odczyt A | Odczyt B |
| --- | ---: | ---: | ---: |
| 1 | 10 | 12 | 11 |
| 2 | 20 | 19 | 18 |
| 3 | 30 | 28 | 32 |
| 4 | 40 | 39 | 38 |
| 5 | 50 | 52 | 51 |

1. Policz reszty dla A i B, średnią reszt oraz średnią ich wartości bezwzględnych.
2. Który zestaw ma dwa dodatnie krańce i trzy ujemne reszty w środku? Czy obliczone średnie same pozwalają to ustalić?
3. Czy z braku takiego układu w drugim zestawie wynika, że metoda została zwalidowana?

## Odpowiedź i uzasadnienie

1. **A: +2, −1, −2, −1, +2**. **B: +1, −2, +2, −2, +1**. W obu średnia reszt wynosi **0**, a średnia ich wartości bezwzględnych **8/5 = 1,6**.
2. To zestaw **A**. Średnie są identyczne i pomijają kolejność. Dopiero zapis reszt względem poziomu pokazuje różnicę.
3. Nie. Drugi zestaw nie ma opisanego wzorca, lecz te odczyty same nie sprawdzają wszystkich warunków przydatności metody i nie dowodzą, że reszty są losowe.

Ćwiczenie nie dotyczy rzeczywistych oznaczeń ani kwalifikacji metody do zastosowania klinicznego.

[Program kursu](../course.md) · [Eurachem, The Fitness for Purpose of Analytical Methods, wyd. 3: kalibracja i zakres roboczy](https://eurachem.org/index.php/publications/guides/mv).
