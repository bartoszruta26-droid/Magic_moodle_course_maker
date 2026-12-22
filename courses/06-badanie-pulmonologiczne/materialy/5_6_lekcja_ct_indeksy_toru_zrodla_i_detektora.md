# 5.6. Indeks toru, indeks źródła i indeks detektora w CT

**Cel:** prześledzisz dwa odsyłacze toru w fikcyjnych metadanych i ustalisz, którego połączenia nie można potwierdzić przy niepełnym wykazie.

## Teoria

W wieloenergetycznym CT wpis w Multi-energy CT Path Sequence ma **własny** numer toru (0018,937A). W tym samym wpisie Referenced X-Ray Source Index (0018,9377) wskazuje pozycję w wykazie źródeł, a Referenced X-Ray Detector Index (0018,9376) wskazuje pozycję w innym wykazie: detektorów. Liczba 1 w każdym z tych pól nie oznacza tego samego obiektu. Najpierw ustalamy tor, potem rozwiązujemy odsyłacze do odpowiednich wykazów. [DICOM PS3.3: Multi-energy CT Path Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.2.2.3.html).

## Przykład rozwiązany

Fikcyjny tor nr 1 odsyła do źródła nr 2 i detektora nr 1. W wykazie źródeł nr 2 ma etykietę „Ź-B”, a w wykazie detektorów nr 1 ma etykietę „D-A”. Odczytujemy parę **Ź-B → D-A**. Nie wybieramy źródła nr 1 tylko dlatego, że analizowany tor ma numer 1.

## Ćwiczenie samodzielne

W fikcyjnym wyciągu trzy tory zapisano w poniższej kolejności. Wykaz źródeł: indeks 1 — Ź-C, indeks 2 — Ź-D. Wyciąg z wykazu detektorów pokazuje jedynie indeks 1 — D-X. Nie wiadomo, czy ten wykaz został wyeksportowany w całości.

| Numer toru | Odsyłacz do źródła | Odsyłacz do detektora |
| --- | ---: | ---: |
| 1 | 2 | 1 |
| 2 | 1 | 1 |
| 3 | 2 | 2 |

1. Rozwiąż wskazania dla każdego toru, podając osobno źródło i detektor.
2. Czy tory 1 i 3 mają wspólne źródło w tym zapisie? Czy to dowodzi, że używają tego samego detektora?
3. Co można zgłosić o torze 3 bez pełnego wykazu?

## Odpowiedź i uzasadnienie

1. **Tor 1: Ź-D i D-X. Tor 2: Ź-C i D-X. Tor 3: Ź-D, detektor nierozwiązany.** Odsyłacz 2 dla detektora szukamy wyłącznie w wykazie detektorów; nie zastępujemy go źródłem nr 2 ani D-X.
2. **Wspólne źródło: tak. Ten sam detektor: nie wynika.** Zapis wskazuje dwa różne indeksy detektorów, a dla drugiego brakuje rekordu w wyciągu.
3. „Źródło toru 3 odczytano. Odsyłacz do detektora nr 2 nie rozwiązuje się w dostarczonym wyciągu”. Nie wiadomo jeszcze, czy rekordu brak w obiekcie źródłowym, czy tylko w eksporcie. Z tej tabeli nie wnioskujemy o dawce ani jakości obrazu.

Wyłącznie fikcyjne metadane; bez obrazów i ustawiania urządzenia. [Program kursu](../course.md).
