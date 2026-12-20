# Lekcja 2.11. Czas zmiany odpowiedzi a czas aktualizacji rekordu

**Cel:** Z fikcyjnej osi czasu odczytasz, kiedy zmieniono odpowiedź w kwestionariuszu, kiedy zarejestrowano ją na serwerze i z jaką wizytą ją powiązano.

Uzupełnienie [modułu 2.11](../course.md) i [lekcji o rolach w kwestionariuszu](2_11_lekcja_odpowiadajacy_a_rejestrujacy_kwestionariusz.md). Przykłady nie zawierają danych pacjentów.

## Teoria

W HL7 FHIR R5 pole **`QuestionnaireResponse.authored`** opisuje ostatnią zmianę odpowiedzi przez użytkownika, np. poprawkę odpowiedzi lub zmianę stanu formularza. **`meta.lastUpdated`** opisuje czas ostatniej zmiany wersji zasobu na danym serwerze. Urządzenie działające bez sieci może wysłać odpowiedzi później, więc te znaczniki nie muszą się zgadzać.

**`QuestionnaireResponse.encounter`** odsyła do wizyty, z którą odpowiedzi są związane. Nie mówi, że wszystkie odpowiedzi powstały podczas wizyty. Żaden z tych zapisów nie wyznacza samodzielnie czasu początku objawu.

## Przykład rozwiązany

Fikcyjna osoba uzupełniła formularz wczoraj wieczorem, poprawiła odpowiedź dziś o 08:15 bez połączenia, a serwer zapisał następną wersję o 09:00. Formularz powiązano z wizytą o 14:00 tego dnia. Dla tej wersji **`authored` = 08:15**, **`meta.lastUpdated` = 09:00**, a **`encounter`** wskazuje wizytę o 14:00. Różnica 45 minut nie mówi, jak długo trwał wywiad.

## Zrób samodzielnie

Wszystkie godziny na kartach należą do tej samej daty i strefy.

| Karta | Ostatnia znana zmiana przez użytkownika | Zapis wersji na serwerze | Wizyta powiązana |
| --- | --- | --- | --- |
| A | 10:20, poprawiono odpowiedź | 10:50 | 11:30 |
| B | 10:20, zmieniono status formularza | 12:00 | 09:30 |
| C | nie podano | 12:00 | 09:30 |

1. Uzupełnij `authored` i `meta.lastUpdated` dla A i B. W której karcie większa jest różnica czasu?
2. Czy w B odpowiedź musiała się zmienić podczas wizyty?
3. Co można zapisać w C o czasie zmiany odpowiedzi?

## Odpowiedź i uzasadnienie

1. **A: 10:20 i 10:50, odstęp 30 min. B: 10:20 i 12:00, odstęp 100 min.** W B jest większy; zmiana stanu formularza również może zmienić `authored`.
2. **Nie.** Karta B wskazuje na powiązanie z wizytą o 09:30, a znana zmiana nastąpiła o 10:20. Sam odsyłacz nie jest znacznikiem czasu odpowiedzi.
3. **Nie podano czasu zmiany odpowiedzi przez użytkownika.** Wiadomo jedynie, że wersja na serwerze ma znacznik 12:00. Nie wstawiamy go w miejsce brakującego `authored`.

Źródło: [HL7 FHIR R5, definicje QuestionnaireResponse.authored i encounter](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.authored).
