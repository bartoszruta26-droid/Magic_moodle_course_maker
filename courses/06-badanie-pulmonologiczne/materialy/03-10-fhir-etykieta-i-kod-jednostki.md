# 3.10. Jednostka do czytania i jednostka dla programu

**Cel:** rozdzielisz napis pokazywany użytkownikowi od kodu jednostki w zapisie FHIR i wykryjesz sprzeczność przy przekazaniu wyniku.

## Teoria

W `Quantity` FHIR pole `unit` to czytelna etykieta, `code` to postać dla programu, a `system` wskazuje słownik tego kodu. Reguła `qty-3` wymaga pola systemu, jeśli występuje kod. Dwie różne etykiety, np. „litr” i „L”, mogą opisywać tę samą jednostkę. Zgodność rekordu nie polega jednak na dopasowaniu etykiety na oko: trzeba sprawdzić, czy liczba i kod odpowiadają temu, co zapisano w źródle.

## Rozwiązany przykład

W fikcyjnej karcie zapisano 2 litry. Można pokazać `unit: "litry"` i przekazać `value: 2`, `code: "L"`, `system: "http://unitsofmeasure.org"`. Jeśli aplikacja ma przekazać mililitry, musi zmienić również wartość na **2000** oraz zastosować odpowiednie etykietę i kod `mL`. Samo podmienienie `L` na `mL` zmienia znaczenie wyniku.

## Zadanie

Karta symulatora mówi „0,75 l”. Eksport pokazuje `value: 0.75`, `unit: "l"` i `code: "mL"`, lecz nie ma `system`. Wskaż dwie różne usterki. Zaproponuj zapis, jeśli odbiorca wymaga mililitrów. Czy należy traktować nazwę jednostki jako dowód dokładności pomiaru?

## Odpowiedź i uzasadnienie

Po pierwsze, kod jest bez wymaganego systemu. Po drugie, kod mililitrów bez przeliczenia liczby przeczy źródłu. Przy potwierdzonym zapisie źródłowym poprawna ilość to **750 mL**: `value: 750`, `unit: "mL"`, `code: "mL"`, `system: "http://unitsofmeasure.org"`. Kod opisuje jednostkę, nie dokładność odczytu. Jeśli nie można potwierdzić, czy źródło naprawdę podawało litry, nie koryguj automatycznie liczby na podstawie sprzecznego pliku.

Źródło: [HL7 FHIR R5, Quantity i reguła qty-3](https://hl7.org/fhir/R5/datatypes-definitions.html#Quantity). Wyniki są fikcyjne.
