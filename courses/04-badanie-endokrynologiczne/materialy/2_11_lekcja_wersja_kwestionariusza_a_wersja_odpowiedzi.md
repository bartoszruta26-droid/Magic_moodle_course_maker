# 2.11. Wersja kwestionariusza a wersja zapisu odpowiedzi

## Cel
Po lekcji potrafisz ustalić, według której wersji formularza zapisano fikcyjny wywiad i odróżnić ją od technicznej wersji rekordu odpowiedzi.

## Teoria
W FHIR R5 pole `QuestionnaireResponse.questionnaire` wskazuje kwestionariusz. Odsyłacz kanoniczny może mieć postać `adres|wersja`. Tekst po kresce to wersja formularza (pole `Questionnaire.version`), a nie numer edycji odpowiedzi. Pole `QuestionnaireResponse.meta.versionId` to techniczny identyfikator wersji konkretnego rekordu odpowiedzi. Nie musi określać liczby zmian i nie uzupełnia brakującej wersji w odsyłaczu do formularza.

## Rozwiązany przykład
Fikcyjny wywiad ma odsyłacz `https://example.test/Questionnaire/wywiad|2.1` i techniczny identyfikator wersji odpowiedzi `k7`. Po poprawce zapisu identyfikator zmienia się na `k8`, a odsyłacz nadal kończy się `|2.1`. Zmieniła się techniczna wersja odpowiedzi; oba wpisy wskazują tę samą wersję formularza. Z tych dwóch pól nie wynika, którą odpowiedź poprawiono.

## Ćwiczenie samodzielne
Rekord A wskazuje `https://example.test/Questionnaire/wywiad|2.1`, a rekord B wskazuje ten sam adres z końcówką `|3.0`. Oba mają `meta.versionId` równe `1`. W rekordzie C odsyłacz nie zawiera końcówki z wersją, ale `meta.versionId` to `3`. Czy A i B wskazują tę samą wersję formularza? Czy w C można wpisać „formularz 3.0” na podstawie tych danych?

## Odpowiedź i uzasadnienie
A wskazuje formularz **2.1**, B formularz **3.0**. Identyczne `meta.versionId` nie łączy wersji dwóch różnych rekordów. W C odsyłacz nie uściśla wersji formularza. Identyfikator `3` należy do rekordu odpowiedzi i nie uzasadnia wpisania „formularz 3.0”. Jeżeli dokładna wersja jest konieczna do interpretacji, odnotuj brak i poszukaj niezależnego zapisu wskazującego użyty formularz.

Źródła: [HL7 FHIR R5, Questionnaire.version](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.version), [QuestionnaireResponse.questionnaire](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.questionnaire) i [Meta.versionId](https://hl7.org/fhir/R5/resource-definitions.html#Meta.versionId). Karta dotyczy dokumentacji, nie interpretacji klinicznej.
