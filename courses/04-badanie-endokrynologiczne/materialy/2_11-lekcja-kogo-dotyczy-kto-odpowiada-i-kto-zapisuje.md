# 2.11. Kogo dotyczy odpowiedź, kto jej udzielił i kto ją zapisał?

**Cel:** rozdziel trzy role w fikcyjnym formularzu wywiadu i nie domyślaj się brakującego źródła odpowiedzi.

## Teoria

W HL7 FHIR R5 `QuestionnaireResponse.subject` mówi, kogo lub czego dotyczą odpowiedzi, `source` wskazuje, kto ich udzielił, a `author` opisuje, kto je odebrał i zapisał. Role mogą zbiegać się w jednej osobie, ale nie zawsze. Urządzenie użyte tylko jako klawiatura lub ekran nie staje się źródłem odpowiedzi. Jeżeli źródła nie zapisano, sam fakt, że formularz dotyczy danej osoby, nie pozwala uznać jej za autora odpowiedzi.

## Rozwiązany przykład

Ćwiczeniowy wywiad dotyczy osoby P. Odpowiedź „notatki zwykle robiono wieczorem” podaje opiekunka O. Pracownik W odbiera tę odpowiedź i sam wpisuje ją do formularza na tablecie. Przypisanie: `subject` = P, `source` = O, `author` = W. Tablet jest narzędziem zapisu, nie rozmówcą.

## Ćwiczenie samodzielne

1. Osoba K wypełnia formularz sama, o sobie; sama zapisuje własne odpowiedzi do systemu. Wskaż role.
2. Drugi wywiad dotyczy osoby R. Wiadomo, że pracownik Z odebrał i zapisał treść, lecz nie zapisano, od kogo ją usłyszał. Jak opiszesz role? Czy tekst „nie pamiętam” pozwala przypisać źródło?
3. W obu przypadkach użyto tego samego tabletu. Czy zmienia to któryś z wniosków?

## Odpowiedź i uzasadnienie

W pierwszym przypadku K jest osobą opisywaną, odpowiadającą i zapisującą. W drugim `subject` = R, `author` = Z, a `source` pozostaje nieustalone w tym zapisie; treść odpowiedzi tego nie rozstrzyga. Wspólny tablet nie dowodzi wspólnego źródła ani autorstwa. Zestaw pozwala ćwiczyć pochodzenie informacji, ale nie ocenia jej prawdziwości ani decyzji klinicznych.

Źródło: [HL7 FHIR R5, QuestionnaireResponse: Detailed Descriptions](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.source).
