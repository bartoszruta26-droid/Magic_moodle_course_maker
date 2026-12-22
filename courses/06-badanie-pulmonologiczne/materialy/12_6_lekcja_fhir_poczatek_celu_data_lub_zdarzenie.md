# 12.6. Od którego momentu realizujemy cel, a do kiedy go sprawdzamy?

## Cel
Po tej lekcji rozdzielisz w fikcyjnym zapisie organizacji opieki datę lub zdarzenie rozpoczęcia celu od terminu jego osiągnięcia i od daty zmiany statusu.

## Teoria
FHIR R5 pozwala opisać początek realizacji celu na dwa sposoby: jako datę (`Goal.startDate`) albo jako zdarzenie (`Goal.startCodeableConcept`). To dwa warianty jednego pola `start[x]`, a nie dwa pola do jednoczesnego wypełnienia. Termin dla określonego kryterium celu znajduje się w `Goal.target.due[x]`. `Goal.statusDate` oznacza datę odnotowanej zmiany statusu celu, nie automatycznie jego początek ani termin. Opis zaplanowanego początku nie dowodzi, że podjęto działanie.

## Przykład rozwiązany
W fikcyjnym rejestrze 5 maja zaakceptowano cel „uczestnik potrafi znaleźć instrukcję kontaktu z zespołem”. Realizację zaplanowano po zakończeniu spotkania organizacyjnego, którego daty jeszcze nie ustalono. Termin uzgodniono na 20 maja. Zapis: jako `startCodeableConcept` opis zdarzenia „zakończenie spotkania organizacyjnego”, jako `target.dueDate` 20 maja, a jako `statusDate` 5 maja, jeśli tego dnia status rzeczywiście zmieniono na „zaakceptowany”. Nie wpisujemy 5 maja jako daty rozpoczęcia i nie zgadujemy terminu spotkania.

## Zadanie
Fikcyjny cel „uczestnik poprawnie wskazuje miejsce zgłoszenia pytania” zaakceptowano 10 czerwca. Zgodnie z planem realizacja zaczyna się 12 czerwca, a termin kryterium to 21 czerwca. Których trzech pól użyjesz? Czy zapis wystarczy, żeby uznać, że rozmowa z zespołem odbyła się 12 czerwca?

## Odpowiedź i uzasadnienie
`statusDate` to 10 czerwca, `startDate` to 12 czerwca, a `target.dueDate` to 21 czerwca. Nie używamy równocześnie `startCodeableConcept`: tu start podano datą. Rozmowa 12 czerwca nie jest potwierdzona; do jej stwierdzenia potrzeba odrębnego zapisu wykonania. Przykład dotyczy dokumentacji, nie decyzji o leczeniu.

Źródło: [HL7 FHIR R5: definicje pól Goal](https://hl7.org/fhir/R5/goal-definitions.html).
