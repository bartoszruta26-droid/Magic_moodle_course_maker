# Moduł 5.11. Klucz: badanie obrazowe, pomiar i wniosek

## Odpowiedź

1. `study`: jeden odsyłacz do `ImagingStudy/zestaw-b`, choć zasób opisuje dwie serie. `result`: dwa odsyłacze, do `Observation/szerokosc-b` i `Observation/wysokosc-b`. Zdanie jest wartością `conclusion`.
2. Brakuje strukturalnych odsyłaczy w drugim eksporcie. To nie jest ani wartość 0 mm, ani dowód niewykonania pomiaru. Tekst wniosku mówi o dwóch wymiarach, ale nie potwierdza ich liczb.
3. Przykład: „W eksporcie brak odsyłaczy do dwóch obserwacji; sprawdź wersję źródłowego raportu i zgodność identyfikatorów pomiarów, nie zmieniając treści wniosku”.

## Kryteria (8 punktów)

| Kryterium | Punkty |
| --- | ---: |
| `ImagingStudy` do `study`, a liczba odsyłaczy to jeden | 1 + 1 |
| Oba `Observation` do `result`, a liczba odsyłaczy to dwa | 1 + 1 |
| Tekst w `conclusion` | 1 |
| Brak `result` nie dowodzi niewykonania ani wartości zero | 1 + 1 |
| Zdanie wskazuje brak i możliwe sprawdzenie źródła | 1 |

Nie wymagaj zapisu JSON. Jeżeli ktoś policzy serie jako osobne odsyłacze, poproś o rozdzielenie liczby elementów w zasobie źródłowym od liczby referencji w raporcie.
