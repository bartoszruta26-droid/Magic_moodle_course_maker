# 4.12 · Jedna flaga a cały panel wyników

**Cel:** obliczysz w modelu szansę co najmniej jednej flagi poza zakresem i wyjaśnisz, dlaczego nie jest to szansa choroby.

## Teoria

Zakres referencyjny jest wyznaczany dla określonych warunków i grupy odniesienia ([CLSI EP28](https://clsi.org/shop/standards/ep28/)). W ćwiczeniu używamy wyłącznie losowych kart: w każdym wierszu 95% kart ma wartość „w zakresie”, a 5% „poza zakresem”. „Co najmniej jedna flaga” jest dopełnieniem „wszystkie w zakresie”. **Jeżeli wiersze są niezależne**, mnożymy ich prawdopodobieństwa „w zakresie” ([OpenStax, §3.3](https://openstax.org/books/introductory-statistics/pages/3-3-two-basic-rules-of-probability)). Nie zakładamy takiej niezależności dla rzeczywistych badań.

## Przykład rozwiązany

Dla dwóch niezależnych wierszy prawdopodobieństwo, że oba będą w zakresie, wynosi 0,95 × 0,95 = 0,9025. Szansa co najmniej jednej flagi wynosi 1 − 0,9025 = **9,75%**. To nie jest prosta suma 5% + 5%: ta suma liczy karty z dwiema flagami dwa razy.

## Samodzielna praktyka

Panel A ma trzy niezależnie losowane wiersze. W panelu B drugi i trzeci wiersz są dokładną kopią pierwszego. W obu panelach każdy wiersz osobno ma szansę flagi 5%.

1. Oblicz szansę co najmniej jednej flagi w panelu A.
2. Oblicz ją w panelu B. Napisz, dlaczego użycie tego samego wzoru co w A byłoby w nim błędem.
3. Czy stwierdzenie „co najmniej jeden wynik poza zakresem” wystarcza do określenia prawdopodobieństwa choroby w realnym raporcie?

## Odpowiedź i uzasadnienie

1. **14,2625%**, czyli 1 − 0,95³. Liczymy brak wszystkich flag i bierzemy jego dopełnienie.
2. **5%**. Albo wszystkie trzy wiersze kopiują flagę, albo żaden jej nie ma. Są zależne, mimo że każdy z osobna ma 5% szansy.
3. **Nie.** Nie znamy m.in. warunków pomiaru, zależności badań ani związku konkretnej flagi ze stanem zdrowia. W modelu liczymy częstość flag w sztucznym panelu, nie prawdopodobieństwo rozpoznania ani fałszywie dodatniej diagnozy u osoby.

W ćwiczeniu nie ma rzeczywistych wyników, progów decyzyjnych ani wskazań do wykonywania badań.
