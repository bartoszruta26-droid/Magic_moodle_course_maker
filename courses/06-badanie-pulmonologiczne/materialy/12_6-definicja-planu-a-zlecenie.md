# 12.6. Protokół, według którego powstał plan, nie jest zleceniem

**Cel:** rozpoznać w zapisie planu opieki, które pole wskazuje definicję, a które konkretne zlecenie.

## Teoria
W FHIR R5 plan `CarePlan` może wskazywać przez `instantiatesCanonical` definicję wyrażoną w FHIR, np. `PlanDefinition`. Pole `instantiatesUri` służy do wskazania definicji utrzymywanej poza tym mechanizmem. Oba pola dokumentują, że plan stosuje wskazaną definicję w całości lub części, ale nie podają automatycznie, które kroki wykonano. Pole `basedOn` może wskazywać konkretne zlecenie `ServiceRequest`, które plan realizuje. Wspólny protokół można wykorzystać w wielu odrębnych planach.

## Przykład rozwiązany
W ćwiczeniu plan A wskazuje definicję FHIR `https://example.invalid/PlanDefinition/p12` oraz zlecenie `ServiceRequest/s7`. Plan B wskazuje tę samą definicję, ale zlecenie `ServiceRequest/s8`. Adres wpisuję w `instantiatesCanonical`, a odsyłacze do s7 oraz s8 odpowiednio w `basedOn`. Wspólna definicja dokumentuje wspólny punkt odniesienia, nie jedno zlecenie ani identyczny przebieg opieki. W żadnym z tych pól nie sprawdzę, czy zadanie zakończono.

## Zadanie
Plan C ma powiązanie ze zleceniem `ServiceRequest/s9` oraz ścieżkę do instrukcji w fikcyjnym poradniku `https://example.invalid/poradnik/plan-c`. Poradnik nie jest zasobem definicji FHIR. Wybierz pole dla każdego z dwóch odsyłaczy. Czy brak `instantiatesCanonical` pozwala powiedzieć, że plan nie korzysta z żadnej instrukcji?

## Odpowiedź i uzasadnienie
Jeśli plan stosuje instrukcję z poradnika, jego adres pasuje do `instantiatesUri`; `ServiceRequest/s9` pasuje do `basedOn`. Brak odsyłacza kanonicznego nie przeczy wykorzystaniu instrukcji zewnętrznej. Nie dowodzi też, które działania wykonano. Zapis zdarzenia trzeba zweryfikować odrębnie, zamiast wnioskować z obecności planu.

Przykład dotyczy dokumentacji, nie zaleceń klinicznych. Wszystkie odsyłacze są fikcyjne. [HL7 FHIR R5: CarePlan, pola definicji i powiązania](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.instantiatesCanonical).
