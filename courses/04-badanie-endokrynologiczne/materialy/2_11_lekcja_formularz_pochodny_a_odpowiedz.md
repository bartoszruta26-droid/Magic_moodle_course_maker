# 2.11. Formularz wzorcowy nie zastępuje użytego formularza

**Cel:** rozdzielisz w dokumentacji pochodzenie formularza od identyfikacji formularza, na który udzielono odpowiedzi.

## Teoria

W FHIR R5 `Questionnaire.derivedFrom` może wskazywać formularz, na którym oparto aktualny formularz. Sama relacja nie zapewnia pełnej zgodności: formularz może być tylko inspirowany wzorcem albo zgodny z nim w większym zakresie. `QuestionnaireResponse.questionnaire` wskazuje formularz, który faktycznie określa pytania i ich organizację w danej odpowiedzi. Jeśli można go odczytać, struktura odpowiedzi powinna odpowiadać właśnie temu formularzowi. [HL7: Questionnaire.derivedFrom](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.derivedFrom) · [HL7: QuestionnaireResponse.questionnaire](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.questionnaire).

## Przykład rozwiązany

Fikcyjny formularz „Wywiad R” powstał na podstawie „Wzorca W”, ale dodano do niego obowiązkowe pytanie o warunki notowania. Formularz R zapisuje W jako `derivedFrom`. Odpowiedź na R wskazuje R, nie W. Odczyt samego W nie pokaże dodatkowego wymagania R.

## Ćwiczenie samodzielne

- Wzorzec **S** ma pytanie „Czy prowadzono dziennik?” z odpowiedzią tak/nie.
- Formularz **K**, pochodny od S, zachowuje to pytanie i dodaje wymagane pytanie „Ile dni odnotowano?”.
- Formularz **L**, również pochodny od S, zachowuje pierwsze pytanie, lecz dodaje opcjonalne pole tekstowe o źródle notatki.
- Zapis **R1** powstał na K; zapis **R2** na L. W eksporcie R1 nie widać liczby dni, ale jest odpowiedź na pierwsze pytanie. Nie wiadomo, czy to pełny eksport.

1. Wskaż wartość relacji pochodzenia dla K i L oraz właściwy formularz wskazywany przez R1 i R2.
2. Czy można zweryfikować kompletność R1 względem S, a brak liczby dni uznać za dopuszczalny tylko dlatego, że S nie ma tego pytania?
3. Czy relacja K → S i L → S dowodzi, że K oraz L są zamienne?

## Odpowiedź i uzasadnienie

1. **K i L: `derivedFrom` wskazuje S. R1: `questionnaire` wskazuje K; R2: `questionnaire` wskazuje L.** Litery zastępują kanoniczne adresy w ćwiczeniu.
2. **Nie.** Dla R1 trzeba odczytać K i sprawdzić, czy to pełna odpowiedź oraz jaki ma status. Z fragmentu nie rozstrzygamy, czy pole pominięto podczas wypełniania, czy dopiero podczas eksportu.
3. **Nie.** O wspólnym wzorcu mówi relacja pochodzenia, nie o zamienności. W ćwiczeniu odmienne są już dodatkowe pola i ich wymagania.

Fikcyjna dokumentacja dydaktyczna, bez danych osób ani interpretacji klinicznej. [Program kursu](../course.md).
