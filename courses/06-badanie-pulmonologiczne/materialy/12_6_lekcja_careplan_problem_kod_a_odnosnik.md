# 12.6. Ten sam problem w planie: kod czy odsyłacz?

**Cel:** wybierzesz jedną reprezentację każdego problemu, zamiast policzyć kod i odsyłacz jako dwa odrębne problemy.

## Teoria

FHIR R5 pozwala opisać problem, którym zajmuje się CarePlan, w `CarePlan.addresses`. Pole `concept` wystarcza, jeśli odpowiedni kod oddaje potrzebne znaczenie. `reference` może wskazywać konkretny zasób Condition, w którym są dodatkowe dane, np. odnotowany początek. Nie należy powielać w obu polach tego samego problemu. Plan może jednak zawierać kod jednego problemu oraz odsyłacz do innego. [HL7 FHIR R5: CarePlan.addresses](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.addresses).

## Przykład rozwiązany

W fikcyjnym planie koordynacji opis „trudność w realizacji planu” i rekord `Condition/fik-1` oznaczają **ten sam** zarejestrowany problem. Dalsza koordynacja potrzebuje udokumentowanej daty jego początku, dostępnej w rekordzie. Wybieramy jeden wpis `addresses.reference` do `Condition/fik-1`. Sam opis kodowy nie daje tej daty, a dodanie go jako osobnej pozycji powiela problem.

## Ćwiczenie samodzielne

- Problem A: zapisana trudność z dojazdem do ośrodka; w tym ćwiczeniu wystarcza jej kod i nie ma osobnego rekordu.
- Problem B: istnieje fikcyjny rekord `Condition/fik-2` o trudności w realizacji planu wraz z informacją o początku. Potrzeba dostępu do rekordu.
- W importowanym szkicu pod „B — zapis skrócony” znajduje się kod **tego samego** problemu B, bez odrębnego zdarzenia.

1. Ile odrębnych problemów ma być w planie? Dla każdego wskaż sposób reprezentacji.
2. Co zrobisz z „B — zapis skrócony”?
3. Czy z samego kodu A można uzupełnić datę jego początku?

## Odpowiedź i uzasadnienie

1. **Dwa.** A jako `addresses.concept`, B jako osobny wpis `addresses.reference` wskazujący `Condition/fik-2`.
2. Nie dodajemy osobnej pozycji dla B. W ćwiczeniu to ta sama informacja pod inną postacią. Gdy nie wiadomo, czy dwa zapisy dotyczą jednego problemu, najpierw to wyjaśniamy, zamiast zlewać je po podobnej nazwie.
3. **Nie.** Kod nie dokumentuje daty konkretnego przypadku. Bez źródła tej informacji nie dopisujemy jej do planu.

Fikcyjna dokumentacja dydaktyczna, nie rozpoznanie, wpis kliniczny ani zalecenie. [Program kursu](../course.md).
