# 12.6. Kiedy zmieniono status celu, a na kiedy wyznaczono termin?

**Cel:** przypiszesz datę obowiązywania bieżącego statusu, powód statusu i planowany termin do trzech różnych pól. Przykłady są fikcyjne i dotyczą obiegu dokumentacji, nie decyzji medycznych.

## Teoria

W HL7 FHIR R5 `Goal.statusDate` to data, od której obowiązuje bieżący status celu. `Goal.statusReason` wyjaśnia ten status. Przy terminie zapisanym jako data pole `Goal.target.dueDate` wyraża, do kiedy cel miał zostać osiągnięty. Późniejsze wprowadzenie wpisu do systemu nie zmienia automatycznie żadnej z tych dat. Aby ustalić datę wcześniejszego statusu, trzeba zajrzeć do historii, jeśli jest dostępna; bieżący rekord jej nie zastępuje.

## Rozwiązany przykład

W fikcyjnej poradni próba odbioru formularza miała się zakończyć do **18 marca**. **12 marca** cel zawieszono, bo stanowisko szkoleniowe zamknięto na czas przeprowadzki. Wpis uzupełniono **14 marca**. Zapisz: `lifecycleStatus = on-hold`, `statusDate = 12 marca`, `statusReason = zamknięcie stanowiska szkoleniowego`, `target.dueDate = 18 marca` (jeśli nie ustalono nowego terminu). Data 14 marca mówi tutaj tylko o chwili wprowadzenia informacji. Samo zawieszenie nie dowodzi wykonania ani niewykonania celu.

## Zadanie

Termin sprawdzenia fikcyjnej listy połączeń ustalono na **25 kwietnia**. **21 kwietnia** anulowano cel, ponieważ zastąpiono listę nowym ćwiczeniem. Informację przepisano do rejestru **23 kwietnia**. Przypisz trzy informacje do pól i powiedz, czy z bieżącego wpisu poznasz datę poprzedniego statusu.

## Odpowiedź i uzasadnienie

`statusDate`: **21 kwietnia**. `statusReason`: **zastąpienie listy nowym ćwiczeniem**. `target.dueDate`, jeśli zapisano historyczny termin tego celu: **25 kwietnia**. **23 kwietnia** nie jest ani datą wejścia anulowania w życie, ani planowanym terminem. Daty poprzedniego statusu nie podano; trzeba sprawdzić historię wpisu, nie zgadywać na podstawie tych trzech dat.

Źródło: [HL7 FHIR R5, Goal: definicje pól](https://hl7.org/fhir/R5/goal-definitions.html).
