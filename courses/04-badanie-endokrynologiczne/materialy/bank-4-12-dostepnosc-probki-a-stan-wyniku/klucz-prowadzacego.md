# Klucz dla prowadzącego: stan próbki a stan obserwacji

**Maksimum: 8 pkt.**

1. **4 pkt:** A: `Specimen.status = unavailable`, `Observation.status = final`; B: `Specimen.status = available`, `Observation.status = preliminary`. Po 1 pkt za każdą poprawną parę pola i wartości.
2. **2 pkt:** C ma `Observation.status = final` (1 pkt). Nie podano stanu próbki, więc nie przypisujemy jej `available` ani `unavailable` (1 pkt).
3. **2 pkt:** pierwsze zdanie jest nieuzasadnione, bo aktualna niedostępność próbki nie potwierdza błędu zapisanej obserwacji (1 pkt). Drugie jest błędne, bo dostępność próbki nie aktualizuje statusu wyniku; w karcie jest on wstępny (1 pkt).

Oceniaj rozumienie dwóch rekordów, nie decyzje o jakości klinicznej oznaczenia.

HL7 FHIR R5: [Specimen.status](https://hl7.org/fhir/R5/specimen-definitions.html#Specimen.status) i [Observation.status](https://hl7.org/fhir/R5/observation-definitions.html#Observation.status).
