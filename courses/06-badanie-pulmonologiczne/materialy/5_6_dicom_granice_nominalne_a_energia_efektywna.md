# 5.6. Nominalne granice energii to nie energia efektywna

**Cel:** Odczytasz trzy pola rekordu detektora w wieloenergetycznym CT i odróżnisz brak wymaganego pola od braku pola opcjonalnego.

## Teoria

W DICOM wartość `Nominal Min Energy` (0018,9375) opisuje nominalną dolną granicę energii fotonów, a `Nominal Max Energy` (0018,9374) górną. To granice nominalne: z powodu ograniczonej rozdzielczości energetycznej detektor może zliczyć również niektóre fotony spoza tych wartości. Obie liczby są wymagane, gdy `Multi-energy Detector Type` (0018,9372) to `PHOTON_COUNTING`. Przy innych typach mogą, ale nie muszą wystąpić.

`Effective Bin Energy` (0018,936E) to opcjonalna wartość charakteryzująca wieloenergetyczną wiązkę tak, jakby reprezentowała ją jedna energia. Nie jest trzecią granicą ani połową sumy granic. Nie zastępuje brakującego minimum lub maksimum. Ćwiczenie dotyczy metadanych, nie wyboru parametrów aparatu ani odczytywania obrazu.

## Rozwiązany przykład

W szkoleniowym rekordzie `PHOTON_COUNTING` minimum to 30 keV, maksimum 70 keV, a energia efektywna 47 keV. W opisie pozostawiasz granice 30 i 70 oraz energię efektywną 47. Liczba 50 keV byłaby jedynie arytmetycznym środkiem przedziału. Nie ma podstaw, by zastąpić nią wpisane 47 albo uznać, że zliczanie fotonów spoza nominalnych granic jest niemożliwe.

## Zadanie do samodzielnego wykonania

W trzech fikcyjnych rekordach przeczytano poniższe pola. Który wymaga powrotu do źródła z powodu brakującej nominalnej granicy? Gdzie brak energii efektywnej sam w sobie nie jest błędem?

| Rekord | Typ detektora | Minimum (keV) | Maksimum (keV) | Energia efektywna (keV) |
| --- | --- | ---: | ---: | ---: |
| A | PHOTON_COUNTING | 35 | 75 | brak |
| B | PHOTON_COUNTING | 35 | brak | 52 |
| C | MULTILAYER | brak | brak | 58 |

### Odpowiedź i uzasadnienie

- **A:** obecne są obie wymagane granice. Z powodu braku pola opcjonalnego nie wpisuj 55 keV, mimo że to środek przedziału.
- **B:** dla tego typu brakuje wymaganego maksimum. Wartość 52 keV nie uzupełnia braku; trzeba sprawdzić pełny rekord źródłowy.
- **C:** sam brak nominalnych granic dla `MULTILAYER` nie narusza wskazanego warunku. 58 keV jest energią efektywną; nie mówi, gdzie leżą granice. Żaden wniosek nie jest oceną zgodności całego pliku.

**Źródło:** [DICOM PS3.3, C.8.2.2.2, tabela C.8.2.2-3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.2.html). Liczby i rekordy są fikcyjne, bez obrazów klinicznych.
