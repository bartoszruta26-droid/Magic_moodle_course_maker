# 5.6. Typ modulacji ekspozycji TK a liczba w mAs

**Cel:** rozpoznaj, co mówi każde z dwóch pól DICOM, i wskaż zapis sprzeczny bez dopisywania jego znaczenia.

## Teoria

W makrze CT Exposure pole **Exposure in mAs** `(0018,9332)` podaje wartość ekspozycji w miliamperosekundach. **Exposure Modulation Type** `(0018,9323)` opisuje rodzaj zastosowanej modulacji, np. kątową (`ANGULAR`) lub wzdłużną (`LONGITUDINAL`). Może zawierać więcej niż jedną etykietę, lecz `NONE` oznacza brak modulacji i nie może współwystępować z inną wartością w tym polu. Pusta komórka w wyciągu z metadanych to brak informacji w wyciągu, a nie odczyt kodu `NONE`. Liczba mAs nie jest samodzielnym oszacowaniem dawki pacjenta.

## Rozwiązany przykład

W fikcyjnym zestawieniu obie klatki mają wpis 60 mAs. Dla A podano `NONE`, a dla B `ANGULAR`. Liczba ekspozycji w karcie jest taka sama, lecz zapisany typ modulacji jest różny. Nie dowodzi to równej dawki; nie podano danych potrzebnych do takiego porównania.

## Zadanie

| Karta | Exposure in mAs | Exposure Modulation Type w wyciągu |
|---|---:|---|
| C | 72 | LONGITUDINAL; ANGULAR |
| D | 72 | NONE; ANGULAR |
| E | 72 | — |

1. Wskaż kartę, w której zestawienie kodów jest sprzeczne z regułą pola.
2. Czy w E można wpisać `NONE` na podstawie tej samej wartości 72 mAs? Jak poprawnie opisać E?
3. Czy równość wartości pozwala uznać C i E za mające tę samą strategię modulacji?

## Odpowiedź i uzasadnienie

1. **D**: `NONE` nie współwystępuje z `ANGULAR`. C nie zawiera tej sprzeczności; obie etykiety mogą wystąpić razem w makrze.
2. Nie. **„W wyciągu jest 72 mAs; nie ma informacji o typie modulacji.”** Nie zastępuj pustej komórki kodem, którego nie odczytano.
3. Nie. Wartość liczbowa odpowiada na inne pytanie niż etykieta strategii, a E nie udostępnia tej drugiej.

Źródło: [DICOM PS3.3 C.8.15.3.8, CT Exposure Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.8.html). Dane są fikcyjne; nie są wskazówką doboru parametrów ani oceny dawki.
