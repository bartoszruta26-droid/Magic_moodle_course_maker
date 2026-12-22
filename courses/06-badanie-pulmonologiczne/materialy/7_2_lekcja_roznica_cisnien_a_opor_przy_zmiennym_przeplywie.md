# 7.2. Ta sama różnica ciśnień nie oznacza takiego samego oporu przy innym przepływie

**Cel:** rozdzielisz różnicę ciśnień związaną z przepływem od oporu w prostym, fikcyjnym modelu.

## Teoria

W uproszczonym modelu z liniowym oporem część różnicy ciśnień potrzebna do pokonania oporu jest iloczynem oporu i przepływu. Dwa układy mogą więc mieć taką samą różnicę ciśnień, choć przepływ i opór są różne. W tej lekcji symulator **podaje** część oporową oddzielnie. Nie próbujemy wyznaczać jej z odczytów urządzenia klinicznego bez dodatkowych założeń.

Źródło metodologiczne: [Bates i wsp., analiza modelu mechaniki oddechowej przy stałym przepływie](https://pubmed.ncbi.nlm.nih.gov/4008404/). Wartości poniżej są wymyślone do ćwiczenia, nie są ustawieniami aparatu ani progami klinicznymi.

## Rozwiązany przykład

W układzie A symulator podaje różnicę oporową 6 cm H₂O przy przepływie 0,5 l/s. Iloraz wynosi 12 cm H₂O·s/l. W układzie B różnica jest również 6 cm H₂O, ale przepływ to 1,0 l/s. Opór modelowy wynosi 6 cm H₂O·s/l. Taka sama różnica ciśnień daje inny opór, ponieważ zmienił się mianownik.

## Zadanie samodzielne

| Fikcyjna karta | Część oporowa różnicy ciśnień | Przepływ |
|---|---:|---:|
| C | 4 cm H₂O | 0,4 l/s |
| D | 5 cm H₂O | 0,5 l/s |
| E | 5 cm H₂O | brak danych |

Oblicz opór tam, gdzie można. Wyjaśnij, czy większa różnica w D dowodzi większego oporu niż C, oraz czy można przenieść wynik D do E.

## Odpowiedź i uzasadnienie

C: 4/0,4 = 10 cm H₂O·s/l. D: 5/0,5 = 10 cm H₂O·s/l. W D rosną licznik i mianownik, więc opór pozostaje taki sam. Dla E brakuje przepływu; równa różnica ciśnień nie uzasadnia przeniesienia oporu z D. To obliczenia na modelu, a nie pomiar osoby, ocena przyczyny ani zalecenie.
