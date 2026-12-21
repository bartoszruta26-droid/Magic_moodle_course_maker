# 5.11. Strona obrazu a strona całej serii DX

**Cel:** odróżnisz oznaczenie strony przypisane pojedynczemu obrazowi od wspólnego pola serii i wskażesz sprzeczny wpis w fikcyjnych metadanych.

## Teoria

W module **DX Anatomy Imaged** DICOM pole `Image Laterality (0020,0062)` dotyczy strony badanej części ciała dla danego obrazu. Pole `Laterality (0020,0060)` dotyczy poziomu serii. Jeśli obrazy w tej samej serii mają różne wartości `Image Laterality`, pole strony serii musi być nieobecne. Nie oznacza to, że strony poszczególnych obrazów też są nieznane. Oznaczenie strony obiektu nie mówi samo, po której stronie monitora będzie on wyświetlony.

## Przykład rozwiązany

Fikcyjna seria A zawiera dwa obrazy parzystego obiektu. Metadane obrazu A1 mówią R, a A2 mówią L. Pole strony całej serii jest puste w opisie tego eksportu i sprawdzenie nagłówka potwierdza jego brak. Nie ma sprzeczności: nie wyprowadzamy wspólnego R ani L, lecz zachowujemy dwa różne opisy poziomu obrazu.

## Zadanie samodzielne

- Seria B: pole strony serii **R**; obrazy B1 = **R**, B2 = **L**.
- Seria C: pole strony serii **L**; obrazy C1 = **L**, C2 = **L**.

Wskaż, gdzie występuje sprzeczność. Czy brak pola strony serii w poprawionym opisie B pozwoliłby napisać, że nie znamy strony B2? Co możesz zapisać o C bez orzekania zgodności całego pliku?

## Odpowiedź i uzasadnienie

B ma sprzeczność między wspólnym R a dwiema różnymi wartościami obrazu. W opisie zgłoś tę rozbieżność zamiast samodzielnie zmieniać etykiety obrazów. Brak wspólnego pola nie usuwa wartości L w B2. W C podane oznaczenia są spójne **w zakresie tych pól**; nie potwierdza to pełnej zgodności pliku ani poprawności etykiety względem rzeczywistej anatomii. Zadanie używa wyłącznie fikcyjnych metadanych.

Źródło: [DICOM PS3.3, C.8.11.2 — DX Anatomy Imaged Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.11.2.html).
