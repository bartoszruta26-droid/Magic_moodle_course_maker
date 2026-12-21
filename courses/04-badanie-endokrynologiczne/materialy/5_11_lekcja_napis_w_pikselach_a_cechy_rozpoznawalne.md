# 5.11. Napis zapisany w obrazie a rozpoznawalne cechy obrazu

**Cel:** odróżnisz dwa atrybuty DICOM dotyczące identyfikowalności i wyjaśnisz, dlaczego żaden z nich sam nie potwierdza gotowości obrazu do udostępnienia.

## Teoria

`Burned In Annotation` (0028,0301) opisuje, czy napis zapisany w samych pikselach zawiera informacje wystarczające do identyfikacji pacjenta i daty wykonania obrazu. To nie jest pole mówiące, że na obrazie nie ma żadnych napisów. `Recognizable Visual Features` (0028,0302) odpowiada na osobne pytanie: czy obraz albo rekonstrukcja zestawu obrazów pozwala rozpoznać pacjenta dzięki cechom wizualnym. Brak wartości któregokolwiek atrybutu nie oznacza `NO`. Atrybuty deklarują określone właściwości, nie zastępują kontroli metadanych i obrazu według procedury danej instytucji.

## Rozwiązany przykład

Na schemacie fikcyjnego rekordu A wpisano `Burned In Annotation = NO` i `Recognizable Visual Features = YES`. Zestawienie nie jest sprzeczne: napis w pikselach i rozpoznawalna cecha obrazu to dwa różne źródła informacji. Nie ma podstaw, aby uznać rekord za bezpieczny do szkolenia tylko dlatego, że pierwszy atrybut ma wartość `NO`. W tym ćwiczeniu nie oglądamy obrazów żadnej osoby.

## Zadanie

Porównaj trzy fikcyjne etykiety, bez plików obrazowych:
- A: `Burned In Annotation = NO`, `Recognizable Visual Features = YES`.
- B: brak `Burned In Annotation`, `Recognizable Visual Features = NO`.
- C: oba atrybuty mają wartość `NO`.

Wskaż, w którym przypadku zadeklarowano rozpoznawalność mimo braku identyfikującego napisu, w którym nie można odczytać deklaracji o napisie, a w którym obie deklaracje są ujemne. Czy można na tej podstawie zatwierdzić udostępnienie C?

## Odpowiedź i uzasadnienie

A rozdziela dwa wyniki: `NO` dla napisu i `YES` dla cech. W B nie wiemy z atrybutu, czy zapisano identyfikujący napis. W C obie deklaracje są ujemne, ale nie opisują wszystkich pól ani innych źródeł identyfikacji. Samo odczytanie dwóch wartości nie wystarcza do zatwierdzenia udostępnienia. Do samodzielnych ćwiczeń w tym kursie używamy wyłącznie danych syntetycznych.

Źródła: [DICOM PS3.3, General Image Module](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.7.6.html) oraz [DICOM PS3.15, Confidentiality Options](https://dicom.nema.org/Medical/dicom/current/output/chtml/part15/sect_E.3.html).
