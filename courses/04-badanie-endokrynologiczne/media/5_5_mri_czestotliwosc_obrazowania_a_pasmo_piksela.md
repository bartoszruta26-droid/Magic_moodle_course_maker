# 5.5 · Częstotliwość MRI a pasmo na piksel

**Cel:** w fikcyjnych metadanych MRI odróżnisz częstotliwość obrazowania od pasma na piksel, nawet gdy zapisano tę samą liczbę.

## Teoria

W klasycznym module DICOM MR Image pole `Imaging Frequency (0018,0084)` opisuje częstotliwość precesji obrazowanego jądra, w MHz. Pole `Pixel Bandwidth (0018,0095)` opisuje odwrotność całkowitego okresu próbkowania, wyrażoną w Hz na piksel. Pierwsze pole opisuje częstotliwość, drugie przypisane pasmo na piksel. Nie są zamienne. Przeliczenie MHz na Hz zmieni zapis jednostki częstotliwości obrazowania, ale nie zrobi z niej pasma na piksel. Oba pola są opcjonalne w tym module, więc brak pola nie oznacza zera.

## Przykład rozwiązany

Fikcyjny rekord A podaje częstotliwość obrazowania 64 MHz i pasmo na piksel 80 Hz/piksel. Rekord B ma 64 MHz i 120 Hz/piksel. Częstotliwość jest taka sama w obu opisach, pasmo nie. Nie można z równej wartości pierwszego pola wywnioskować, że całe warunki obrazowania były jednakowe.

## Ćwiczenie samodzielne

- K: `(0018,0084) = 64`, `(0018,0095) = 64`.
- L: brak `(0018,0084)`, `(0018,0095) = 64`.
- M: `(0018,0084) = 64`, brak `(0018,0095)`.

Zapisz obie wartości rekordu K z jednostkami i nazwami. Wskaż jedną parę rekordów, w której można porównać udokumentowane pasmo, i jedną, w której można porównać udokumentowaną częstotliwość. Jak opisać braki w L i M?

## Odpowiedź i uzasadnienie

K: częstotliwość obrazowania 64 MHz; pasmo 64 Hz/piksel. Takie same cyfry nie oznaczają tej samej wielkości. K i L podają równe pasmo; K i M podają równą częstotliwość. W L częstotliwość, a w M pasmo są nieudokumentowane w tym fragmencie; nie wstawiaj 0 i nie kopiuj wartości z drugiego pola. Z tej tabeli nie wynika jakość ani kliniczna porównywalność obrazów.

Źródło: [DICOM PS3.3, C.8.3.1, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
