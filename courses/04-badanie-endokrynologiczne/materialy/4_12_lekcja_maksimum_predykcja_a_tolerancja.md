# 4.12 · To samo maksimum, dwa różne pytania

**Cel:** rozróżnij prognozę dla jednego nowego odczytu od oceny, jak dużą część populacji obejmuje granica.

## Teoria

Niech (M) oznacza największy spośród (n) niezależnych odczytów z tej samej populacji o rozkładzie ciągłym. Przy tych założeniach:

- **Predykcja:** czy jeden kolejny niezależny odczyt będzie nie większy od (M)? Spośród (n+1) pozycji w szeregu tylko ostatnia oznacza przekroczenie. Przy powtarzaniu całej procedury trafność wynosi (n/(n+1)).
- **Tolerancja:** czy pod (M) znajduje się co najmniej część (p) całej populacji? Żeby granica nie objęła tego udziału, wszystkie (n) odczytów muszą wypaść poniżej kwantyla (p). Ufność procedury wynosi więc (1-p^n).

Pierwszy odsetek dotyczy powtórzeń losowania **serii i kolejnego odczytu**. Nie jest wyliczoną szansą dla następnego odczytu po ustaleniu konkretnego (M). Drugi mówi, jak często granica z nowej serii obejmuje zadany udział populacji.

## Rozwiązany przykład

W fikcyjnej kontroli laboratoryjnej zebrano (n=9) niezależnych wartości testowych. Najwyższa wyniosła 18 jednostek umownych.

- Dla jednego przyszłego odczytu reguła używająca maksimum serii ma trafność (9/10=90%).
- Dla pokrycia co najmniej 90% populacji ufność tej samej reguły to (1-0{,}9^9≈61{,}26%).

Granica liczbowa w obydwu opisach to 18, ale zdanie „z ufnością 90% obejmuje 90% populacji” nie wynika z tej próby.

## Samodzielna praktyka

Inna fikcyjna seria ma 19 niezależnych odczytów i też maksimum 18. Oblicz trafność predykcji jednego kolejnego wyniku i ufność pokrycia co najmniej 90% populacji. Który wynik osiąga próg 95%? Czy można użyć tej samej reguły po zmianie warunków pomiaru, jeśli nie wiadomo, czy rozkład pozostał ten sam?

### Odpowiedź i uzasadnienie

Predykcja ma trafność (19/20=95%). Ufność pokrycia 90% populacji wynosi (1-0{,}9^{19}≈86{,}49%), więc progu 95% nie osiąga. Tylko odpowiedź na pierwsze pytanie spełnia próg. Po zmianie warunków nie przenosimy automatycznie tych odsetków: model zakłada, że dawny i nowy odczyt mają ten sam rozkład.

Źródła metody: [US EPA, Statistical Training Course, nieparametryczna granica predykcji](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=10000RIL.TXT) oraz [California Water Boards, §10.1, jednostronna granica tolerancji](https://water.waterboards.ca.gov/water_issues/programs/tmdl/docs/303d_policydocs/273.pdf). Przykłady nie dotyczą pacjentów i nie wyznaczają zakresu referencyjnego, kryterium klinicznego ani reguły akceptacji wyniku.
