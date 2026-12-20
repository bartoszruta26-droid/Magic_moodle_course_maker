# Lekcja 2.4. Informacja o zgonie a udział konkretnego stanu

**Cel:** Rozdzielisz w fikcyjnym wywiadzie informację o zgonie krewnego od informacji, czy określony stan zdrowia miał w nim udział.

Uzupełnienie [modułu 2.4](../course.md). Przykłady uczą dokumentacji relacji, nie ustalania przyczyny zgonu. A i B to umowne nazwy, nie rozpoznania.

## Teoria

Zdania „krewny miał stan A” i „krewny zmarł” mogą być oba prawdziwe, choć nie wiadomo, czy A miało udział w zgonie. Nie łączymy tych zdań w bardziej stanowczy wniosek. W HL7 FHIR R5 informacja o zgonie dotyczy krewnego i mieści się w `FamilyMemberHistory.deceased[x]`. Pole `condition.contributedToDeath` dotyczy **każdego stanu osobno**. Brak tego pola oznacza nieznany udział, a nie odpowiedź przeczącą.

## Przykład rozwiązany

Fikcyjna rozmówczyni mówi: „Wuj zmarł. Wcześniej miał stan A, ale nie znam przyczyny zgonu”. Notatka zachowuje oba fakty **według relacji**. Można zapisać `deceasedBoolean: true`, ale pominąć `contributedToDeath` przy A. Wpisanie `false` dodawałoby informację, której rozmówczyni nie podała.

## Zrób samodzielnie

Napisz po jednym zdaniu notatki. Wskaż wartość dla informacji o zgonie oraz sposób zapisu udziału A i B, jeśli występują.

1. „Ciotka zmarła. W dokumentacji, którą opisuję, A wymieniono jako czynnik przyczyniający się do zgonu. O udziale B nic nie wiem”.
2. „Krewny zmarł. Według udostępnionej informacji A wykluczono jako czynnik mający udział w zgonie”.
3. „Krewny miał A. Nie mam informacji, czy żyje”. Czy zapiszesz `deceasedBoolean: false`?

## Odpowiedź i uzasadnienie

1. **Zgon: tak. A: `true`, B: pole pominięte.** W notatce: „Według relacji o dokumentacji A miało udział; udział B nieznany”. Wniosek o A nie przechodzi automatycznie na B.
2. **Zgon: tak. A: `false`**, z zachowaniem źródła tej informacji. Tu mamy stwierdzenie o braku udziału, a nie milczenie o nim.
3. **Nie.** Nie ma podstaw do wpisania ani `true`, ani `false`; pozostaw pole zgonu niewypełnione i zachowaj relację o A. Jeżeli wiarygodność źródła jest niejasna, zachowaj ten fakt w notatce, zamiast uzupełniać brak domysłem.

**Źródło:** [HL7 FHIR R5: FamilyMemberHistory.deceased[x] i condition.contributedToDeath](https://hl7.org/fhir/R5/familymemberhistory-definitions.html#FamilyMemberHistory.condition.contributedToDeath).
