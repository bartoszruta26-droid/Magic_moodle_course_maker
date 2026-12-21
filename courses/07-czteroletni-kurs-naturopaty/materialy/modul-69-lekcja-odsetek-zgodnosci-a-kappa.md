# Semestr VI · Moduł 69. Ten sam odsetek zgodności, inna kappa Cohena

**Cel:** policzyć zgodność dwóch osób oznaczających fikcyjne materiały dydaktyczne i sprawdzić, co zmienia częstość używania etykiet.

## Teoria

Dwie osoby przypisują każdej karcie jedną z etykiet A lub B. Zgodność obserwowana to odsetek kart z jednakową etykietą. Kappa Cohena porównuje ją z wartością oczekiwaną w modelu, w którym osoby wybierają etykiety niezależnie, lecz zachowują własne częstości wyborów. Dla dwóch etykiet `P_e = odsetek A u pierwszej × odsetek A u drugiej + odsetek B u pierwszej × odsetek B u drugiej`. Wtedy `kappa = (P_o − P_e)/(1 − P_e)`, jeśli `P_e < 1`. Model odniesienia nie dowodzi, że osoby faktycznie zgadywały. Ani kappa, ani sama zgodność nie sprawdza poprawności etykiet względem wzorca.

## Rozwiązany przykład

W dwóch zestawach po 100 fikcyjnych kart z nagraniami ćwiczeń kolejność komórek to: obie A, pierwsza A/druga B, pierwsza B/druga A, obie B.

- Zestaw 1: **45, 5, 5, 45**. Zgodność to 90%, a każdy wybiera A w 50% kart. `P_e = 0,50`, więc kappa wynosi **0,80**.
- Zestaw 2: **85, 5, 5, 5**. Zgodność także wynosi 90%, lecz każda osoba wybiera A w 90% kart. `P_e = 0,9² + 0,1² = 0,82`, więc kappa wynosi **ok. 0,44**.

## Zadanie samodzielne

Zestaw 3 ma komórki **46, 4, 4, 46**, zestaw 4: **90, 4, 4, 2**. W obu po 100 kart. Oblicz zgodność obserwowaną, `P_e` i kappę. Wyjaśnij, dlaczego samo porównanie odsetków zgodności ukrywa różnicę między zestawami. Co warto podać poza jedną liczbą?

## Odpowiedź i uzasadnienie

Obie zgodności obserwowane to **92%**. W zestawie 3 wybór A ma udział po 50%, więc `P_e = 0,50` i kappa wynosi **0,84**. W zestawie 4 wybór A ma udział po 94%, więc `P_e = 0,94² + 0,06² = 0,8872` i kappa wynosi **ok. 0,29**. Przy dominującej etykiecie duża zgodność jest możliwa nawet w modelu niezależnych wyborów. W raporcie pokaż pełną tabelę, liczebność oraz odsetek zgodności; bez wzorca nie nazywaj jej trafnością.

Źródło: [J. Cohen, A Coefficient of Agreement for Nominal Scales](https://doi.org/10.1177/001316446002000104). Oznaczenia kart są umowne i nie opisują skuteczności ćwiczeń ani stanu zdrowia.
