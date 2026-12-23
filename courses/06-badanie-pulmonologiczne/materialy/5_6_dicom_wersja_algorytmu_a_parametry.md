# 5.6. Wersja algorytmu nie opisuje jego ustawień

**Cel:** Na podstawie fikcyjnego wyciągu CT odróżnij identyfikację algorytmu od udokumentowanych parametrów jego użycia.

## Teoria
DICOM identyfikuje algorytm m.in. rodziną, nazwą i wersją. W makrze wieloenergetycznego CT parametrów pochodzenia można szukać w opcjonalnej `Performed Processing Parameters Sequence (0074,1212)`; w tym miejscu standard zachęca do opisu zamiast użycia ogólnego pola `Algorithm Parameters (0066,0032)` w makrze identyfikacji. Sama zgodność nazw i wersji nie potwierdza zgodności ustawień. Brak parametrów w wyciągu nie świadczy o użyciu wartości domyślnych.

## Przykład rozwiązany
Dwie fikcyjne rekonstrukcje mają algorytm „Model A”, wersja 2.4, i pochodzą z tej samej rodziny. Pierwsza opisuje ustawienie S=1, druga S=3. Identyfikacja oprogramowania jest zgodna, ustawienie S różne. Nie można z tego wyliczyć wpływu na obraz ani ustalić, czy pozostałe ustawienia są takie same.

## Ćwiczenie samodzielne
Masz trzy fikcyjne wiersze z tej samej rodziny algorytmów:

| Rekonstrukcja | Nazwa | Wersja | Zapis parametrów w wyciągu |
|---|---|---|---|
| A | Model Q | 1.8 | S=2 |
| B | Model Q | 1.8 | brak sekcji w wyciągu |
| C | Model Q | 1.9 | S=2 |

1. Co możesz stwierdzić o porównaniu A z B?
2. Czy zgodność S w A i C dowodzi użycia tej samej wersji lub całkowicie identycznych ustawień?
3. Jakiej informacji od osoby przygotowującej pełny eksport potrzebujesz do oceny B?

## Odpowiedź i uzasadnienie
A i B mają tę samą odnotowaną nazwę i wersję, ale ustawienia B pozostają nieustalone. Dla A i C zgodna jest jedna pokazana wartość S, podczas gdy wersje są inne. Poproś o pełny opis parametrów pochodzenia dla B lub o jednoznaczne potwierdzenie, czego eksport nie zawiera. Nie zastępuj nieznanych ustawień wartościami z A. Ćwiczenie dotyczy metadanych; nie ocenia jakości obrazu ani nie prowadzi do rozpoznania.

Źródła: [DICOM PS3.3, Algorithm Identification Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_10.16.html), [C.8.15.3.12](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.12.html).
