# 3.10. Liczba z nierównością to nie wynik równy granicy

**Cel:** przepiszesz fikcyjny odczyt do elementów `Quantity` FHIR i sprawdzisz, czy z takiego zapisu wynika przekroczenie umownej granicy.

## Teoria

W HL7 FHIR R5 `Quantity.value` zawiera liczbę, a `Quantity.comparator` może zmienić jej znaczenie. Para `value: 6`, `comparator: ">"` oznacza „więcej niż 6”, nie „6”. Brak komparatora przy zapisanej wartości nie dodaje nierówności. Z kolei brak liczby w źródle nie uzasadnia wstawienia zera. W tych ćwiczeniach progi służą wyłącznie do porównywania zapisów, nie do interpretacji zdrowia.

## Rozwiązany przykład

Papierowa karta symulatora podaje „>6 L/min”. Zachowaj `value=6`, `unit=L/min` i `comparator=>`. Przy regule ćwiczenia „czy na pewno więcej niż 6 L/min?” odpowiedź brzmi **tak**. Przy pytaniu „czy na pewno ponad 7 L/min?” odpowiedź jest **nie wiadomo**: ze źródłem są zgodne zarówno 6,5, jak i 8 L/min. Dokumentacja nie daje dokładnej liczby.

## Zadanie

Karta A ma zapis „≤4 L/min”, karta B ma „4 L/min”, a na karcie C widnieje tylko „nie odczytano”. Dla każdej powiedz, co zapisać, i czy z tego źródła wynika „na pewno mniej niż 4 L/min”.

## Odpowiedź i uzasadnienie

- **A:** `value=4`, `unit=L/min`, `comparator=<=`. Nie wiadomo, czy mniej niż 4: dopuszczona jest równość.
- **B:** `value=4` i `unit=L/min`, bez komparatora. Zapis nie spełnia warunku „mniej niż 4”.
- **C:** brak wyniku liczbowego; zachowaj udokumentowaną informację o braku odczytu. Nie dopisuj zera ani znaku nierówności. Nie można ocenić porównania.

Źródło: [HL7 FHIR R5, Quantity.comparator](https://hl7.org/fhir/R5/datatypes-definitions.html#Quantity.comparator). Wartości są fikcyjne.
