# 12.1. Kto zgłosił problem, a kto wpisał go do rekordu?

**Cel:** po migracji fikcyjnego wpisu dotyczącego dolegliwości oddechowej odtworzysz źródło twierdzenia i osobę wprowadzającą dane, bez dopisywania potwierdzenia klinicznego.

## Teoria

W FHIR R4 wpis `Condition` może wskazywać osobno `asserter` (źródło twierdzenia) oraz `recorder` (osobę, która wpisała informację). Opublikowane mapowanie HL7 z R4 do R5 przenosi te role do osobnych pozycji `Condition.participant`: odpowiednio `author` i `enterer`. W R5 `participant.actor` mówi, kto brał udział, a opcjonalne `participant.function` opisuje jego rolę. W tym mapowaniu znaczenie wynika z pary aktor–rola, a nie z kolejności wierszy. Rola nie stwierdza, czy dolegliwość została zweryfikowana; za to odpowiada odrębne `verificationStatus`, jeśli je zapisano.

## Rozwiązany przykład

W fikcyjnym R4 opiekun O1 jest wskazany jako źródło informacji o kaszlu, a pracownik P2 jako osoba wprowadzająca wpis. Po migracji widzimy w tej kolejności: P2 z rolą `enterer`, potem O1 z rolą `author`. Zwrócone dane zachowują oba znaczenia mimo innej kolejności. Zdanie do dokumentacji: „Źródło informacji: O1. Wpis wprowadził P2. W tym fragmencie nie podano stanu weryfikacji”. Sam udział pracownika P2 nie zmienia zgłoszenia w rozpoznanie.

## Ćwiczenie samodzielne

Porównaj trzy fikcyjne warianty tego samego fragmentu. W A widzisz P3 jako `author` i w osobnej pozycji P3 jako `enterer`. W B widzisz P3 jako `author` i P4 bez funkcji. W C widzisz P3 jako `author` i P4 jako `enterer`. Zapisz dla każdego, kto dostarczył twierdzenie i kto wprowadził dane. W którym wariancie eksport zachował dwie role jednej osoby? Czy możesz z któregokolwiek fragmentu wywnioskować, że stan zweryfikowano?

## Odpowiedź i uzasadnienie

- A: P3 pełni obie role. Usunięcie jednej pozycji tylko dlatego, że aktor się powtarza, zgubiłoby informację.
- B: źródło to P3; osoby wprowadzającej dane nie da się ustalić z fragmentu. Sam udział P4 nie określa jego funkcji.
- C: źródło to P3, wpis wprowadził P4. Układ wierszy nie jest osią czasu.
- Żaden fragment nie zawiera informacji o statusie weryfikacji. Nie należy go dopisywać na podstawie ról ani interpretować braku jako zaprzeczenia.

To ćwiczenie z czytania danych, nie z rozpoznawania przyczyn kaszlu. Identyfikatory są fikcyjne, fragmenty pomijają pola niezwiązane z zadaniem.

**Źródła:** [HL7 FHIR R5: definicje pól Condition](https://hl7.org/fhir/R5/condition-definitions.html#Condition.participant), [HL7: mapowanie Condition R4 → R5](https://hl7.org/fhir/extensions/StructureMap-Condition4to5.json.html).
