# 5.6. Dwie wartości w keV: detektor i obraz VMI

**Cel:** Na podstawie nazwy pola i miejsca w metadanych wskażesz, która energia dotyczy detektora, a która opisu obrazu VMI, nawet jeśli liczby są identyczne.

## Teoria

Obie wartości mogą być wyrażone w keV. Nie zastępują się jednak, bo opisują różne rzeczy:

| Pole | Gdzie go szukać | Co opisuje |
| --- | --- | --- |
| `Effective Bin Energy` (0018,936E) | Multi-energy CT X-Ray Detector Macro | Opcjonalna charakterystyka widma sygnału reprezentowanego przez dany wpis detektora, wyrażona jako jedna efektywna energia |
| `Monoenergetic Energy Equivalent` (0018,937C) | Multi-energy CT Characteristics Macro | Równoważna pojedyncza energia wygenerowanego obrazu; wymagana w odpowiednim kontekście obrazu lub klatki opisanych jako VMI |

Samo wystąpienie liczby 60 keV w wykazie detektorów nie mówi, że wygenerowano obraz VMI 60 keV. Aby sprawdzić obowiązkowe pole, najpierw ustal typ obiektu i właściwe miejsce w obrazie lub klatce. Eksport skrócony może nie zawierać całej wymaganej struktury.

## Rozwiązany przykład

W fikcyjnym zestawie znasz dwa wpisy detektora o energiach efektywnych 48 i 72 keV. Pole równoważnej energii obrazu VMI wynosi 60 keV. Zapisujesz osobno 48 i 72 dla detektorów oraz 60 dla obrazu. To, że (48 + 72)/2 również wynosi 60, nie dowodzi, że obraz obliczono ze średniej tych liczb. DICOM nie podaje tu takiej reguły wyprowadzania.

## Zadanie do samodzielnego wykonania

Przeczytaj trzy fikcyjne fragmenty:

| Zestaw | Energia efektywna detektora | Typ obrazu lub klatki | Energia równoważna obrazu | Zakres odczytu |
| --- | ---: | --- | ---: | --- |
| A | 65 keV | VMI | 65 keV | pełne metadane |
| B | 65 keV | VMI | brak pola | tylko skrócony eksport |
| C | brak pola | VMI | 65 keV | pełne metadane |

1. Czy w A są dwie różne wielkości, mimo zgodnych liczb?
2. Czy w B możesz wpisać 65 keV dla obrazu? Czy fragment wystarcza do stwierdzenia niezgodności pełnego pliku?
3. Czy w C brak pola detektora unieważnia sam odczyt energii obrazu?

### Odpowiedź i uzasadnienie

A zawiera dwie osobne informacje: o detektorze i o obrazie. W B nie przenoś wartości z detektora; sprawdź wymaganą charakterystykę w pełnych metadanych. Dopiero potwierdzony brak pola we właściwym miejscu jest niezgodnością z tą regułą dla VMI. W C pole efektywnej energii detektora jest opcjonalne, więc jego brak nie usuwa zapisanej wartości 65 keV dla obrazu. Żaden przypadek nie przesądza dawki, jakości ani rozpoznania.

**Źródła:** DICOM PS3.3, [C.8.2.2.2: Multi-energy CT X-Ray Detector Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.2.html) i [C.8.15.3.12: Multi-energy CT Characteristics Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.12.html). Dane są fikcyjne; nie ma obrazów ani instrukcji ustawiania aparatu.
