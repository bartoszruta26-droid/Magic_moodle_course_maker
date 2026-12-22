# 2.11 · Instrukcja wywiadu nie jest pytaniem

**Cel:** rozdzielisz w fikcyjnym formularzu FHIR R5 tekst wyświetlany uczestnikowi od elementu, który ma zapisać odpowiedź.

## Teoria

Element `Questionnaire.item.type = display` wyświetla informację. Nie służy do przyjmowania odpowiedzi i nie może mieć elementów potomnych (`que-1c`). Nie ustawia się dla niego `required` ani `repeats` (`que-6)). Jeśli chcesz połączyć tekst objaśniający z pytaniem, dodaj obok siebie osobne elementy, np. instrukcję `display` i pytanie `string`, we wspólnej grupie. To, że instrukcja ma własny `linkId`, nie zamienia jej w pole odpowiedzi.

## Przykład rozwiązany

Makieta zawiera napis „Podaj krótki opis samopoczucia według własnych słów” oraz pole, w którym można wpisać odpowiedź. Napis jest elementem `display`; pole jest osobnym pytaniem typu `string`. Wymagalność, jeśli projekt ją przewiduje, przypisuje się pytaniu, nie instrukcji. Odczyt samego napisu nie jest informacją o samopoczuciu.

## Ćwiczenie samodzielne

Zespół buduje grupę „Przebieg rozmowy”. W środku umieszcza instrukcję typu `display` z `required=true`. Jako jej dziecko dodaje pytanie „Opis w jednym zdaniu”. Na końcu eksport zapisuje treść instrukcji jako rzekomą odpowiedź. Wskaż dwie poprawki struktury oraz jedno wymaganie dotyczące zapisu treści.

## Odpowiedź i uzasadnienie

1. Usuń `required` z instrukcji `display`. Jeśli odpowiedź na pytanie ma być wymagana, ustaw to przy pytaniu.
2. Przenieś pytanie do tej samej grupy co instrukcja, ale jako osobny element, nie dziecko `display`.
3. Pole odpowiedzi ma zawierać tylko treść odpowiedzi na pytanie. Tekst instrukcji można pokazać jako kontekst, ale nie wpisuj go w miejsce wypowiedzi rozmówcy. Brak odpowiedzi pozostaje brakiem, nie potwierdzeniem przeczytania instrukcji.

Źródła: [HL7 FHIR R5, typy elementów Questionnaire](https://hl7.org/fhir/R5/codesystem-item-type.html) oraz [definicje i reguły Questionnaire](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item).
