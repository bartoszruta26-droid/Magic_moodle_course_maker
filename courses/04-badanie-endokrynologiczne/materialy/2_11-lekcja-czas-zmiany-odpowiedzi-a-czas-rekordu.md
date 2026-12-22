# 2.11. Kiedy zmieniono odpowiedź, a kiedy zmienił się rekord?

**Cel:** w fikcyjnej karcie wywiadu wskaż osobno czas spotkania, ostatnią zmianę odpowiedzi przez użytkownika i zmianę rekordu w systemie.

## Teoria

W HL7 FHIR R5 `QuestionnaireResponse.authored` informuje o ostatniej zmianie odpowiedzi na kwestionariusz przez użytkownika, np. edycji odpowiedzi lub statusu. Pole `QuestionnaireResponse.encounter` wskazuje spotkanie, z którym odpowiedź jest związana; nie oznacza, że wypełnienie musiało zakończyć się w czasie wizyty. `meta.lastUpdated` to czas ostatniej zmiany zasobu według infrastruktury, a nie sam w sobie dowód ponownego zadania pytania. Żadne z tych pól nie jest datą początku opisywanej dolegliwości.

## Rozwiązany przykład

W makiecie spotkanie trwało od 09:00 do 09:30. O 09:40 prowadzący uzupełnił status odpowiedzi, a o 10:10 system utrwalił nową wersję po technicznym uporządkowaniu zapisu. Nie zmieniano już odpowiedzi ani statusu. Zatem `authored` to 09:40, `meta.lastUpdated` to 10:10, a `encounter` nadal wskazuje to samo spotkanie. Zmiana techniczna nie dowodzi drugiego wywiadu.

## Zadanie

Karta B dotyczy spotkania od 11:00 do 11:20. O 11:10 wpisano odpowiedzi. O 12:05 użytkownik doprecyzował jedną odpowiedź. O 13:15 system utrwalił nową wersję zasobu po dodaniu technicznej etykiety, bez zmian odpowiedzi i statusu. Które pole odpowiada każdemu rodzajowi czasu? Czy można wywnioskować, że spotkanie trwało do 12:05 albo że dopiero o 13:15 uzyskano odpowiedź?

## Odpowiedź i uzasadnienie

`encounter` odsyła do spotkania 11:00–11:20. `authored` to 12:05, a `meta.lastUpdated` to 13:15 w tym systemie. Ani ostatnia edycja, ani zmiana wersji zasobu nie wydłużają spotkania i nie wyznaczają czasu uzyskania pierwotnej odpowiedzi. Jeśli czas zaobserwowania faktu jest ważny, trzeba mieć osobny, wiarygodny zapis.

Źródła: [HL7 FHIR R5: QuestionnaireResponse](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.authored), [HL7 FHIR R5: Meta.lastUpdated](https://hl7.org/fhir/R5/resource-definitions.html#Meta.lastUpdated). Przykłady są fikcyjne i dotyczą dokumentacji, nie rozpoznania.
