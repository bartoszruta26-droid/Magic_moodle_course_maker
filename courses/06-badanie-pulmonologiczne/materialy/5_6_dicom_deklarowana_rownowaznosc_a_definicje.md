# 5.6. Zadeklarowana równoważność kodów a zgodność ich definicji

**Cel:** oddzielić to, co system zadeklarował w odsyłaczu DICOM, od tego, co potwierdza samodzielna kontrola definicji.

## Teoria

`Equivalent Code Sequence` może wskazywać różne kody tego samego pojęcia. Kontrola jakości ma tu dwa osobne kroki: najpierw sprawdza się, czy deklaracja w ogóle występuje, potem czy opisy wskazanych kodów w odpowiednich wersjach zachowują te same cechy. Deklaracja nie usuwa sprzeczności ze znaną definicją. Brak deklaracji nie dowodzi sprzeczności. W ćwiczeniu jedna fikcyjna cecha techniczna może być określona jako „filtr F”, jako inny filtr albo pozostawiona bez rozróżnienia.

## Rozwiązany przykład

Kod X w słowniku A v1 oznacza „tryb próbny z filtrem F”. System dołącza kod Y ze słownika B v2 jako równoważny, ale dokumentacja B v2 definiuje Y jako „tryb próbny bez filtra”. Raport powinien zawierać obie obserwacje: „równoważność zadeklarowano; definicje są sprzeczne”. Nie zastępuj kodu X kodem Y w zestawieniu opartym na zastosowaniu filtra.

## Ćwiczenie samodzielne

| Karta | Czy wpis deklaruje równoważność? | Wynik niezależnej kontroli definicji |
|---|---|---|
| A | Tak | Oba kody oznaczają tryb próbny z filtrem F. |
| B | Tak | Pierwszy kod wymaga filtra F, drugi go wyklucza. |
| C | Nie | W obu sprawdzonych wersjach udokumentowano tę samą definicję. |
| D | Tak | Nie udało się ustalić wersji drugiego słownika. |

Dla każdej karty podaj osobno stan deklaracji i wynik kontroli. Wskaż, której pary nie połączysz z powodu wykazanej sprzeczności, a dla której potrzebujesz jeszcze danych.

## Odpowiedź i uzasadnienie

A: deklaracja jest, a zgodność tego pojęcia potwierdzono. B: deklaracja jest, lecz definicje są sprzeczne; nie należy łączyć pary według założenia o wspólnym filtrze F. C: deklaracji nie ma, lecz w ćwiczeniu zgodność definicji sprawdzono oddzielnie. Nie przypisujemy deklaracji systemowi, który jej nie wysłał. D: deklaracja jest, natomiast zgodność pozostaje nieustalona do czasu potwierdzenia definicji we właściwej wersji słownika. Żaden wynik nie potwierdza parametrów pozostałej części obrazu.

Źródło: [DICOM PS3.3, sekcja 8.9](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_8.9.html). Kody i definicje są fikcyjne. Nie używano obrazów medycznych.
