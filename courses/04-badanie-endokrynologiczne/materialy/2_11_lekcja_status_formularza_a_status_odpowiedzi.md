# 2.11. Lekcja: stan formularza i stan odpowiedzi to dwie różne informacje

**Cel:** przypisać właściwe statusy fikcyjnemu formularzowi wywiadu i zapisanej odpowiedzi bez wnioskowania o ich stanie z daty.

## Teoria

W HL7 FHIR R5 pole **Questionnaire.status** opisuje stan publikacji samego formularza. Przykładowo **active** oznacza gotowość do zwykłego użycia, a **retired** oznacza wycofanie lub zastąpienie formularza. **QuestionnaireResponse.status** opisuje osobno stan wypełnienia konkretnej odpowiedzi. **completed** to odpowiedź ukończona i traktowana jako ostateczna, **amended** oznacza późniejsze zmiany lub uzupełnienia po oznaczeniu jako ukończona. **stopped** dotyczy porzuconej częściowo wypełnionej odpowiedzi, a **entered-in-error** wpisu wprowadzonego omyłkowo i unieważnionego.

## Przykład rozwiązany

Fikcyjny formularz wywiadu A został zastąpiony formularzem B. A ma status **retired**, B ma **active**. Wczorajsza odpowiedź na A była ukończona i nic w niej nie poprawiano, więc jej status pozostaje **completed**. Wycofanie wzoru nie oznacza samo przez się, że wcześniejszą odpowiedź trzeba unieważnić.

## Zadanie do samodzielnego wykonania

W ćwiczeniu formularz C nadal jest w użyciu. Pierwszą odpowiedź oznaczono jako ukończoną, a potem dopisano pominiętą informację. Drugą częściowo wypełniono i porzucono. Trzecią wprowadzono omyłkowo i unieważniono. Jakie statusy wpiszesz dla formularza i trzech odpowiedzi? Czy sama nowsza data odczytu na serwerze wystarczyłaby, żeby pierwszą odpowiedź uznać za poprawioną?

## Odpowiedź i uzasadnienie

- Formularz C: **active**, bo pozostaje w użyciu.
- Pierwsza odpowiedź: **amended**, bo została zmieniona po ukończeniu.
- Druga odpowiedź: **stopped**, bo częściowo ją wypełniono, ale została porzucona.
- Trzecia odpowiedź: **entered-in-error**, bo wpis unieważniono jako omyłkowy.
- Sama nowsza data nie opisuje rodzaju zmiany. O statusie wywiadu decyduje znane zdarzenie dotyczące odpowiedzi, nie stan publikacji formularza.

Źródła: [HL7 FHIR R5: PublicationStatus](https://hl7.org/fhir/R5/codesystem-publication-status.html) i [QuestionnaireResponseStatus](https://hl7.org/fhir/R5/codesystem-questionnaire-answers-status.html). Przykłady są fikcyjne i dotyczą wyłącznie dokumentacji.
