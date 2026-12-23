# 5.5. Dwie widoczne części: czy eksport jest kompletny?

**Cel:** Rozróżnisz brak przerwy w odebranych klatkach od dowodu, że odebrano także ostatnią część podzielonego obrazu.

## Teoria

W DICOM części jednego podziału mają wspólne `Concatenation UID`. Pole `In-concatenation Number` numeruje części od 1. `Number of Frames` podaje klatki w danej instancji, a `Concatenation Frame Offset Number` wskazuje, o ile przesunąć ich lokalne numery. Pole `In-concatenation Total Number` podaje liczbę instancji w całym podziale, o ile je zapisano. W bazowym module DICOM jest to pole opcjonalne (typ 3). Jego brak nie znaczy ani „wszystkie odebrane”, ani „brak części na pewno”. Niezależnie można porównać eksport z wiarygodnym wykazem oczekiwanych instancji.

## Przykład rozwiązany

Szkolny eksport zawiera części 1 i 2 tego samego podziału. Mają przesunięcia 0 i 3 oraz po trzy klatki, czyli zakresy 1–3 i 4–6. Nie zapisano żadnej sumy dla całego podziału ani nie dołączono wykazu. Można potwierdzić ciągłość fragmentu 1–6, ale nie wiadomo, czy klatka 6 jest ostatnia. Jeśli wiarygodny wykaz źródła wskazuje dokładnie te dwie odebrane instancje, potwierdza to kompletność **względem wykazu**, nie jakość obrazów.

## Ćwiczenie samodzielne

Analizujesz dwa niezależne fikcyjne eksporty. W każdym otrzymano części 1 i 2 własnej grupy, z przesunięciami 0 i 2 oraz po dwie klatki. W eksporcie R oba nagłówki podają oczekiwaną liczbę części równą 3; w eksporcie S brak tej sumy oraz wykazu. Nie ma podanej całkowitej liczby klatek. Podaj zakres dostępnych klatek oraz status kompletności każdego eksportu. Czy możesz określić liczbę nieodebranych klatek w R?

## Odpowiedź i uzasadnienie

Oba widoczne fragmenty obejmują klatki **1–4** bez przerwy. W **R** według spójnej deklaracji brakuje części 3, ale liczby jej klatek nie podano. W **S** kompletność pozostaje nieustalona. Nie dopisujemy części na podstawie zgadywanego rozmiaru ani nie traktujemy braku pola jako powodu, by uznać eksport za kompletny.

Źródło: [DICOM PS3.3, tabela C.7.6.16-1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Ćwiczenie opisuje fikcyjne metadane, nie ocenę kliniczną obrazu.
