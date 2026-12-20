# 2.11. Widoczny numer pytania nie jest identyfikatorem odpowiedzi

**Cel:** w fikcyjnym formularzu FHIR R5 odróżnić etykietę `prefix` od obowiązkowego `linkId` także wtedy, gdy pod tym samym numerem pokazują się różne pytania.

## Teoria

`Questionnaire.item.prefix` jest krótką etykietą widoczną dla użytkownika, np. „2a”. Jest opcjonalna i nie ma gwarancji, że będzie unikatowa. Formularz może pokazywać dwa alternatywne pytania z tym samym prefiksem, jeżeli warunki określają, które z nich widać. `Questionnaire.item.linkId` jest obowiązkowy i rozróżnia elementy w obrębie formularza. To jego odpowiednik w `QuestionnaireResponse` służy do przypisania odpowiedzi do elementu tego formularza, nie numer widoczny obok treści.

HL7 zaleca, by system wyświetlający formularz nie dopisywał własnych prefiksów, jeśli autor nadał prefiksy jakimkolwiek elementom. Nie jest to zakaz wyświetlania pytania bez numeru.

## Rozwiązany przykład

| Warunek wyświetlenia | Prefiks | linkId | Pytanie |
|---|---|---|---|
| Wybrano zapis dzienny | 2a | dni | Ile dni obejmuje notatka? |
| Wybrano zapis tygodniowy | 2a | tygodnie | Ile tygodni obejmuje notatka? |

W odpowiedzi dla tego formularza zapisano `tygodnie` → 3. Oznacza to trzy tygodnie, nie trzy dni. Prefiks „2a” nie rozstrzyga jednostki ani treści. Brak zapisu `dni` nie oznacza zera dni.

## Zadanie

W innym fikcyjnym formularzu „3” to prefiks dwóch warunkowych pytań: `liczba_wpisow` i `liczba_obserwacji`. Opcjonalne pytanie `komentarz` nie ma prefiksu. Odpowiedź zawiera tylko `liczba_obserwacji` → 7.

1. Co oznacza 7 i czego nie można wywnioskować o liczbie wpisów?
2. Czy walidator powinien odrzucić formularz wyłącznie dlatego, że oba prefiksy to „3”? A gdyby oba pytania miały ten sam `linkId`?
3. Czy widok powinien sam nadać pytaniu `komentarz` prefiks „4”, aby uzupełnić numerację?

## Odpowiedź i uzasadnienie

1. **Siedem obserwacji.** Nie ma zapisanej liczby wpisów; ani równość, ani zero nie wynikają z tego rekordu.
2. **Sam powtórzony prefiks nie przesądza o błędzie.** Powtórzony `linkId` dla dwóch elementów definicji tego samego formularza łamie wymóg unikatowości. Nie myl tego z wielokrotnym udzieleniem odpowiedzi w elemencie, który dopuszcza powtórzenia.
3. **Nie jako domyślne zachowanie.** Formularz zawiera prefiksy autora, więc należy zachować jego prezentację. Pytanie bez prefiksu nadal ma własny `linkId`.

Uproszczone dane do nauki dokumentowania, nie kompletne zasoby FHIR ani zapis kliniczny. Źródła: [HL7 FHIR R5: Questionnaire.item.prefix](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.prefix), [Questionnaire.item.linkId](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.linkId) oraz [QuestionnaireResponse.item.linkId](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item.linkId).
