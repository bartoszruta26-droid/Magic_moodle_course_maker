# Moduł 69. „Oba wyniki” i „co najmniej jeden wynik” to różne reguły

Rok III · Krytyczna ocena dowodów · 12 minut  
[Wróć do programu](../course.md)

**Cel:** sprawdzisz, czy fikcyjny raport spełnia zapisaną z góry regułę, i wyjaśnisz, dlaczego nie wolno po obejrzeniu wyników zmienić „oba” na „jeden dowolny”.

## Teoria

Badanie może mieć dwa współpierwotne punkty końcowe: żeby uznać plan za spełniony, **oba** muszą przejść własny warunek. To inny projekt niż taki, w którym sukces oznacza **co najmniej jeden** spełniony warunek. W drugim przypadku więcej testów daje więcej okazji do przypadkowego pozytywnego wyniku, więc plan musi z góry określić sposób kontroli tego ryzyka. Jednego korzystnego wyniku nie należy ukrywać, ale nie można na jego podstawie ogłosić spełnienia zasady „oba”.

## Przykład rozwiązany

Fikcyjna ocena materiału o relaksacji ma dwie miary edukacyjne: poprawność objaśnienia pojęcia oraz poprawność zastosowania go w scenariuszu. Plan wymaga, aby dla **każdej** wartość p była nie większa niż 0,05, a kierunek różnicy korzystny. Raport pokazuje p = 0,02 i p = 0,08, obie różnice w korzystnym kierunku. Pierwszy warunek przeszedł, drugi nie. **Reguła „oba” nie została spełniona**. Nie wiemy z tego, czy efekt dla drugiej miary wynosi zero.

## Zrób samodzielnie

W drugim fikcyjnym projekcie obie różnice też mają korzystny kierunek. Niezależnie rozważ dwa plany, jak gdyby każdy był zapisany **przed badaniem**:

- **Plan A:** oba punkty muszą przejść próg p ≤ 0,05.
- **Plan B:** wystarczy dowolny punkt, lecz z góry ustalono poprawkę Bonferroniego: próg 0,05 ÷ 2 = 0,025 dla każdego punktu.

| Wariant raportu | Poprawność objaśnienia | Zastosowanie w scenariuszu |
|---|---:|---:|
| I | p = 0,020 | p = 0,080 |
| II | p = 0,030 | p = 0,040 |

1. Dla każdej pary oceń Plan A i Plan B.
2. Jeśli w protokole widnieje Plan A, a zebrano wyniki I, czy autor może ogłosić sukces według Planu B? Jak uczciwie opisać wynik?

**Odpowiedź:** I: Plan A nieprzejściowy (drugi punkt nie spełnia warunku), Plan B spełniony (0,020 ≤ 0,025). II: Plan A spełniony (oba p ≤ 0,05), Plan B nieprzejściowy (żaden p nie jest ≤ 0,025). W pytaniu 2 zaplanowane kryterium nie zostało spełnione; można podać oba wyniki i zaznaczyć, że ewentualna inna analiza jest dodatkowa, nie potwierdza pierwotnego celu. Wartości p nie mówią tu, czy różnice mają znaczenie praktyczne.

To ćwiczenie z metodologii, nie dowód skuteczności relaksacji. Źródło: [FDA, Multiple Endpoints in Clinical Trials, sekcje III.C i IV.A](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials).
