# 12.6. Kto ustalił cel, a kto go wpisał?

**Cel:** w fikcyjnej dokumentacji odróżnisz podmiot celu, osobę lub zespół odpowiedzialny za jego ustalenie oraz osobę wprowadzającą zapis.

## Teoria

W HL7 FHIR R5 `Goal.subject` wskazuje, kogo dotyczy cel. `Goal.source` wskazuje, czyj jest cel lub kto odpowiada za jego ustalenie. Osoba, która jedynie wpisała uzgodnioną treść, nie musi być źródłem celu. Jeśli dokumentacja ma wykazać jej rolę, można ją odnotować w powiązanym zasobie `Provenance`. Podmiot i źródło mogą wskazywać tę samą osobę, ale nie jest to reguła.

## Rozwiązany przykład

W fikcyjnej poradni zespół ustalił dla uczestniczki A cel „potwierdzić otrzymanie karty instrukcji”. Pracownik B tylko przepisał treść do rejestru. Podmiotem jest A, źródłem zespół, a B jest osobą wprowadzającą zapis. To, że B posługiwał się formularzem, nie dowodzi, że ustalił cel.

## Zadanie

W symulacji uczestnik K sam ustalił swój cel: „przynieść listę pytań na spotkanie edukacyjne”. Pracownica L wpisała go do rejestru. W drugim rekordzie wiadomo tylko, że L wpisała cel dotyczący K; źródła celu nie udokumentowano. Wskaż role w obu przypadkach. Czy w drugim rekordzie można automatycznie przypisać `Goal.source` pracownicy L?

## Odpowiedź i uzasadnienie

W pierwszym rekordzie K jest podmiotem i źródłem, a L osobą wprowadzającą zapis. W drugim K pozostaje podmiotem, L jest osobą wprowadzającą, a źródło celu jest nieustalone w tym wycinku. Nie przenosimy L do `Goal.source` tylko dlatego, że to jej konto utworzyło wpis.

Źródło: [HL7 FHIR R5, Goal: subject i source](https://hl7.org/fhir/R5/goal-definitions.html#Goal.source). Materiał opisuje dokumentację, nie plan opieki.
