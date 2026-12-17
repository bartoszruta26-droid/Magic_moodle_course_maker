# 1.3. Ujemne sprzężenie zwrotne: dlaczego sygnał nie zmienia się od razu?

**Cel:** rozpiszesz w czasie prosty model sprzężenia zwrotnego i odróżnisz decyzję regulatora od jej późniejszego skutku. To analogia do nauki regulacji hormonalnej, nie model konkretnego hormonu ani interpretacja wyniku pacjenta.

## Teoria

Ujemne sprzężenie zwrotne oznacza, że odpowiedź układu przeciwdziała odchyleniu. Gdy obserwowana wielkość jest za niska, regulator działa w stronę jej podwyższenia. Gdy jest za wysoka, działa w stronę obniżenia. Słowo „ujemne” opisuje kierunek odpowiedzi na odchylenie, a nie ujemny odczyt.

W wyobrażonym układzie wartość docelowa wynosi 5. Na podstawie wartości na początku kroku regulator wysyła polecenie **+1** poniżej 5, **0** przy 5 lub **−1** powyżej 5. W danym kroku działa jednak **polecenie z poprzedniego kroku**. Nowe polecenie zadziała dopiero w następnym. Przed krokiem 0 nie było polecenia, więc przyjmujemy 0.

## Rozwiązany przykład

| Krok | Wartość na początku | Nowe polecenie | Polecenie działające teraz | Wartość na końcu |
| --- | ---: | ---: | ---: | ---: |
| 0 | 3 | +1 | 0 | 3 |
| 1 | 3 | +1 | +1 | 4 |

Po kroku 0 wartość nie rośnie, mimo że regulator wysłał prawidłowe polecenie. W kroku 1 zaczyna działać wcześniejsze +1, dlatego wartość na końcu wynosi 4.

## Zastosuj samodzielnie

Kontynuuj tabelę dla kroków 2–5. W każdym wierszu weź wartość końcową z poprzedniego wiersza jako wartość początkową. Wskaż krok, w którym wartość wzrośnie mimo nowego polecenia 0. Wyjaśnij różnicę między tym, co regulator właśnie polecił, a tym, co układ właśnie wykonał.

## Sprawdź odpowiedź

| Krok | Wartość na początku | Nowe polecenie | Polecenie działające teraz | Wartość na końcu |
| --- | ---: | ---: | ---: | ---: |
| 2 | 4 | +1 | +1 | 5 |
| 3 | 5 | 0 | +1 | 6 |
| 4 | 6 | −1 | 0 | 6 |
| 5 | 6 | −1 | −1 | 5 |

W kroku 3 początkowa wartość wynosi 5, więc regulator nie zleca nowej zmiany. Nadal działa jednak +1 z kroku 2. Przekroczenie wartości docelowej w tym modelu nie oznacza, że regulator działa w niewłaściwą stronę. Najpierw porównaj **chwilę odczytu**, **chwilę polecenia** i **chwilę skutku**. Model nie określa, jak szybko reaguje jakikolwiek rzeczywisty układ hormonalny.
