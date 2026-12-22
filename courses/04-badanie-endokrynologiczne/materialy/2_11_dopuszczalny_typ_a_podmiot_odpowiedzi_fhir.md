# 2.11. Dopuszczalny typ podmiotu to nie wskazanie podmiotu

**Cel:** sprawdzisz, czy fikcyjna odpowiedź pasuje do typów podmiotów zadeklarowanych w formularzu, i rozpoznasz brak informacji o konkretnym podmiocie.

## Teoria

W FHIR R5 pole **Questionnaire.subjectType** wymienia dopuszczalne typy zasobów, których mogą dotyczyć odpowiedzi. Pole **QuestionnaireResponse.subject** wskazuje konkretny zasób, do którego odnoszą się odpowiedzi. Jeśli formularz deklaruje typy, wskazany zasób musi należeć do jednego z nich. Pusta lista typów nie dodaje ograniczenia w bazowym R5, ale nie identyfikuje podmiotu. Osoba przekazująca informację może być inna niż podmiot odpowiedzi.

## Rozwiązany przykład

W fikcyjnym formularzu wywiadu lista typów zawiera tylko `Patient`. Jeżeli `subject` wskazuje szkoleniowy rekord `Patient/przyklad-1`, typ się zgadza, nawet gdy informacji udziela opiekun. Gdyby `subject` wskazywał `RelatedPerson/przyklad-2` tylko dlatego, że ta osoba rozmawiała z prowadzącym, typ nie zgadzałby się z formularzem, a odpowiedzi zostałyby powiązane z niewłaściwą rolą.

## Samodzielna praktyka

W fikcyjnym formularzu A lista `subjectType` zawiera `Patient` i `Group`. Odpowiedź A1 wskazuje `Group/grupa-szkoleniowa`, a A2 nie zawiera `subject`. Odpowiedź B1 odnosi się do formularza B, który nie deklaruje `subjectType`, i wskazuje `Device/model-szkoleniowy`. Dla każdego wpisu odpowiedz: czy można potwierdzić zgodność typu i czy wskazano konkretny podmiot? Czy w A2 wolno dopisać grupę na podstawie samej listy?

## Odpowiedź i uzasadnienie

A1 wskazuje konkretną grupę i jej typ jest dopuszczony. A2 nie wskazuje podmiotu; w bazowym R5 pole odpowiedzi jest opcjonalne, ale ten brak nie pozwala przypisać grupy ani osoby. B1 wskazuje konkretny model urządzenia; formularz B nie ogranicza typu, więc na podstawie tego pola nie ma konfliktu. Nie przesądza to poprawności całej odpowiedzi ani jej zgodności z ewentualnym profilem lokalnym. W A2 trzeba odnotować brak, nie zgadywać zasobu.

Źródła: [HL7 FHIR R5, Questionnaire.subjectType](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.subjectType) i [QuestionnaireResponse.subject](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.subject). Wszystkie identyfikatory są fikcyjne.
