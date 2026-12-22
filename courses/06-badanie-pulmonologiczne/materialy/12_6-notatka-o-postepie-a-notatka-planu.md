# 12.6 · Notatka o postępie działania a notatka o całym planie

**Cel:** przypiszesz notatkę do właściwego poziomu planu i odróżnisz komentarz od osobnego zapisu wykonania.

## Teoria

W HL7 FHIR R5 plan opieki (`CarePlan`) może zawierać kilka działań. `CarePlan.activity.progress` przechowuje notatki o przebiegu konkretnego działania, np. o trudnościach lub postępie. `CarePlan.note` służy do uwag ogólnych, których nie zapisano w bardziej odpowiednim polu. W obu wypadkach jest to adnotacja, ale jej położenie mówi, czego dotyczy.

Samo pole `progress` nie tworzy osobnego rekordu zdarzenia. Wykonane działanie można zapisać osobno, np. jako `Procedure`, a w `CarePlan.activity.performedActivity` wskazać ten zapis. Komentarz o postępie nie jest też miejscem na specyfikację przyszłego działania.

## Rozwiązany przykład

Plan demonstracyjny ma dwa działania: omówienie fikcyjnej karty obserwacji i przegląd materiału edukacyjnego.

- „Na próbnej karcie pominięto pole godziny” dotyczy omówienia karty: umieść je w `progress` tylko tego działania.
- „Plan ma kopię roboczą z komentarzami do obu części” to ogólna uwaga o planie: użyj `CarePlan.note`, jeśli nie ma bardziej właściwego pola.
- Jeśli przegląd materiału ma już osobny rekord wykonanego zdarzenia, jego odsyłacz należy do `performedActivity` przy przeglądzie. Nie przypisuj go do omówienia karty.

## Zadanie

W fikcyjnym planie A oznacza ćwiczenie z dzienniczkiem, a B przegląd instrukcji. Otrzymujesz: (1) „W B nie sprawdzono jeszcze ostatniej strony”; (2) „Wersję szkoleniową całego planu oznaczono jako roboczą w scenariuszu”, bez zmiany jego pola statusu; (3) odsyłacz do zapisu wykonanego ćwiczenia A. Wskaż miejsca dla wszystkich trzech informacji. Czy z braku notatki `progress` przy A wynika, że ćwiczenie się nie odbyło?

## Odpowiedź i uzasadnienie

1. `activity[B].progress`: komentarz dotyczy tylko przeglądu instrukcji.
2. `CarePlan.note`: to uwaga o planie jako całości; adnotacja nie zastępuje formalnego pola `status`.
3. `activity[A].performedActivity`: odsyłacz dotyczy zapisu wykonanego ćwiczenia A. Brak `progress` przy A oznacza tylko brak takiej adnotacji. Nie przeczy zdarzeniu opisanemu w powiązanym rekordzie.

Źródło: [HL7 FHIR R5, CarePlan: performedActivity, progress i note](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.activity.progress). Dane są fikcyjne. Lekcja dotyczy dokumentowania, nie wskazań medycznych.
