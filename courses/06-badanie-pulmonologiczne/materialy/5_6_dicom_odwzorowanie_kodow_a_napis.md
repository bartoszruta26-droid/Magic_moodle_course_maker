# 5.6. Odwzorowanie między słownikami a podobna etykieta

**Cel:** rozpoznać, kiedy można porównać znaczenie technicznego parametru z dwóch słowników i kiedy trzeba pozostawić je nieustalone.

## Teoria

DICOM może użyć opcjonalnej `Equivalent Code Sequence`, aby wskazać różne kody tego samego pojęcia. To deklaracja autorstwa systemu tworzącego wpis, a nie niezależny dowód poprawności. Podobny napis nie zastępuje znajomości obu definicji. W ćwiczeniu używamy osobnej, fikcyjnej tabeli: „równoważne” oznacza, że porównano definicje w wskazanych wersjach i nie dodano ani nie utracono cechy. „Szersze” oznacza, że kod obejmuje też inne przypadki, więc nie zachowuje wszystkich szczegółów.

## Rozwiązany przykład

W słowniku 99A v1 kod A5 oznacza „tryb próbny z filtrem F”. Słownik 99B v2 ma dwa kody z wyświetlaną etykietą „Tryb próbny”. Dla B3 tabela potwierdza „tryb próbny z filtrem F”; B4 obejmuje tryb próbny z dowolnym filtrem. A5 i B3 można porównać jako tę samą kategorię w zakresie fikcyjnych definicji. A5 i B4 nie są równoważne, choć napis na ekranie jest jednakowy.

## Ćwiczenie samodzielne

Rejestr porównuje `99A v1 / A5` z trzema innymi wpisami:

| Wpis | Dane |
|---|---|
| P | 99B v2 / B3, dokładnie takie odwzorowanie potwierdzono |
| Q | 99B v2 / B4, definicja obejmuje również inne filtry |
| R | 99B / B3 bez wersji; wpis jest częścią eksportu obejmującego v2 i v3, a v3 zmieniła definicję B3 |

Oceń każdą parę: zgodne znaczenie, znaczenie szersze lub nieustalone. Dla R zaproponuj jeden krok weryfikacji. Czy poprawne odwzorowanie P dowodzi, że dwa obrazy i ich pozostałe parametry są zgodne?

## Odpowiedź i uzasadnienie

P: zgodne znaczenie, bo odniesiono się do tej dokładnej wersji słownika i pełnej definicji. Q: znaczenie szersze; kod B4 nie potwierdza filtra F. R: nieustalone; odczytaj wiarygodną wersję lub jednoznaczną definicję z rekordu źródłowego i dopiero porównaj. Odwzorowanie P dotyczy jednego pojęcia, nie wszystkich parametrów rekonstrukcji ani obrazów.

Źródło: [DICOM PS3.3, sekcja 8.9, Equivalent Code Sequence](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_8.9.html). Słowniki i kody są fikcyjne. Nie używano obrazów medycznych.
