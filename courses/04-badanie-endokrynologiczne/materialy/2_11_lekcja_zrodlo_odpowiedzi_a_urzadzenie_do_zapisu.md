# 2.11. Wywiad: kto odpowiada, a co tylko rejestruje odpowiedź?

**Cel:** rozróżnisz podmiot, źródło odpowiedzi, osobę zapisującą i urządzenie służące jedynie do rejestracji odpowiedzi.

## Teoria

W HL7 FHIR R5 pole `QuestionnaireResponse.subject` mówi, kogo dotyczą odpowiedzi, `source` wskazuje, kto ich udzielił, a `author` identyfikuje, kto je odebrał i zapisał. Tablet użyty jako formularz nie staje się automatycznie źródłem ani autorem. Gdy urządzenie tylko przechwytuje cudze odpowiedzi, jego udział można opisać przez `Provenance`. Urządzenie można wskazać w roli źródła lub autora, gdy rzeczywiście samo wyznaczyło odpowiedzi, a nie tylko je przechwyciło. Jeżeli pola źródła brak, nie zakładaj tożsamości odpowiadającego.

## Rozwiązany przykład

W fikcyjnym wywiadzie o codziennych nawykach odpowiada opiekunka, ale odpowiedzi dotyczą podopiecznego. Prowadzący wybiera na tablecie opcje zgodne z tym, co opiekunka powiedziała. Podopieczny to **subject**, opiekunka to **source**, prowadzący to **author**. Tablet jest narzędziem zapisu i nie zastępuje żadnej z tych osób.

## Zadanie

W fikcyjnej karcie widnieje podopieczny K i osoba zapisująca P. W notatce zapisano „wprowadzono na tablecie T”. Nie zanotowano, kto odpowiedział. Przypisz `subject` i `author`. Czy możesz wpisać K albo T jako `source`? Co zmieniłoby udokumentowanie, że odpowiedzi rzeczywiście udzieliła opiekunka O?

## Odpowiedź i uzasadnienie

**Subject = K, author = P.** Źródło pozostaje nieustalone: ani wskazanie podmiotu, ani nazwa tabletu nie dowodzą, kto odpowiedział. Gdy potwierdzono odpowiedź opiekunki, **source = O**; podmiot i osoba zapisująca nie zmieniają się. Tablet można niezależnie uwzględnić w metadanych pochodzenia. Przykład uczy opisu wywiadu, nie interpretacji klinicznej.

Źródło: [HL7 FHIR R5, QuestionnaireResponse: author i source](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.source).
