# Zadanie oceniane 5.6. Sprawdź opis detektorów CT

**Cel:** W opisie syntetycznych rekordów DICOM odróżnisz wymagane granice nominalne od opcjonalnej energii efektywnej.

**Teoria do zastosowania:** Dla typu `PHOTON_COUNTING` wymagane są oba nominalne końce zakresu. `Effective Bin Energy` opisuje wiązkę wieloenergetyczną przez równoważną pojedynczą energię i jest opcjonalna. Granica nominalna nie jest dowodem, że detektor nie zlicza żadnych fotonów spoza niej.

**Mini-przykład:** W rekordzie z min. 25 i maks. 65 keV, bez energii efektywnej, średnia końców wynosi 45 keV. Nie wpisujemy jednak 45 jako energii efektywnej, bo nie jest to podana wartość.

## Twoje zadanie

W tabeli podano dokładny odczyt tych pól, nie wynik badania osoby. „Brak” znaczy nieobecny atrybut.

| Wpis | Typ detektora | Nominalne min. (keV) | Nominalne maks. (keV) | Energia efektywna (keV) |
| --- | --- | ---: | ---: | ---: |
| R1 | PHOTON_COUNTING | 28 | 68 | 44 |
| R2 | PHOTON_COUNTING | brak | 82 | 61 |
| R3 | MULTILAYER | brak | brak | brak |

1. Oceń kompletność nominalnych granic w R1 i R2. Wskaż nazwę brakującego pola, jeśli występuje.
2. Oceń, czy w R3 opisane braki naruszają te dwie reguły dotyczące granic oraz regułę pola energii efektywnej.
3. Eksporter zastąpił w R1 44 liczbą 48 i wyjaśnił, że to środek zakresu. Wyjaśnij różnicę między tymi wartościami i napisz, co zachowasz.
4. Oceń zdania: „R2 ma minimum 61 keV” oraz „R1 zlicza wyłącznie fotony z zakresu 28–68 keV”. Krótko uzasadnij każde rozstrzygnięcie.

Odpowiedz tylko na podstawie pól oraz warunków ich obecności. Nie oceniaj aparatury ani przydatności badania. Maksymalnie 8 punktów.

**Odniesienie:** [DICOM PS3.3, C.8.2.2.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.2.html).
