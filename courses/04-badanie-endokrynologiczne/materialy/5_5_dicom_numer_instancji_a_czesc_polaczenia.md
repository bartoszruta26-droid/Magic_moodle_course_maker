# 5.5. Ten sam numer instancji nie oznacza powtórzonej części obrazu

**Cel:** pogrupujesz fikcyjne części wieloklatkowego MR i uporządkujesz je bez usuwania poprawnych wpisów.

## Teoria

`Concatenation UID` (0020,9161) określa, które instancje należą do jednego połączonego obrazu. `In-concatenation Number` (0020,9162) wskazuje kolejny numer części w obrębie tego połączenia. `Instance Number` (0020,0013) ma natomiast tę samą wartość dla wszystkich części jednego połączenia. Powtórzenie tej wartości w dwóch plikach nie jest zatem podstawą do skasowania jednego. `Concatenation Frame Offset Number` opisuje przesunięcie klatek, a nie zwykły numer części.

## Rozwiązany przykład

W fikcyjnym folderze X i Y mają `Instance Number` równy 18 i ten sam `Concatenation UID`. X ma numer części 2, Y numer 1. To dwie części tego samego obrazu: kolejność **Y → X**. Wspólny numer 18 nie oznacza, że X i Y są duplikatami. Inna grupa ma własny identyfikator połączenia i może ponownie zacząć numerować części od 1.

## Ćwiczenie samodzielne

Litery A i B to szkoleniowe skróty dwóch różnych identyfikatorów połączeń w tej samej fikcyjnej serii.

| Plik | Grupa | Instance Number | Numer części |
|---|---|---:|---:|
| P | A | 31 | 2 |
| Q | B | 32 | 1 |
| R | A | 31 | 1 |
| S | B | 32 | 2 |

Ułóż części w każdej grupie. Których plików nie wolno odrzucić tylko dlatego, że powtarza się numer części lub numer instancji? Czy numer części 2 mówi, ile klatek miał wcześniejszy plik?

## Odpowiedź i uzasadnienie

Grupa A: **R → P**. Grupa B: **Q → S**. Nie odrzucasz żadnego pliku ze względu na pokazane powtórzenia: numer instancji powtarza się w obrębie grupy, a numer części może powtórzyć się między różnymi grupami. Numer części nie podaje liczby klatek wcześniejszego pliku. Do takiego wniosku potrzebujesz odrębnych metadanych, np. liczby klatek i przesunięcia w tym samym połączeniu. Ćwiczenie nie potwierdza pełnej kompletności danych ani rozpoznania.

**Źródło:** [DICOM PS3.3: Multi-frame Functional Groups Module, tabela C.7.6.16-1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Nazwy i liczby są fikcyjne.
