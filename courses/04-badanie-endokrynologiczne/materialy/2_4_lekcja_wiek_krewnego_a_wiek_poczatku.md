# 2.4 · Ile lat ma krewny, a ile miał przy początku objawów?

**Cel:** w notatce z wywiadu rodzinnego rozdzielisz wiek krewnego od wieku początku zgłaszanego problemu.

## Teoria

Zdania „siostra ma około 50 lat” i „pierwsze objawy pamięta z wieku około 35 lat” opisują różne rzeczy. W FHIR R4 `FamilyMemberHistory.age[x]` opisuje wiek krewnego, a `condition.onset[x]` moment lub wiek początku konkretnego problemu. Flaga `estimatedAge` dotyczy wieku krewnego zapisanego w `age[x]`, nie wieku początku. Nie występuje samodzielnie. W tym samym rekordzie na poziomie krewnego wybieramy `age[x]` albo `born[x]`, nie oba. Przekład relacji na pola nie stanowi potwierdzenia podanej historii.

## Rozwiązany przykład

W fikcyjnej karcie zapisano: „Krewna ma około 52 lat. Według jej relacji objawy zaczęły się między 35. a 38. rokiem życia”. Wiek krewnej można zapisać jako około 52 lata z zaznaczeniem, że jest szacowany. Wiek początku zapisujemy oddzielnie jako przedział 35–38 lat. Nie przypisujemy flagi szacunkowego bieżącego wieku do wieku początku i nie zapisujemy środka przedziału jako dokładnego wyniku.

## Zadanie

Karta A mówi: „Wujek według relacji rodziny ma dziś około 60 lat. Nie pamięta, kiedy problem się rozpoczął”. Karta B mówi: „Dla ciotki podano wyłącznie rok urodzenia. Według jej relacji objawy zaczęły się przed 30. rokiem życia”. Wskaż, co zapiszesz o wieku, o początku i o szacowaniu dla A i B. Czy w B należy dopisać obliczony wiek obok roku urodzenia?

## Odpowiedź i uzasadnienie

- **A:** wiek krewnego około 60 lat w `age[x]`, `estimatedAge` włączone. Brak danych o początku, więc nie wpisujemy 60 lat jako wieku początku.
- **B:** rok urodzenia w `born[x]` z dokładnością tylko do roku; nie dopisujemy równolegle `age[x]` ani `estimatedAge`. W informacji o początku zachowujemy zapis „przed 30. rokiem życia”, np. jako `condition.onsetString`. Nie zastępujemy go dokładnym „w wieku 30 lat”.

Źródło: [HL7 FHIR R4, FamilyMemberHistory: definicje pól i reguły fhs-1 oraz fhs-2](https://hl7.org/fhir/R4/familymemberhistory-definitions.html). Ćwiczenie dotyczy fikcyjnej dokumentacji, nie oceny ryzyka ani rozpoznania.
