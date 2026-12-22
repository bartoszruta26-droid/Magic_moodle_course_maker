# Moduł 5.5 · Czy eksport MRI nie pomylił jednostek? (8 pkt)

**Cel:** sprawdzisz dwie kolumny techniczne fikcyjnego eksportu MRI i rozpoznasz brak, którego nie wolno zamienić na zero.

## Teoria i przykład rozwiązany

W klasycznym module DICOM MR Image znacznik (0018,0084) oznacza częstotliwość obrazowania w MHz, a (0018,0095) pasmo na piksel w Hz/piksel. Przeliczenie 1 MHz = 1 000 000 Hz dotyczy częstotliwości; nie zmienia jej w pasmo przypisane pikselowi.

Przykład: w rekordzie obserwujesz `(0018,0084) = 40`, `(0018,0095) = 150`. Eksport wymagający Hz i Hz/piksel powinien podać odpowiednio 40 000 000 Hz oraz 150 Hz/piksel. Przeniesienie 40 jako Hz traci współczynnik jednostki; przeliczenie 150 przez milion zmieniałoby poprawną wartość drugiego pola.

## Samodzielna praktyka

| Rekord | DICOM (0018,0084) | DICOM (0018,0095) | Eksport: częstotliwość w Hz | Eksport: pasmo w Hz/piksel |
|---|---:|---:|---:|---:|
| A | 64 | 64 | 64 | 64 |
| B | 64 | 120 | 64 000 000 | 120 000 000 |
| C | brak | 120 | 0 | 120 |

1. Popraw wiersze A i B i wskaż, w której kolumnie błąd wystąpił w każdym przypadku. (4 pkt)
2. Jak zapisać częstotliwość C i dlaczego? (2 pkt)
3. W poprawionej tabeli B i C mają tę samą wartość pasma. Czy to dowód tej samej częstotliwości lub jakości obrazu? Uzasadnij. (2 pkt)

[Źródło: DICOM PS3.3, C.8.3.1, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
