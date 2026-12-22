# 12.6. Spotkanie dotyczące planu nie jest datą wykonania działania

**Cel:** rozdzielisz w fikcyjnym przekazaniu opieki kontakt związany z powstaniem planu od kontaktu i daty zapisanych przy wykonanym działaniu.

## Teoria

W FHIR R5 **CarePlan.encounter** odsyła do kontaktu, podczas którego utworzono plan albo z którym utworzenie zapisu jest ściśle związane. Działania z planu mogą zostać wykonane podczas innych kontaktów. W zapisie działania typu **Procedure** pole `encounter` wskazuje kontakt kontekstowy, natomiast `occurrence[x]` opisuje, kiedy działanie miało lub ma miejsce jako zdarzenie. Sam identyfikator kontaktu nie jest potwierdzeniem wykonania.

## Rozwiązany przykład

W fikcyjnym przekazaniu opieki plan ma `encounter = Encounter/plan-A`. Rekord przeprowadzonego instruktażu wskazuje `encounter = Encounter/instruktaz-B` i podaje datę zdarzenia 14 stycznia. W notatce zapisujemy: „Plan powiązano z kontaktem A; instruktaż odnotowano 14 stycznia w zapisie powiązanym z kontaktem B”. Nie kopiujemy A do zapisu instruktażu tylko po to, żeby rekordy miały ten sam identyfikator.

## Samodzielna praktyka

W karcie szkoleniowej C plan wskazuje kontakt C1. Dla rozmowy edukacyjnej D odnotowano sam kontakt D1, ale skrót nie pokazuje statusu ani daty zdarzenia. W karcie E plan i zapis rozmowy wskazują ten sam kontakt E1, a opis rozmowy nie ma daty zdarzenia. Czy rozbieżność C1/D1 sama dowodzi błędu? Czy zgodność E1 pozwala wstawić datę kontaktu jako datę wykonania? Co sprawdzisz przed przekazaniem informacji o wykonaniu?

## Odpowiedź i uzasadnienie

Różne kontakty nie dowodzą błędu, bo tworzenie planu i przeprowadzenie działania mogą należeć do różnych spotkań. Zgodność identyfikatora też nie wystarcza do ustalenia daty wykonania. Trzeba sprawdzić pełny zapis działania, jego status i pole czasu zdarzenia; jeśli daty w nim nie ma, nie odtwarzamy jej automatycznie z kontaktu. W skrócie przekazania można wskazać znane powiązania i zaznaczyć, czego nie potwierdzono.

Źródła: [HL7 FHIR R5, CarePlan.encounter](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.encounter) oraz [Procedure.encounter i occurrence[x]](https://hl7.org/fhir/R5/procedure-definitions.html#Procedure.encounter). Wszystkie identyfikatory są fikcyjne. Karta dotyczy dokumentacji, nie decyzji klinicznych.
