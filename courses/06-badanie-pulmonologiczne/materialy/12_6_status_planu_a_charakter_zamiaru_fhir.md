# 12.6 · Co mówi status planu, a co charakter zamiaru?

**Cel:** w fikcyjnej karcie opieki odróżnisz stan rekordu planu od jego roli w obiegu dokumentów. Ćwiczenie nie dotyczy postępowania z pacjentem.

## Teoria

FHIR R5 rozdziela dwa pytania. `CarePlan.status` opisuje stan planu, np. szkic, aktywny lub zakończony. `CarePlan.intent` określa charakter zamiaru lub poziom umocowania w obiegu, np. propozycja, plan lub zlecenie. Te pola nie zastępują się. W szczególności etykieta „aktywny” nie zamienia propozycji w zlecenie, a odczyt `intent = order` sam w sobie nie mówi, czy dany rekord nie jest jeszcze szkicem. Osobno szukaj dowodu wykonania działania.

## Przykład rozwiązany

W fikcyjnym obiegu dokumentów karta A ma `status = active` i `intent = proposal`. Karta jest aktywna **jako propozycja**, ale nie oznaczaj jej jako zlecenia. Karta B ma `status = draft` i `intent = order`: ma charakter zlecenia, lecz nie należy opisywać jej jako aktywnej. Żadna karta nie zawiera potwierdzenia, że działanie już wykonano.

## Ćwiczenie samodzielne

- K: `status = active`, `intent = plan`.
- L: `status = active`, `intent = order`.
- M: w udostępnionym fragmencie widać tylko `status = active`.

Napisz po jednym zdaniu do podsumowania każdej karty. Które pole odróżnia K i L? Czy z M można przepisać `intent = order` albo zaznaczyć dokument jako wykonany?

## Odpowiedź i uzasadnienie

K to aktywny plan, L to aktywny rekord o charakterze zlecenia; różni je `intent`, nie `status`. Dla M zapisz „w podglądzie status aktywny, charakter zamiaru nieudostępniony”. Nie przepisuj wartości z L. Pełny zasób FHIR R5 wymaga obu pól, a niepełny podgląd nie pokazuje, czy pole rzeczywiście pominięto w źródle. Status aktywny nie jest potwierdzeniem wykonania. Jeśli dokument ma stanowić podstawę działania, sprawdza się pełny rekord i właściwą procedurę zamiast zgadywać jego uprawnienia z fragmentu.

Źródło: [HL7 FHIR R5, CarePlan.status i CarePlan.intent](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.status).
