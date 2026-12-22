# 12.6. Kiedy zapisano plan, a jakiego okresu dotyczy?

**Cel:** w dokumentacji FHIR R5 odróżnisz datę pierwszego zapisu planu od okresu jego obowiązywania lub planowanego obowiązywania. Nie wywnioskujesz daty wykonania działania z samego okresu.

## Teoria

Pole **CarePlan.created** informuje, kiedy zapis planu został po raz pierwszy utworzony, niekoniecznie kiedy wydano decyzję o planie. **CarePlan.period** określa, w jakim okresie plan obowiązywał albo miał obowiązywać. Daty mogą być różne: dokument można założyć przed początkiem planowanego okresu, a informacje o wcześniej rozpoczętym planie można wpisać później. Oba pola są opcjonalne w bazowym R5. Jeśli w pełnym rekordzie nie ma okresu, sama data utworzenia nie zastępuje jego początku. Faktycznie wykonane działanie trzeba zweryfikować w jego dokumentacji.

## Rozwiązany przykład

W fikcyjnej karcie przekazania planu A odczytano: `created = 2027-01-03`, `period.start = 2027-01-10`, `period.end = 2027-01-24`. Poprawne podsumowanie: „Zapis utworzono 3 stycznia; plan obejmuje okres od 10 do 24 stycznia”. Nie zapisujemy „pierwsze spotkanie odbyło się 10 stycznia”: w tym zestawie nie ma informacji o żadnym spotkaniu. Nie liczymy też czasu oczekiwania na podstawie tych dwóch dat.

## Samodzielna praktyka

W fikcyjnym planie B `created = 2027-02-10`, a `period.start = 2027-02-07`. W planie C `created = 2027-02-07`, ale pełny rekord nie zawiera `period`. W obu kartach nie ma danych o wykonaniu działań. Wskaż plan, dla którego 7 lutego jest początkiem zapisanego okresu. Czy wcześniejsza data początku w B sama w sobie dowodzi błędu? Co podasz w polu „pierwsze zrealizowane spotkanie”?

## Odpowiedź i uzasadnienie

B ma udokumentowany początek okresu 7 lutego, a zapis utworzono 10 lutego. To różne informacje, więc ich kolejność sama nie dowodzi błędu. W C 7 lutego oznacza wyłącznie utworzenie zapisu; daty początku okresu nie znamy. W obu kartach „pierwsze zrealizowane spotkanie” pozostawiamy jako nieustalone w tym zestawie i sprawdzamy zapis zdarzenia, jeśli jest potrzebny do przekazania opieki.

Źródło: [HL7 FHIR R5, CarePlan: period i created](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.period). Daty i karty są fikcyjne. Ćwiczenie dotyczy dokumentacji, nie decyzji klinicznych.
