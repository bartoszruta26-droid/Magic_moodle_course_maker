# Moduł 49. Zwrot wymiany promieniowania może zależeć od tego, którą ścianę „widzi” płytka

**Cel:** obliczyć znak i wartość strumienia promieniowania netto małej czarnej płytki otoczonej dwiema czarnymi powierzchniami.

## Teoria

Temperatura powierzchni czarnej wyznacza jej emisję: **σT⁴** na jednostkę pola, z temperaturą w kelwinach. Płytka jednocześnie otrzymuje promieniowanie. W zamkniętym modelu z dwiema powierzchniami udział gorącej ściany opisuje współczynnik widoku **F**, a zimnej **1 − F**. To udziały bezpośredniej wymiany radiacyjnej określone przez geometrię, nie udział pola ściany w całkowitym polu pomieszczenia. Gdy płytka i obie ściany są idealnie czarne, strumień netto wypływający z płytki wynosi:

**q = σ·(Tₚ⁴ − F·Tg⁴ − (1 − F)·Tz⁴)**.

Dodatni wynik oznacza utratę energii przez płytkę, ujemny jej zysk netto w tej wymianie. To uproszczony model samego promieniowania; pomijamy konwekcję i przewodzenie.

## Rozwiązany przykład

Płytka ma 310 K; ściana gorąca 330 K, zimna 290 K. Przyjmij σ = 5,670374419 × 10⁻⁸ W/(m²·K⁴). Po podstawieniu **F = 0,25** otrzymujemy **+54,76 W/m²**, a dla **F = 0,75** otrzymujemy **−80,94 W/m²**. Wszystkie trzy temperatury pozostają takie same. Zmienia się dopływ, bo gorąca ściana ma inny udział w tym, co płytka „widzi”.

## Zadanie samodzielne

Płytka ma 300 K; ściany 320 K i 280 K. W ustawieniu A płytka ma F = 0,20 do gorącej ściany, a w B F = 0,80.

1. Oblicz udział zimnej ściany i q w obu ustawieniach.
2. W którym ustawieniu płytka **traci**, a w którym **zyskuje** energię przez promieniowanie?
3. Czy z samego znaku q wynika całkowita zmiana temperatury płytki w rzeczywistym otoczeniu?

### Odpowiedź i uzasadnienie

1. **A:** udział zimnej ściany 0,80, q ≈ **+61,56 W/m²**. **B:** udział zimnej ściany 0,20, q ≈ **−86,07 W/m²**.
2. **A traci**, bo emisja przewyższa pochłanianie. **B zyskuje**, bo większy udział gorącej ściany zwiększył pochłanianie ponad emisję.
3. **Nie.** Rachunek rozdziela tylko promieniowanie. W rzeczywistej sytuacji inne składowe bilansu, np. kontakt cieplny lub ruch powietrza, mogą zmieniać wynik netto.

[Źródło: NRAO, równanie wymiany radiacyjnej w obudowie z powierzchniami czarnymi](https://library.nrao.edu/public/memos/edir/EDIR_323.pdf#page=3) · [MIT, prawo Stefana–Boltzmanna](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node134.html). Przykłady fikcyjne, bez procedur zdrowotnych.
