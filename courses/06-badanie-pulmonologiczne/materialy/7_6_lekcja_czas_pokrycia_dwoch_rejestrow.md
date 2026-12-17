# 7.6. Dwa rejestry: kiedy minuty liczymy tylko raz?

**Cel:** na wspólnej osi czasu obliczysz, przez ile minut działało przynajmniej jedno źródło, ile minut obejmowały oba i ile minut nie obejmowało żadne. To ćwiczenie o kompletności fikcyjnych danych, nie o interpretacji rzeczywistego badania snu.

## Teoria

Suma długości okien z dwóch urządzeń nie zawsze jest długością obserwacji. Jeśli okna się nakładają, ten sam czas wchodzi do sumy dwukrotnie. Gdy pytanie dotyczy pokrycia przez **co najmniej jedno źródło**, odejmij część wspólną. Gdy interesuje Cię możliwość porównania obu źródeł, wybierz wyłącznie ich część wspólną. Pokrycie mówi, kiedy rejestr działał; nie oznacza, że w tym czasie ktoś spał ani że sygnał był dobrej jakości.

## Rozwiązany przykład

Planowane okno trwa od 00:00 do 00:30. Rejestr A obejmuje 00:00–00:20, B obejmuje 00:10–00:25. Ich długości to 20 i 15 minut, a część wspólna to 10 minut. Co najmniej jedno źródło obejmuje 20 + 15 − 10 = **25 minut**. Na odcinku 00:25–00:30 nie ma żadnego z tych zapisów. Zapis „35 minut obserwacji” liczyłby wspólne minuty dwa razy.

## Praktyka

Narysuj jedną oś od 01:00 do 02:00. Zaznacz różnymi kolorami poniższe fikcyjne okna. Minutę graniczną potraktuj jako początek kolejnego odcinka; punkt końcowy sam nie dodaje minuty.

| Źródło | Okna zapisu |
| --- | --- |
| A | 01:05–01:25 oraz 01:35–01:50 |
| B | 01:20–01:40 |

1. Oblicz długość zapisu A, długość zapisu B i czas ich wspólnego pokrycia.
2. Ile minut obejmuje przynajmniej jeden rejestr? Ile minut nie obejmuje żaden?
3. Czy o przerwie w rejestrze A między 01:25 a 01:35 można powiedzieć, że w ogóle nie było danych? Czy brak zapisu po 01:50 oznacza, że nie zdarzyło się nic do opisania?

## Sprawdź odpowiedź

- A: 20 + 15 = 35 minut. B: 20 minut.
- Oba urządzenia: 01:20–01:25 i 01:35–01:40, razem 10 minut.
- Przynajmniej jedno urządzenie: 35 + 20 − 10 = 45 minut. Żadne: 60 − 45 = 15 minut (01:00–01:05 oraz 01:50–02:00).
- W przerwie A zapis ma B. Po 01:50 nie ma odczytu z tych dwóch źródeł. Nie wiemy, co wtedy się działo; brak zapisu nie jest dowodem braku zdarzenia.

Jeśli raportujesz wynik, nazwij dokładnie licznik: „45 minut pokrycia przynajmniej jednym rejestrem”, a nie „45 minut snu” ani „45 minut zgodnego zapisu dwóch źródeł”.
