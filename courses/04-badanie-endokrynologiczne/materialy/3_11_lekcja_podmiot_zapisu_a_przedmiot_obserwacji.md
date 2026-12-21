# 3.11. Czyj to zapis i czego bezpośrednio dotyczy obserwacja?

**Cel:** Rozróżnisz podmiot dokumentacji od osoby lub rzeczy, której bezpośrednio dotyczy obserwacja, i nie pomylisz jej z osobą wykonującą ocenę.

## Teoria

W HL7 FHIR R5 pole `Observation.subject` wskazuje podmiot, do którego przypisano obserwację, na przykład pacjenta. `Observation.focus` pozwala wskazać inny, bezpośredni przedmiot obserwacji powiązany z tym podmiotem. Pole `performer` wskazuje z kolei, kto odpowiada za odnotowaną obserwację. Te trzy role nie muszą przypadać tej samej osobie. Gdy obserwacja dotyczy bezpośrednio pacjenta, zwykle nie trzeba powtarzać go w `focus`: co obserwowano, określa kod samej obserwacji.

## Rozwiązany przykład

W fikcyjnej karcie Poli zapisano: „Opiekun poprawnie wyjaśnił, gdzie wpisze czas w papierowym dzienniczku ćwiczeniowym”. Zrozumienie instrukcji oceniła prowadząca. Podmiotem zapisu jest **Pola** (`subject`), bezpośrednim przedmiotem jest **umiejętność opiekuna**, na którego wskazuje `focus`, a za obserwację odpowiada **prowadząca** (`performer`). Nie można z niej wywnioskować, że Pola także umie prowadzić dzienniczek ani że dzienniczek został później wypełniony.

## Zadanie samodzielne

W fikcyjnej karcie Iwa prowadząca zapisuje dwie osobne obserwacje:

1. Iwo samodzielnie odróżnił datę obserwacji od daty jej zapisania.
2. Opiekunka Iwa poprawnie wskazała w przykładowym dzienniczku pole daty obserwacji.

Dla każdego zapisu wskaż `subject`, ewentualne `focus` oraz `performer`. Czy drugi zapis dowodzi, że Iwo potrafi samodzielnie wskazać to pole?

### Odpowiedź i uzasadnienie

1. **Iwo**, bez osobnego `focus`, **prowadząca**. Obserwacja dotyczy zdolności Iwa; nie ma odrębnego przedmiotu.
2. **Iwo**, **opiekunka**, **prowadząca**. Zapis znajduje się w dokumentacji Iwa, ale opisuje działanie opiekunki, nie Iwa. Dlatego nie dowodzi jego umiejętności wskazania pola. Pierwszy zapis potwierdza inne zadanie: odróżnienie dwóch dat.

To ćwiczenie dotyczy dokumentowania, nie oceny klinicznej ani doboru leczenia.

Źródło: [HL7 FHIR R5, Observation: definicje pól subject, focus i performer](https://hl7.org/fhir/R5/observation-definitions.html#Observation.focus).
