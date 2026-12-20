# 2.11. Wartość początkowa a odpowiedź potwierdzona w wywiadzie

**Cel:** rozróżnij wartość startową formularza, wartość zapisaną w odpowiedzi i potwierdzenie, że rozmówca sam ją podał.

## Teoria

W HL7 FHIR R5 pole `Questionnaire.item.initial` jest instrukcją dla formularza: podaje wartość do wstawienia przy pierwszym wyświetleniu. Jeśli użytkownik jej nie zmieni, wartość początkowa może znaleźć się w `QuestionnaireResponse.item.answer.value[x]` przy utworzeniu odpowiedzi. Samo odczytanie tej wartości mówi więc, co zapisano, a nie czy rozmówca wybrał ją osobiście. Zgodność z wartością początkową nie dowodzi też odwrotności: ktoś mógł ją świadomie potwierdzić. Do ustalenia przebiegu rozmowy potrzebny jest osobny wiarygodny zapis.

## Rozwiązany przykład

W fikcyjnym formularzu szkoleniowym pole „Sposób kontaktu” ma wartość początkową „portal”. W odpowiedzi zapisano `valueString: "portal"`. Bez dalszej informacji można powiedzieć „w formularzu zapisano portal”. Nie można powiedzieć „rozmówca osobiście wybrał portal” ani „pominięto pytanie”. Notatka „rozmówca potwierdził portal podczas rozmowy” dostarczyłaby innego rodzaju informacji niż sama zgodność pól.

## Zadanie

Porównaj trzy fikcyjne zapisy tego samego pytania. Wartość początkowa to zawsze „portal”.

1. A: w odpowiedzi zapisano „portal”; brak notatki.
2. B: w odpowiedzi zapisano „telefon”; brak notatki.
3. C: w odpowiedzi zapisano „portal”; notatka z wywiadu wprost mówi, że rozmówca potwierdził tę opcję.

Dla każdego przypadku zapisz jedno zdanie, które nie przypisuje rozmówcy niepotwierdzonego działania.

## Odpowiedź i uzasadnienie

1. **A:** „Zapisano portal; nie ustalono, czy został potwierdzony”. Dane są zgodne z wartością początkową, ale to nie dowód użycia domyślnej opcji ani osobistego wyboru.
2. **B:** „Zapisano telefon, inaczej niż w ustawieniu początkowym; nie wiadomo na podstawie tych pól, kto zmienił wartość”. Różnica nie identyfikuje autora zmiany.
3. **C:** „Zapisano portal; według notatki rozmówca potwierdził tę opcję”. Potwierdzenie wynika z notatki, nie z pola szablonu.

Źródła: [HL7 FHIR R5: Questionnaire.item.initial](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.initial) i [QuestionnaireResponse: zawartość odpowiedzi](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html). Przykłady są szkoleniowe, bez danych osobowych.
