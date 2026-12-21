# 2.11. Uzupełniony, przerwany czy błędnie utworzony wywiad?

**Cel:** przypiszesz status odpowiedzi na kwestionariusz zgodny z historią fikcyjnego wpisu, nie z liczbą zapisanych pól.

## Teoria

W FHIR R5 status `QuestionnaireResponse` opisuje etap życia odpowiedzi. `in-progress` oznacza częściowy zapis, w którym nadal oczekuje się zmian. `completed` oznacza, że zawartość uznano za ostateczną. `amended` oznacza zmianę po uprzednim zakończeniu. `stopped` opisuje porzucony częściowy zapis, którego już się nie uzupełnia. `entered-in-error` oznacza, że sam wpis powstał w wyniku błędu i nie powinien być traktowany jako prawidłowa odpowiedź. Status nie mówi, czy treść jest prawdziwa lub czy wystarcza do rozpoznania.

## Przykład rozwiązany

W fikcyjnym wywiadzie ćwiczeniowym uczestnik kończy formularz i zapis zostaje uznany za ostateczny. Później poprawia omyłkowo wpisany numer ćwiczenia w tym samym formularzu: po zmianie odpowiedź jest `amended`. Osobno ktoś tworzy kartę dla niewłaściwego fikcyjnego scenariusza; gdy pomyłka zostaje potwierdzona, ta karta jest `entered-in-error`. Nie zastępujemy w ten sposób prawidłowej korekty pierwszego wpisu.

## Ćwiczenie samodzielne

Oceń cztery karty. P: zapisano dwie odpowiedzi i oczekuje się dalszego uzupełnienia. Q: zapisano dwie odpowiedzi, ale zdecydowano zakończyć pracę nad tą kartą bez dalszego uzupełniania. R: odpowiedzi uznano za ostateczne, a nazajutrz dopisano pominiętą informację do tego samego zapisu. S: sprawdzenie wykazało, że kartę utworzono przez pomyłkę dla innego fikcyjnego scenariusza. Przypisz status każdej karcie i wyjaśnij różnicę między P i Q.

## Odpowiedź i uzasadnienie

P = **in-progress**, Q = **stopped**, R = **amended**, S = **entered-in-error**. P i Q mają taką samą liczbę odpowiedzi; różni je decyzja, czy nadal oczekuje się uzupełnienia. R wymaga wcześniejszego zakończenia, natomiast S dotyczy błędu istnienia wpisu w tym kontekście, a nie zwykłej aktualizacji odpowiedzi. To ćwiczenie o dokumentacji, nie interpretacja kliniczna.

Źródło: [HL7 FHIR R5, Questionnaire Response Status](https://www.hl7.org/fhir/R5/codesystem-questionnaire-answers-status.html).
