# Moduł 34 · Równanie pomiaru to jeszcze nie gotowy wynik

**Cel:** rozpoznasz, jakich danych potrzeba, aby z modelu pomiaru obliczyć badaną wielkość.

## Teoria

Model pomiaru zapisuje związek między wielkościami. Funkcja pomiaru pozwala obliczyć wynik z posiadanych wartości wejściowych. Samo równanie nie zapewnia jeszcze wyniku: jeśli dwie potrzebne wielkości są nieznane, pojedynczy odczyt może pasować do wielu rozwiązań. Trzeba ustalić brakującą daną, wykonać niezależny pomiar albo jasno opisać założenie.

## Rozwiązany przykład

W papierowym modelu ważymy jedno naczynie z umownym materiałem. Przyjmujemy, że nie zmienia się masa naczynia, a materiał w obu pomiarach ma tę samą gęstość. Model to `m = m₀ + ρV`, gdzie `m` oznacza masę łączną, `m₀` masę pustego naczynia, `ρ` gęstość, a `V` objętość.

Gdy dla 20 mL otrzymamy 54 g, a dla 30 mL 66 g, odejmujemy równania: różnica 12 g wynika z różnicy 10 mL. Funkcja dla tego zestawu odczytów to `ρ = (m₂ − m₁)/(V₂ − V₁)`, czyli 1,2 g/mL. Pierwsza para pozwala wtedy obliczyć masę naczynia: 54 − 1,2 × 20 = 30 g. Gdyby pozostał tylko pierwszy odczyt, pasowałyby do niego np. masa naczynia 30 g i gęstość 1,2 g/mL lub masa 34 g i gęstość 1 g/mL.

## Zadanie

Karta szkoleniowa podaje 47 g dla 10 mL oraz 62 g dla 25 mL w tym samym naczyniu.

1. Oblicz gęstość i masę pustego naczynia.
2. Ile powinien wskazać model przy 30 mL?
3. Czy można użyć tej samej funkcji, jeśli drugi odczyt pochodzi z innego naczynia o nieznanej masie? Jeśli nie, czego brakuje?

## Odpowiedź i uzasadnienie

1. (62 − 47) / (25 − 10) = 1 g/mL. Masa pustego naczynia: 47 − 1 × 10 = 37 g.
2. 37 + 1 × 30 = 67 g.
3. Nie w tej postaci. Odejmowanie usuwa tylko tę samą masę naczynia. Przy różnych naczyniach trzeba znać różnicę ich mas albo zważyć puste naczynia, żeby odjąć właściwą masę od każdego odczytu. Gdyby obie objętości były jednakowe, dzielenie przez ich różnicę także byłoby niemożliwe.

Źródła pojęć: [JCGM VIM 2.48, model pomiaru](https://jcgm.bipm.org/vim/en/2.48.html) oraz [2.49, funkcja pomiaru](https://jcgm.bipm.org/vim/en/2.49.html). Wszystkie liczby są fikcyjne; model nie stanowi procedury laboratoryjnej ani oceny klinicznej.
