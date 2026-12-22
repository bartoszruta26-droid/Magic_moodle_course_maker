# Moduł 5.5 · Czy eksport nie zamienił ról cewek MRI? (8 pkt)

**Cel:** porównasz fikcyjne metadane DICOM MR Image z tabelą eksportu i odróżnisz błąd mapowania od braku informacji w źródle. Nie korzystaj z obrazów ani prawdziwych danych.

## Teoria i przykład rozwiązany

W klasycznym module MR Image pole (0018,1250) opisuje nazwę cewki odbiorczej, a (0018,1251) nazwę nadawczej. Oba są opcjonalne (typ 3). W eksporcie trzymaj się identyfikatora pola, nie kolejności kolumn ani wyglądu nazwy. Brak wartości nie mówi, że cewki nie było.

Przykład: rekord Y zawiera tylko (0018,1251) = Q7. Poprawny eksport to „odbiorcza: brak danych; nadawcza: Q7”. Gdy Q7 umieszczono w kolumnie odbiorczej, błąd widać nawet bez informacji o urządzeniu.

## Praktyka samodzielna

| Rekord | DICOM (0018,1250) | DICOM (0018,1251) | Eksport: odbiorcza | Eksport: nadawcza |
|---|---|---|---|---|
| A | M2 | Q4 | Q4 | M2 |
| B | Q4 | Q4 | Q4 | Q4 |
| C | M2 | brak pola | M2 | Q4 |
| D | brak pola | Q4 | brak danych | Q4 |

1. Dla A i C wskaż niezgodność, a następnie zapisz poprawiony wiersz. (4 pkt)
2. Dlaczego B nie wyklucza błędu zamiany kolumn w całym eksporcie? Co sprawdza poprawny przypadek D? (2 pkt)
3. Zaproponuj dwa warunki odbioru eksportu bez oglądania obrazu. Czy z poprawnego eksportu wynika, że dwa obrazy mają tę samą jakość? (2 pkt)

[Źródło: DICOM PS3.3, C.8.3.1, tabela C.8-4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
