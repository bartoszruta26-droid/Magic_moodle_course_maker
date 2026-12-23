# 2.11. Poprawiony formularz a formularz unieważniony

**Cel:** Rozpoznasz, który wpis jest poprawioną odpowiedzią po zakończeniu wywiadu, a którego nie wolno włączać do podsumowania odpowiedzi.

## Teoria

W HL7 FHIR R5 status `completed` oznacza, że zawartość formularza odpowiedzi jest uznana za ostateczną. `amended` oznacza zmianę lub uzupełnienie po wcześniejszym oznaczeniu formularza jako ukończonego. `entered-in-error` oznacza wpis wprowadzony błędnie i unieważniony. Można go zobaczyć w szkolnym wyciągu historii, ale nie powinien zasilać podsumowania odpowiedzi jako prawidłowy zapis. `stopped` dotyczy porzuconego formularza częściowego, którego nie kontynuuje się. Żaden z tych statusów nie zastępuje odczytu tego, co rozmówca powiedział.

## Przykład rozwiązany

W fikcyjnym formularzu szkolnym Q1 po zakończeniu wywiadu doprecyzowano, kto podał notatkę o terminie. Formularz ma status `amended`: przy podsumowaniu korzystamy z bieżącej, poprawionej treści i odnotowujemy korektę. Drugi wpis Q2 powstał w niewłaściwej kartotece ćwiczeniowej i oznaczono go `entered-in-error`. Nawet jeżeli nadal widać w nim zaznaczoną odpowiedź, nie traktujemy jej jako odpowiedzi z prawidłowego wywiadu.

## Ćwiczenie samodzielne

Zespół porządkuje trzy fikcyjne przypadki. R1 był zakończony, po czym dopisano sprostowanie godziny rozmowy. R2 przypadkowo połączono z nieodpowiednią kartą szkolną i unieważniono. R3 zawiera dwa częściowe wpisy, ale formularz porzucono. Wybierz właściwy status każdego rekordu i napisz, które informacje mogą trafić do podsumowania zakończonych formularzy. Czy wyłączenie R2 oznacza odpowiedź „nie”?

## Odpowiedź i uzasadnienie

- **R1 — `amended`:** poprawiony formularz po zakończeniu. W podsumowaniu podaj treść po sprostowaniu i oznacz, że była korekta.
- **R2 — `entered-in-error`:** nie licz jego odpowiedzi; wyłączenie nie jest odpowiedzią „nie”.
- **R3 — `stopped`:** nie traktuj jako zakończonego formularza. Jeżeli raport dotyczy też przypadków przerwanych, opisz go oddzielnie i nie dopisuj odpowiedzi do pustych pól.

Źródła: [HL7 FHIR R5, statusy QuestionnaireResponse](https://hl7.org/fhir/R5/codesystem-questionnaire-answers-status.html) i [definicja pola status](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.status). Dane są fikcyjne; ćwiczenie nie dotyczy rozpoznania ani edycji prawdziwej dokumentacji.
