# 4.7. Puls tlenowy: odczyty muszą dotyczyć tego samego odcinka

[Program kursu: próby wysiłkowe i testy funkcjonalne](../course.md#47-próby-wysiłkowe-i-testy-funkcjonalne) · zadanie oceniane · 8 punktów

**Cel:** obliczysz puls tlenowy z dwóch zsynchronizowanych odczytów i wskażesz, dlaczego nie wolno połączyć wartości z różnych etapów.

## Teoria

Puls tlenowy w próbie wysiłkowej to pobór tlenu na minutę podzielony przez tętno. Jednostki (ml O₂/min) ÷ (uderzenia/min) dają ml O₂ na uderzenie. Licznik i mianownik powinny dotyczyć tego samego etapu lub okna uśredniania. Iloraz nie jest bezpośrednim pomiarem objętości krwi wyrzucanej przez serce w jednym skurczu ani samodzielnym rozpoznaniem.

## Rozwiązany przykład

W tym samym oknie fikcyjnego zapisu odnotowano VO₂ 960 ml/min i tętno 120/min. Iloraz wynosi **8 ml O₂/uderzenie**. Tętno 100/min z wcześniejszego etapu nie zastępuje wartości 120/min, choć obie liczby mają tę samą jednostkę.

## Zadanie

| Odcinek fikcyjnej próby | VO₂ (ml/min) | Tętno (uderzenia/min) |
|---|---:|---:|
| A | 600 | 75 |
| B | 1 200 | 120 |
| C | 1 400 | brak dla C |

1. Oblicz puls tlenowy dla A i B, z jednostką.
2. Ile wyniosła różnica B−A? Czy zmienił się tylko licznik?
3. Ktoś dopisał w C iloraz 1 400/120, biorąc tętno z B. Czy można tak podpisać puls tlenowy dla C? Napisz, co powinien zawierać raport.
4. Czy większa wartość w B sama dowodzi większej objętości wyrzutowej serca? Uzasadnij.

## Klucz i punktacja

- **2 pkt:** A: 600/75 = **8 ml O₂/uderzenie**.
- **2 pkt:** B: 1 200/120 = **10 ml O₂/uderzenie**.
- **1 pkt:** B−A = **2 ml O₂/uderzenie**. Zmieniło się zarówno VO₂, jak i tętno.
- **2 pkt:** wynik C jest nieobliczalny na podstawie tych danych. W raporcie pozostawiamy VO₂ 1 400 ml/min i zapis „brak tętna dla odcinka C”; nie podstawiamy wartości z B.
- **1 pkt:** nie. To ilość pobranego tlenu w przeliczeniu na cykl serca, a nie sam pomiar objętości krwi.

Wszystkie liczby są fikcyjne. Źródło definicji ilorazu: [stanowisko ERS o standaryzacji prób wysiłkowych](https://publications.ersnet.org/lookup/doi/10.1183/16000617.0101-2018).
