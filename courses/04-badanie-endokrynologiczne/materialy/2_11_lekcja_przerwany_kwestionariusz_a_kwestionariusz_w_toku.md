# 2.11. Niepełny kwestionariusz: w toku czy porzucony?

## Cel
Po lekcji przypiszesz fikcyjnemu zapisowi wywiadu status FHIR R5 na podstawie tego, co wiadomo o dalszym uzupełnianiu, a nie samej liczby pól z odpowiedzią.

## Teoria
`QuestionnaireResponse.status` opisuje stan odpowiedzi na formularz. `in-progress` oznacza, że formularz jest częściowo wypełniony i oczekuje się dalszych zmian. `stopped` oznacza, że częściowo wypełniony formularz został porzucony i nie będzie dalej zmieniany. `completed` oznacza, że treść odpowiedzi została uznana za ostateczną. `amended` służy do oznaczenia późniejszej zmiany lub uzupełnienia zapisu po wcześniejszym oznaczeniu go jako `completed`. `entered-in-error` oznacza unieważnienie błędnie wprowadzonego rekordu. Żaden z tych statusów nie zastępuje odpowiedzi na pytanie o objaw.

## Rozwiązany przykład
W fikcyjnym formularzu wywiadu zapisano 4 z 7 odpowiedzi. Osoba prowadząca zrobiła przerwę i wróci do reszty pytań podczas tej samej pracy nad formularzem. Status to `in-progress`. W innym formularzu zapisano też 4 z 7 odpowiedzi, ale zrezygnowano z dalszego wypełniania tego rekordu. Status to `stopped`. Liczba odpowiedzi jest identyczna; różni się to, czy są oczekiwane następne zmiany.

## Ćwiczenie samodzielne
Określ status trzech fikcyjnych rekordów:
1. Formularz ma komplet odpowiedzi, ale prowadząca zapisała wersję roboczą i zamierza skorygować część zapisów przed oznaczeniem treści jako ostatecznej.
2. Drugi formularz oznaczono jako ostateczny. Później poprawiono błędnie przepisaną godzinę, zachowując ten sam rekord.
3. Trzeci rekord utworzono przez pomyłkę dla innej fikcyjnej osoby i został unieważniony.

W pierwszym przypadku załóż, że pozostają pytania wymagające doprecyzowania, mimo że każde pole ma już jakiś wpis. Czy brak ostatecznej odpowiedzi na pytanie można raportować jako „nie”?

## Odpowiedź i uzasadnienie
1. **`in-progress`**: formularz nie jest ukończonym zapisem, doprecyzowanie nadal trwa. Wypełnienie pól nie oznacza, że treść uznano za ostateczną.
2. **`amended`**: to późniejsza poprawka po oznaczeniu `completed`.
3. **`entered-in-error`**: zapis był błędny jako rekord i został unieważniony, a nie tylko porzucony.

Brak rozstrzygniętej odpowiedzi nie jest wynikiem przeczącym. W podsumowaniu zachowaj rozróżnienie między stanem formularza a treścią odpowiedzi.

Źródło: [HL7 FHIR R5, Questionnaire Response Status](https://hl7.org/fhir/R5/codesystem-questionnaire-answers-status.html). Przykłady uczą dokumentacji, nie interpretacji klinicznej.
