# 1.3. Jeden punkt zgodności nie oznacza tej samej krzywej usuwania

**Cel:** sprawdzisz, czy z jednej pary „stężenie, tempo usuwania” da się wybrać między dwoma modelami nasycenia. Dane są fikcyjne i nie opisują żadnego konkretnego hormonu.

## Teoria

W modelu R(C) = M × C/(K + C) parametr M oznacza granicę tempa usuwania przy bardzo dużym C, a K jest stężeniem, przy którym R = M/2. Oba parametry mogą się różnić. Jeden punkt zgodności nie wyznacza obu: dwa modele mogą przewidywać ten sam wynik w tym punkcie, a różnić się przy innym stężeniu.

## Rozwiązany przykład

Model A ma M = 10 i K = 2. Model B ma M = 15 i K = 4. Dla C = 2 oba dają R = 5: w A 10 × 2/4, w B 15 × 2/6. Przy C = 8 modele przewidują odpowiednio **8** i **10**. Pierwszy odczyt nie rozróżnia modeli. Drugi punkt mógłby je rozróżnić w tym ćwiczeniu, jeśli odczyt R byłby wystarczająco dokładny i warunki pozostały porównywalne.

## Zadanie

Porównaj modele P (M = 12, K = 3) i Q (M = 18, K = 6). Oblicz R dla C = 3 oraz C = 9. Który z tych punktów pomaga odróżnić modele? Czy z samego wyniku w punkcie zgodności można wskazać granicę M?

## Odpowiedź i uzasadnienie

| Stężenie C | Model P | Model Q |
|---:|---:|---:|
| 3 | 12 × 3/6 = 6 | 18 × 3/9 = 6 |
| 9 | 12 × 9/12 = 9 | 18 × 9/15 = 10,8 |

Punkt C = 9 rozdziela przewidywania o 1,8 jednostki tempa. Wynik przy C = 3 pasuje do obu modeli i dlatego nie rozstrzyga, czy granicą jest 12, czy 18. Zgodność z jednym z tych modeli w dodatkowym punkcie nie dowodzi jeszcze, że opisuje on wszystkie warunki.

Źródło formy równania nasycenia: [Howard, Biochemistry and Molecular Biology Education, 2023](https://doi.org/10.1002/bmb.21689); porównanie jest dydaktyczne.
