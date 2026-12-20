# 2.4. Data wpisu w wywiadzie rodzinnym a początek stanu

**Cel:** rozdzielić moment zapisania informacji od okresu, w którym według relacji po raz pierwszy wystąpił dany stan u krewnego. Wszystkie przykłady są fikcyjne.

## Teoria

W HL7 FHIR R5 pole `FamilyMemberHistory.date` opisuje czas zapisania lub ostatniej aktualizacji wywiadu o krewnym. Pole `FamilyMemberHistory.condition.onset[x]` dotyczy początku konkretnego stanu, a przy powtórzeniach pierwszego znanego wystąpienia. Jedna historia może zawierać kilka stanów z różną dokładnością opisu. Jeżeli nie znamy początku, data rozmowy ani aktualizacji go nie zastępuje.

## Przykład rozwiązany

Wpis o fikcyjnej ciotce zaktualizowano 20 grudnia. Rozmówca podał, że pierwsze znane wystąpienie stanu A nastąpiło między 30. a 35. rokiem życia. Stan B wymienił bez informacji o początku. Data wpisu to 20 grudnia, dla A zapis zachowuje przedział wieku (`onsetRange`), a dla B nie uzupełniamy początku datą aktualizacji. Nie wyciągamy z tego wniosku o diagnozie u osoby udzielającej wywiadu.

## Ćwiczenie samodzielne

10 stycznia powstał fikcyjny wpis o wujku. 18 stycznia go uzupełniono: stan C wystąpił po raz pierwszy, według relacji, pod koniec studiów, a później wystąpił ponownie. Dla stanu D wiadomo jedynie, że został wymieniony, bez daty i bez wieku początku. Wskaż wartość daty wpisu i informację o początku każdego stanu. Czy późniejsze wystąpienie stanu C ma zastąpić opis pierwszego?

## Odpowiedź i uzasadnienie

Po aktualizacji `FamilyMemberHistory.date` opisuje 18 stycznia. Dla C można zachować opis „pod koniec studiów” jako `onsetString`; nie wolno zamieniać go na konkretny wiek bez podstawy. Późniejsze wystąpienie nie zastępuje pierwszego znanego. Dla D brak informacji o początku pozostaje brakiem, nie 18 stycznia. W rzeczywistej dokumentacji należy zachować pochodzenie relacji i nie zwiększać dokładności zapisu ponad to, co wiadomo.

Źródło: [HL7 FHIR R5, FamilyMemberHistory — definicje pól](https://hl7.org/fhir/R5/familymemberhistory-definitions.html).
