# Klucz: dwa progi kontroli FDR

Moduł 12.8 • 8 pkt • Materiał dla prowadzącego

| Ranga | Analiza | p | BH | BY |
|---:|:---:|---:|---:|---:|
| 1 | B | 0,009 | 0,0125 | 0,006 |
| 2 | D | 0,011 | 0,025 | 0,012 |
| 3 | A | 0,030 | 0,0375 | 0,018 |
| 4 | C | 0,060 | 0,05 | 0,024 |

**BH:** ostatnia przechodząca ranga to 3; odrzucamy B, D i A.  
**BY:** ostatnia przechodząca ranga to 2; odrzucamy B i D. B sam nie mieści się w progu pierwszej rangi, ale reguła obejmuje całą listę do rangi 2. Kończenie sprawdzania po B dałoby błędny pusty zbiór.

Przykład recenzji: „Spośród dwóch metod BY ma gwarancję kontroli FDR przy q = 0,05 bez określania struktury zależności, jeśli wartości p są ważne. Nie oznacza to, że prawdopodobieństwo błędnego odrzucenia hipotezy B wynosi 5%”. Sam brak informacji o zależności nie wystarcza do stwierdzenia, że BH w tym przykładzie na pewno przekracza zadany FDR.

## Kryteria

- 1 pkt: kolejność B, D, A, C.
- 2 pkt: po 1 pkt za komplet poprawnych progów dla każdej metody.
- 1 pkt: BH, ranga 3 i właściwy zbiór.
- 1 pkt: BY, ranga 2 i właściwy zbiór.
- 1 pkt: wyjaśnienie odrzucenia B zgodnie z regułą ostatniej rangi.
- 1 pkt: wybór BY wraz z odniesieniem do nieokreślonej zależności.
- 1 pkt: odróżnienie FDR od prawdopodobieństwa błędu pojedynczej decyzji.

Źródło: [Benjamini i Yekutieli, 2001, twierdzenia 1.2–1.3](https://doi.org/10.1214/aos/1013699998).
