# Numer części DICOM a numer klatki w całości

Moduł 5.11 · Zadanie oceniane · 8 pkt

**Cel:** umiesz przejść od lokalnego numeru klatki do numeru w obrazie logicznym i rozpoznać, kiedy brakuje potrzebnych danych.

## Zasada i rozwiązany przykład

Obraz wieloklatkowy może być podzielony na kilka instancji DICOM tworzących jedną konkatenację (wspólny Concatenation UID). In-concatenation Number (0020,9162) numeruje **instancje**, od 1. Concatenation Frame Offset Number (0020,9228) określa przesunięcie **klatek**, od 0 dla pierwszej instancji. Numer logiczny klatki = przesunięcie + numer klatki w instancji, liczony od 1. Flagi i numery kolejności nie są znacznikami czasu.

Przykład: pierwsza instancja ma 6 klatek. W drugiej instancji przesunięcie wynosi 6. Jej lokalna klatka nr 2 jest zatem klatką logiczną nr 8, chociaż druga instancja ma numer 2.

## Ćwiczenie samodzielne

Poniższe dane są fikcyjne. Wiersze są podane w kolejności dostarczenia, a wszystkie dotyczą tego samego Concatenation UID.

| Etykieta | In-concatenation Number | Concatenation Frame Offset Number | Liczba lokalnych klatek |
|---|---:|---:|---:|
| C | 3 | 9 | 4 |
| A | 1 | 0 | 4 |
| B | 2 | 4 | 5 |

1. Oblicz numer logiczny pierwszej i ostatniej klatki instancji B. **2 pkt**
2. W której instancji i pod jakim numerem lokalnym znajduje się klatka logiczna nr 11? Pokaż rachunek. **2 pkt**
3. Ktoś mnoży numer części pomniejszony o 1 przez liczbę klatek w C, aby wyznaczyć przesunięcie C. Podaj wynik tej metody i wskaż, dlaczego jest błędny w tej tabeli. **2 pkt**
4. Z innego obrazu otrzymujesz wyłącznie drugą instancję: znasz jej numer oraz liczbę jej własnych klatek, ale nie masz przesunięcia ani informacji o pierwszej instancji. Czy możesz ustalić numer logiczny lokalnej klatki nr 2? Uzasadnij. **2 pkt**

Źródło: [DICOM PS3.3, C.7.6.16, tabela atrybutów i § C.7.6.16.1.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Zadanie dotyczy metadanych, nie oceny obrazu ani rozpoznania klinicznego.
