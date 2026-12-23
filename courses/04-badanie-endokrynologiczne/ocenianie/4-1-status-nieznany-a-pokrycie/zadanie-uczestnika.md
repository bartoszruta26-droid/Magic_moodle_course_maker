# 4.1. Zadanie: liczba wierszy a liczba potwierdzonych odczytów

**Cel:** odróżnij status nieznany od anulowanego oraz przedstaw średnią wyłącznie określonego zbioru.

## Teoria i przykład
W FHIR R4B status unknown oznacza, że system źródłowy nie potrafi ustalić obowiązującego statusu obserwacji. Nie jest to równoznaczne z cancelled ani z final. W tym zadaniu przyjęto jawną, wyłącznie dydaktyczną regułę: obliczamy średnią z potwierdzonych final; inne stany opisujemy osobno. Przykład: final 6, final 10, unknown 20. Średnia final 8, pokrycie 2/3. Gdy sprawdzony status trzeciego wiersza okaże się final, średnia wszystkich final wyniesie 12.

## Zadanie (8 pkt)
| Karta | Status | Odczyt j.u. |
|---|---|---:|
| A | final | 6 |
| B | final | 12 |
| C | unknown | 21 |
| D | cancelled | — |
| E | final | 9 |

1. Podaj liczbę wszystkich kart i liczbę final, średnią final oraz udział final.
2. Wyjaśnij różnicę unknown i cancelled. Dlaczego nie wolno wstawić 0 do D lub C?
3. Oblicz nową średnią i udział final, jeśli niezależna weryfikacja potwierdzi status C jako final.
4. Co podasz w raporcie, jeżeli statusu C nie da się ustalić?

To fikcyjne wartości, nie wyniki badań ani reguła kliniczna.
