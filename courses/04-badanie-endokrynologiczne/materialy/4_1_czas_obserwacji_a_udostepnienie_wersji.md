# 4.1. Czas, którego dotyczy wynik, a czas udostępnienia jego wersji

**Cel:** odtworzyć, którą wersję fikcyjnego wyniku można było znać w chwili tworzenia zestawienia.

## Teoria

W FHIR R5 pole `Observation.effective[x]` określa czas lub okres, którego dotyczy obserwacja. Pole `Observation.issued` wskazuje, kiedy dana wersja obserwacji została udostępniona. Sprostowanie odczytu może zachować ten sam czas obserwacji i dostać późniejszą godzinę udostępnienia: samo sprostowanie nie oznacza nowego pomiaru. Do odtworzenia widoku historycznego potrzeba dowodu, która wersja była dostępna przed ustaloną godziną.

## Przykład rozwiązany

Syntetyczna obserwacja A dotyczy godziny 08:15. Wersję v1 z wartością 10 udostępniono o 09:00, a sprostowaną v2 z wartością 12 o 10:30. Zestawienie tworzone o 09:45 może użyć v1; aktualne zestawienie o 11:00 może użyć v2. W obu przypadkach odczyt dotyczy 08:15. Późniejsze sprostowanie nie było dostępne o 09:45.

## Ćwiczenie samodzielne

Fikcyjna obserwacja B dotyczy 08:20 w obu wersjach. B v1 = 2,10, udostępniona o 09:10. B v2 = 2,30, udostępniona o 10:05. Obserwacja C = 3,00 dotyczy 08:25, ale jej jedyny udostępniony zapis pochodzi z 10:15. Przyjmij, że tabela obejmuje wszystkie udostępnione wersje, godziny są tego samego dnia i w tej samej strefie, a użytkownik ma dostęp do nich po udostępnieniu.

1. Co można było odczytać z B i C o 09:30?
2. Jakie najnowsze wartości obu obserwacji były dostępne o 10:20?
3. Czy wiersz C ma wejść do odtwarzanego widoku z 09:30 tylko dlatego, że pomiar ma czas 08:25?

## Odpowiedź i uzasadnienie

O 09:30 dostępna była B v1 = 2,10, a C jeszcze nie była dostępna. Brak wyniku C nie oznacza zera. O 10:20 dostępne były już B v2 = 2,30 i C = 3,00. Wiersz C nie wchodzi do odtwarzanego widoku z 09:30: czas 08:25 dotyczy obserwacji, a 10:15 udostępnienia. Żeby historyczne zestawienie było odtwarzalne, zapisz moment graniczny, identyfikatory oraz użyte wersje.

Wartości nie mają jednostek ani progów klinicznych. Ćwiczenie dotyczy pochodzenia danych, nie diagnozy.

Źródło: [HL7 FHIR R5, Observation – definicje pól](https://hl7.org/fhir/R5/observation-definitions.html).
