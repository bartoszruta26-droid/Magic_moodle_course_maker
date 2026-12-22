# 12.6. Kto odpowiada za plan, a kto dostarczył jego treść?

**Cel:** rozpiszesz role przy tworzeniu fikcyjnego planu opieki, nie myląc ich z potwierdzeniem wykonania działań.

## Teoria

W FHIR R5 `CarePlan.custodian` oznacza podmiot, któremu przypisano odpowiedzialność za plan. `CarePlan.contributor` wskazuje podmioty, które dostarczyły treść planu. `CarePlan.careTeam` odsyła do zespołu przewidzianego w planie do opieki. Podmiot odpowiedzialny może, ale nie musi być współtwórcą. Zespół może być wskazany do udziału bez dostarczenia treści. Same role nie są zapisem wykonania czynności.

Źródło: [HL7 FHIR R5, CarePlan.custodian, contributor i careTeam](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.custodian).

## Rozwiązany przykład

W fikcyjnej karcie za plan odpowiada poradnia A. Koordynatorka Z dostarczyła instrukcję organizacyjną, a zespół B ma uczestniczyć w realizacji opisanych działań. Wpisz poradnię A jako `custodian`, Z jako `contributor`, a odsyłacz do zespołu B jako `careTeam`. Na tej podstawie nie przypisuj zespołowi B autorstwa ani nie odnotowuj wykonania.

## Zadanie samodzielne

- Plan C: poradnia C odpowiada za plan i przygotowała jego część. Osoba D dostarczyła pozostałą część. W planie wskazano zespół E do dalszego udziału.
- Plan F: wiadomo jedynie, że treść dostarczyła osoba G i że przewidziano udział zespołu H. Nie ma informacji, kto odpowiada za plan.

Przypisz udokumentowane role. Czy przy C trzeba zrezygnować z jednego wpisu dotyczącego poradni C? Czy w F można wpisać osobę G jako odpowiedzialną tylko dlatego, że dostarczyła treść?

## Odpowiedź i uzasadnienie

W planie C poradnia C jest `custodian` i jednym z dwóch `contributor` (obok D). Oba wpisy są zasadne, bo opisują różne role. Zespół E jest odsyłaczem `careTeam`. W planie F osoba G pozostaje `contributor`, a zespół H `careTeam`; nie dopisuj odpowiedzialnego podmiotu bez informacji. Żadna z kart nie mówi, które działanie faktycznie wykonano.

Przykłady uczą dokumentacji. Nie zawierają danych osób ani zaleceń klinicznych.
