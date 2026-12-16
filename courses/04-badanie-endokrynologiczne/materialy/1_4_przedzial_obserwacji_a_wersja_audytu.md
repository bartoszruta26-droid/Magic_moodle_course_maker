# Moduł 1.4 — Przedział obserwacji może pasować do dwóch wersji

**Ćwiczenie o odczycie danych w modelu dydaktycznym.** Wszystkie wartości są fikcyjne. Nie oznaczają przedziałów referencyjnych, zakresów pomiaru laboratoryjnego ani decyzji klinicznych.

W rejestrze symulacji oś czasu ma punkt odniesienia 0. Różnicę zapisano w całych sekundach. Wersja A audytu dopuszcza **−4, −3, −2, −1 s**, a wersja B dopuszcza **−3, −2, −1, 0 s**. Zakładamy, że prawidłowa jest jedna z tych wersji. Niezależny odczyt tego samego zdarzenia wskazuje przedział, z końcami włączonymi.

## Pytanie

Dla każdego przedziału wypisz dopuszczalne wartości w A i B. Następnie ustal, czy odczyt wybiera wersję, pozwala ustalić kolejność, czy ujawnia sprzeczność z założeniami.

## Klucz

| Odczyt | Możliwości w A | Możliwości w B | Wniosek |
|---|---|---|---|
| Od −4 do −3 s | −4, −3 | −3 | Obie wersje możliwe. Zdarzenie było wcześniej niż punkt odniesienia. |
| Od −5 do −4 s | −4 | brak | W tym modelu tylko A, a po połączeniu danych różnica wynosi −4 s. |
| Od 0 do +1 s | brak | 0 | W tym modelu tylko B, a po połączeniu danych różnica wynosi 0 s. |
| Od +1 do +2 s | brak | brak | Żadna wersja nie jest spójna z odczytem. Trzeba sprawdzić, czy porównywane wpisy i założenia są zgodne. |

**Ocena odpowiedzi:** użyj przecięcia dla każdej wersji oddzielnie. W pierwszym wierszu fakt, że −4 pasuje tylko do A, nie rozstrzyga wersji, bo odczyt dopuszcza też −3. W ostatnim wierszu nie wybieraj wersji „bliższej” obserwacji.

Zobacz też: [Wykluczenie równości nie musi rozstrzygać wersji audytu](1_4_dowod_nierownosci_a_wersja_audytu.md).
