# 5.6. Szerokość jednego rzędu TK a szerokość całej kolimacji

**Cel:** rozróżnisz dwa pola opisujące zbieranie danych TK i obliczysz z nich liczbę efektywnych rzędów w fikcyjnym przykładzie.

## Teoria

W DICOM `Single Collimation Width` to szerokość jednego efektywnego rzędu zbieranych danych, w milimetrach. `Total Collimation Width` to szerokość całej kolimacji nad obszarem aktywnej detekcji. Łączna szerokość jest iloczynem szerokości pojedynczego rzędu i liczby **efektywnych** rzędów. Rzędy efektywne nie muszą odpowiadać fizycznym elementom jeden do jednego: sąsiednie rzędy detektora mogą być połączone. Tych pól nie należy mylić z grubością zrekonstruowanej warstwy.

Źródło: [DICOM PS3.3, C.8.15.3.3, CT Acquisition Details Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.3.html).

## Rozwiązany przykład

W fikcyjnej karcie szerokość pojedyncza wynosi 0,5 mm, a łączna 20 mm. Iloraz 20/0,5 daje 40 efektywnych rzędów. Nie oznacza to 40 plików obrazu ani 40 fizycznych rzędów urządzenia.

## Zadanie samodzielne

| Fikcyjna karta | Szerokość pojedyncza | Szerokość łączna | Grubość zrekonstruowanej warstwy |
|---|---:|---:|---:|
| A | 0,625 mm | 40 mm | 2 mm |
| B | 1,25 mm | 40 mm | 2 mm |
| C | brak | 40 mm | 2 mm |

Oblicz liczbę efektywnych rzędów tam, gdzie dane na to pozwalają. Wyjaśnij, dlaczego równe szerokości łączne A i B nie oznaczają równej liczby rzędów i dlaczego w C nie można użyć grubości warstwy w miejsce brakującej liczby.

## Odpowiedź i uzasadnienie

A: 40/0,625 = 64 efektywne rzędy. B: 40/1,25 = 32 efektywne rzędy. Szerszy rząd w B oznacza mniej rzędów przy tej samej szerokości łącznej. W C brakuje szerokości pojedynczej, a 2 mm opisuje warstwę rekonstruowaną, nie rząd akwizycji. Nie podawaj więc liczby rzędów dla C ani nie wnioskuj z tych trzech pól o stanie zdrowia.

Dane są fikcyjne. Lekcja uczy czytania metadanych, nie doboru ustawień aparatu.
