# 5.5 · Zerowy czas powtórzenia w Enhanced MR nie oznacza zerowego czasu echa

**Cel:** rozpoznasz, co oznacza jawne zero w polu czasu powtórzenia i dlaczego nie wolno wstawiać go w miejsce brakującej wartości.

## Teoria

W Enhanced MR Image pole **Repetition Time** (0018,0080) opisuje w milisekundach odstęp między kolejnymi pobudzeniami tej samej objętości. W tym makrze DICOM zapisuje się 0, jeśli na objętość przypada jedno pobudzenie. To zakodowana informacja o braku powtórzenia, nie informacja, że obraz powstał w zerowym czasie.

Osobne pole **Effective Echo Time** (0018,9082) opisuje w milisekundach czas od środka impulsu pobudzającego do szczytu właściwego echa dla kx = 0. Taka sama jednostka nie oznacza tych samych punktów na osi czasu. Oba pola są wymagane w odpowiednich makrach dla klatki typu `ORIGINAL`. Poniższe przykłady nie dotyczą reguł klasycznego MR ani innych klas zapisu.

## Rozwiązany przykład

W fikcyjnej karcie zapisano `Repetition Time = 0 ms` i `Effective Echo Time = 45 ms`. Nie ma sprzeczności: pierwsze pole oznacza jedno pobudzenie objętości, drugie mówi o czasie echa po pobudzeniu. Z tych dwóch wartości nie wyznaczysz długości całego badania.

## Zadanie

Porównaj trzy fikcyjne wyciągi Enhanced MR Image, wszystkie oznaczone `ORIGINAL`:

| Karta | Repetition Time | Effective Echo Time |
|---|---:|---:|
| A | 0 ms | 35 ms |
| B | brak w wyciągu | 35 ms |
| C | 600 ms | 35 ms |

1. Która karta jawnie oznacza pojedyncze pobudzenie tej samej objętości?
2. Czy w B wolno uzupełnić brak zerem, skoro czas echa jest taki sam jak w A?
3. Zapisz 600 ms w sekundach i powiedz, czy ta liczba jest czasem echa w C albo czasem całego badania.

## Odpowiedź i uzasadnienie

1. A, ponieważ ma zapisane zero w polu czasu powtórzenia.
2. Nie. Sprawdź pełną grupę atrybutów właściwej klatki. Jeśli pola naprawdę nie ma, brakuje wymaganej informacji dla `ORIGINAL`. To samo 35 ms w polu echa nie wypełnia braku.
3. 600 ms to 0,600 s. Jest to odstęp między kolejnymi pobudzeniami tej samej objętości w C. Efektywny czas echa wynosi 35 ms, a czas całego badania nie wynika z tej tabeli.

Źródła: [DICOM PS3.3, C.8.13.5.2 MR Timing and Related Parameters](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.2.html) i [C.8.13.5.4 MR Echo Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.4.html). Materiał służy wyłącznie do odczytu metadanych, nie wyboru parametrów badania ani podejmowania decyzji klinicznych.
