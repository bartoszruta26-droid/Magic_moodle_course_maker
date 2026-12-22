# Klucz prowadzącego: granice nominalne i energia efektywna

## Odpowiedzi

1. **R1** ma oba nominalne końce. **R2** ma maksymalny nominalny koniec 82 keV, lecz brakuje `Nominal Min Energy` (0018,9375), wymaganego dla `PHOTON_COUNTING`.
2. **R3** ma typ `MULTILAYER`, więc reguła obowiązkowego minimum i maksimum dla `PHOTON_COUNTING` nie ma tu zastosowania. `Effective Bin Energy` jest opcjonalna. Nie wynika z tego zgodność całego rekordu.
3. **48 keV** to (28 + 68)/2, środek podanych granic. **44 keV** jest odczytaną energią efektywną. Zachowujemy 44 w jej polu; do obliczenia tej wielkości środki nominalne nie wystarczają.
4. Oba zdania są nieuzasadnione. **61 keV** jest energią efektywną R2, nie dolną granicą. **28–68 keV** to nominalny zakres R1; ze względu na ograniczoną rozdzielczość detektor może zliczyć również część fotonów spoza nominalnych granic.

## Rubryka (8 punktów)

- 2 pkt: po 1 za poprawną ocenę R1 i poprawne wskazanie `Nominal Min Energy` w R2 z warunkiem typu detektora.
- 2 pkt: po 1 za wyjaśnienie obecności granic w R3 według warunku i za wskazanie opcjonalności energii efektywnej.
- 2 pkt: 1 za obliczenie środka 48, 1 za zachowanie 44 i odróżnienie jego roli od środka.
- 2 pkt: po 1 za odrzucenie każdego z dwóch zdań z uzasadnieniem.

Nie przyznawaj punktu za samą ocenę „poprawne/błędne” tam, gdzie polecenie wymaga uzasadnienia. Nie wymagaj pamięciowego podania numeru tagu, jeżeli uczestnik jednoznacznie nazywa pole. Przechowuj klucz osobno od materiału uczestnika.

**Źródło:** [DICOM PS3.3, tabela C.8.2.2-3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.2.html). Dane fikcyjne, bez obrazów klinicznych.
