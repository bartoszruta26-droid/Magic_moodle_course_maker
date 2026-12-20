# 5.6. Algorytm rekonstrukcji a grupa jądra w TK

**Cel:** rozpoznasz w fikcyjnych rekordach Enhanced CT, które pola opisują sposób rekonstrukcji, a których nie wolno używać jako dowodu zgodności obrazu lub anatomii.

## Teoria

`Reconstruction Algorithm` (0018,9315) opisuje rodzaj algorytmu rekonstrukcji, np. `ITERATIVE`. `Convolution Kernel` (0018,1210) jest etykietą użytego jądra lub algorytmu, natomiast `Convolution Kernel Group` (0018,9316) opisuje grupę tej etykiety, np. `LUNG` lub `SOFT_TISSUE`. Pole grupy nie jest polem informacji o położeniu ani o anatomii. To, że dwie rekonstrukcje mają tę samą rodzinę algorytmu, nie oznacza identycznej etykiety jądra ani identycznego przetworzenia danych.

## Rozwiązany przykład

| Fikcyjna rekonstrukcja | Reconstruction Algorithm | Convolution Kernel | Convolution Kernel Group |
|---|---|---|---|
| A | ITERATIVE | Label-α | LUNG |
| B | ITERATIVE | Label-β | LUNG |

W A i B zgodne są rodzaj algorytmu i grupa jądra, ale etykiety jądra są różne. Nie można potraktować tych rekonstrukcji jako identycznych tylko na podstawie dwóch zgodnych pól. Kod LUNG w kolumnie grupy nie pozwala ustalić miejsca konkretnej klatki w ciele.

## Zrób samodzielnie

W drugiej fikcyjnej karcie zapisano trzy rekordy:

| Rekord | Reconstruction Algorithm | Convolution Kernel | Convolution Kernel Group |
|---|---|---|---|
| C | FILTER_BACK_PROJ | Label-γ | SOFT_TISSUE |
| D | ITERATIVE | Label-δ | SOFT_TISSUE |
| E | ITERATIVE | Label-ε | LUNG |

1. Które dwa rekordy mają tę samą grupę jądra, lecz różnią się rodzajem algorytmu?
2. Które dwa rekordy mają ten sam rodzaj algorytmu, ale różne grupy?
3. Czy z tych trzech kolumn można ustalić, czy obserwowana różnica obrazu pochodzi ze zmiany anatomii? Wskaż jedną rzecz, którą trzeba jeszcze ustalić.

### Odpowiedź i uzasadnienie

1. **C i D**: SOFT_TISSUE w obu, FILTER_BACK_PROJ i ITERATIVE to różne wartości pola algorytmu.
2. **D i E**: ITERATIVE w obu, ale grupy SOFT_TISSUE i LUNG są różne.
3. **Nie.** Przykładowo trzeba sprawdzić, czy porównywane obrazy dotyczą tej samej lokalizacji i odpowiadających sobie przekrojów oraz czy ich sposób rekonstrukcji pozwala na uczciwe porównanie. Same etykiety nie rozstrzygają przyczyny.

Etykiety jąder są wymyślone. Materiał nie jest instrukcją ustawiania tomografu ani oceny klinicznej. Źródło: [DICOM PS3.3, CT Reconstruction Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.7.html).
