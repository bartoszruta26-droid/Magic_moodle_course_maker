# Lekcja 3.11. Odpowiedzialność za wynik a wprowadzenie wpisu

**Cel:** Rozpoznasz, kto odpowiada za podaną wartość obserwacji, a kto przepisał ją do systemu. Gdy nie da się ustalić jednej z tych ról, zapiszesz to wprost.

Uzupełnienie [modułu 3.11](../course.md). Używamy wyłącznie fikcyjnych kart z pomiaru długości papierowej taśmy. Nie badamy osób i nie oceniamy żadnego wyniku klinicznego.

## Teoria

Osoba, która wprowadziła liczbę do systemu, nie musi odpowiadać za stwierdzenie, że wynik jest prawidłowo podany. Te dwie role może pełnić ta sama osoba, ale nie wynika to z samego podpisu przy wpisie.

W HL7 FHIR R5 pole `Observation.performer` wskazuje, kto odpowiada za stwierdzenie, że podana wartość jest wynikiem obserwacji. Nie jest listą osób, które wpisały liczbę. W zapisie pochodzenia danych `Provenance.agent` można osobno podać uczestnika i rodzaj jego udziału, np. `enterer` dla osoby wprowadzającej dane do systemu, w którym powstał wpis.

## Przykład rozwiązany

Na papierowej karcie widnieje 42 cm. Osoba A potwierdziła tę wartość jako wynik, a osoba B przepisała liczbę do systemu. A odpowiada za stwierdzony wynik i można ją wskazać w `Observation.performer`. B jest uczestnikiem czynności wprowadzenia danych. Sam fakt, że przy elektronicznym wpisie widnieje B, nie oznacza, że B potwierdziła wartość lub wykonała pomiar.

## Zrób samodzielnie

| Karta | Kto potwierdził wartość jako wynik? | Kto wprowadził dane? |
| --- | --- | --- |
| M1 | osoba C | osoba C |
| M2 | brak informacji | osoba D |
| M3 | osoba E | brak informacji |

1. Uzupełnij dla każdej karty dwie rubryki: „odpowiedzialność za wartość” i „wprowadzenie danych”. Nie dopisuj faktów, których nie ma w tabeli.
2. Przy M3 dopisano: „osoba F poprawiła literówkę w nazwie karty”. Czy to wystarcza do ustalenia, kto pierwotnie wprowadził wynik?

## Odpowiedź i uzasadnienie

1. **M1:** osoba C i osoba C. Obie czynności przypisano wprost tej samej osobie. **M2:** nieustalone i osoba D. Wpisanie wyniku nie dowodzi jego potwierdzenia. **M3:** osoba E i nieustalone. Potwierdzenie wartości nie dowodzi wpisania jej do systemu.
2. Nie. Poprawienie nazwy to osobna czynność. Nie można z niej wywnioskować, kto wprowadził liczbę. Zapis „nieustalone” opisuje brak informacji, a nie brak osoby pełniącej daną rolę.

**Źródła:** [HL7 FHIR R5: Observation.performer](https://hl7.org/fhir/R5/observation-definitions.html#Observation.performer), [HL7 FHIR R5: Provenance.agent](https://hl7.org/fhir/R5/provenance-definitions.html#Provenance.agent), [HL7 Terminology: enterer](https://terminology.hl7.org/en/CodeSystem-provenance-participant-type.html).
