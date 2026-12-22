# 12.6. Wersja protokołu nie jest rewizją zapisu planu

**Cel:** rozróżnić wersję definicji, na którą powołuje się plan, od wersji rekordu planu zapisanej przez serwer.

## Teoria
FHIR R5 pozwala wskazać konkretną wersję definicji za pomocą odsyłacza kanonicznego z przyrostkiem `|wersja`. W `CarePlan.instantiatesCanonical` taki przyrostek określa wersję definicji, nie numer rewizji `CarePlan`. Pole `CarePlan.meta.versionId` dotyczy wersji samego zapisu na danym serwerze. Można zaktualizować zapis planu bez zmiany definicji. Sam odsyłacz bez przyrostka nie dokumentuje konkretnej wersji użytej w przeszłości.

## Przykład rozwiązany
W fikcyjnych zapisach z tego samego serwera i tego samego planu dwa odczyty mają `meta.versionId=v7` oraz `v8`. Oba wskazują tę samą definicję `https://example.invalid/PlanDefinition/p12|2.1`. Zmieniła się rewizja rekordu, nie zadeklarowana wersja definicji. Z samych identyfikatorów nie wiem, które pola planu zmieniono ani czy wykonano jakąkolwiek czynność.

## Zadanie
Dwie osoby przekazały wyciągi planów z różnych systemów. W obu widać `meta.versionId=v3`. Pierwszy wyciąg wskazuje `https://example.invalid/PlanDefinition/p12|2.1`, drugi tylko `https://example.invalid/PlanDefinition/p12`. Co jest potwierdzone w każdym wyciągu? Czy wolno przepisać wersję 2.1 do drugiego zapisu albo uznać, że oba to ta sama rewizja planu?

## Odpowiedź i uzasadnienie
Pierwszy wyciąg jawnie wskazuje definicję p12 w wersji 2.1. Drugi wskazuje samą definicję p12, lecz konkretną wersję trzeba ustalić ze źródła lub wiarygodnej historii. Nie dopisuję jej przez podobieństwo odsyłacza. Identyczne `v3` na różnych serwerach nie potwierdza zgodności treści, identyfikacji planu ani tej samej historii. W raporcie zachowuję osobno źródło zapisu, identyfikator rekordu i wersję protokołu lub informację o jej braku.

To ćwiczenie o dokumentacji na fikcyjnych danych. [HL7 FHIR R5: wersje rekordów i wersje treści](https://hl7.org/fhir/R5/resource.html#versions), [CarePlan.instantiatesCanonical](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.instantiatesCanonical).
