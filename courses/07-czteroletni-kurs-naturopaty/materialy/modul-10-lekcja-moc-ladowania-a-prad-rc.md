# Moduł 10. Kiedy kondensator najszybciej gromadzi energię?

**Cel:** w idealnym modelu RC wskażesz chwilę największej mocy ładowania i odróżnisz ją od największego prądu. To ćwiczenie rachunkowe, bez budowania obwodu lub pomiarów na człowieku.

## Teoria

Początkowo rozładowany kondensator C ładuje się ze stałego źródła U przez opornik R. Napięcie kondensatora V rośnie od zera do U, a prąd I = (U − V)/R maleje od U/R do zera. Moc P dostarczana do kondensatora to tempo zwiększania jego energii: P = V × I. Na początku prąd jest największy, ale V = 0, więc moc kondensatora jest zerowa. Pod koniec prąd dąży do zera, więc moc znów dąży do zera.

Można to policzyć bez pochodnych: P = V(U − V)/R = [U²/4 − (V − U/2)²]/R. Moc jest największa, gdy od odejmowanej wartości zostaje zero, czyli dla V = U/2. Jest to po czasie RC × ln 2. To **połowa napięcia**, nie połowa energii: energia kondensatora C × V²/2 wynosi wtedy jedną czwartą końcowej. Moc wydzielana w oporniku to inne wyrażenie: Pᵣ = I²R.

## Rozwiązany przykład

U = 8 V, R = 4 kΩ i C = 500 µF. W chwili rozpoczęcia I = 2 mA, P kondensatora = 0, a Pᵣ = 16 mW. Największa moc kondensatora występuje po około 1,39 s (RC = 2 s), gdy V = 4 V i I = 1 mA. Wynosi 4 mW. W tej samej chwili opornik wydziela 4 mW, a źródło dostarcza 8 mW.

## Zadanie do samodzielnego wykonania

Dla U = 12 V, R = 6 kΩ i C = 500 µF oblicz prąd i moc kondensatora przy V = 3 V, 6 V oraz 9 V. Po jakim czasie moc osiąga maksimum? Dlaczego wyniki dla 3 V i 9 V są takie same mimo różnych prądów?

## Odpowiedź i uzasadnienie

| V | I | Moc kondensatora |
|---:|---:|---:|
| 3 V | 1,5 mA | 4,5 mW |
| 6 V | 1 mA | 6 mW |
| 9 V | 0,5 mA | 4,5 mW |

Największa moc przypada przy V = 6 V po około 2,08 s (RC = 3 s). Dla 3 V i 9 V czynniki V i (U − V) zamieniają się miejscami, a ich iloczyn pozostaje taki sam. Moc w danej chwili nie mówi, że zgromadzona w tym momencie energia jest taka sama.

Źródło: [OpenStax, University Physics, §10.5 RC Circuits](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits); zależność mocy wyprowadzono powyżej.
