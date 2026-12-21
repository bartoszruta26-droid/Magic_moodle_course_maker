# 2.11. FHIR R5: pytanie wyłączone może nadal być widoczne

**Cel:** rozróżnić warunek dostępności pytania w formularzu od sposobu pokazania go, gdy warunek jest niespełniony.

## Teoria

W Questionnaire warunek `enableWhen` może uzależnić dostępność pytania od wcześniejszej odpowiedzi. Pole `disabledDisplay` określa zachowanie interfejsu, gdy warunek jest fałszywy. `hidden` ukrywa pozycję i jej dzieci, a `protected` pozostawia pozycję widoczną, ale bez możliwości jej wybrania lub edycji. Gdy nie ustawiono `disabledDisplay`, sposób prezentacji zależy od aplikacji. Pole to nie dodaje odpowiedzi do QuestionnaireResponse.

## Rozwiązany przykład

W fikcyjnym formularzu pytanie „Podaj miesiąc poprzedniej wizyty” włącza się tylko po odpowiedzi „tak” na pytanie o wcześniejszą wizytę. Przy odpowiedzi „nie” i ustawieniu `hidden` pytania o miesiąc nie widać. Inna wersja, z `protected`, może pokazać etykietę bez możliwości wpisania miesiąca. W żadnej wersji nie wpisujemy za użytkownika miesiąca ani zera.

## Zadanie samodzielne

W formularzu szkoleniowym A „Opisz porę zdarzenia” oraz B „Zaznacz, kto przekazał informację” mają osobne warunki. Oba warunki są fałszywe. Dla A ustawiono `protected`, dla B `hidden`. Co zobaczy uczestnik w zgodnym widoku? Czy może teraz wpisać odpowiedź A? Co powiedzieć o widoczności B, jeśli autor usunie `disabledDisplay`, ale nie zmieni warunku?

## Odpowiedź i uzasadnienie

A pozostaje widoczne, lecz bez możliwości odpowiedzi; B jest ukryte. Po usunięciu `disabledDisplay` pytanie B nadal jest wyłączone, ale sam szablon nie określa, czy aplikacja je pokaże. Nie wolno wnioskować z widoczności pola, że zadano pytanie albo zapisano odpowiedź. To przykład interpretacji dokumentacji formularza, nie ocena kliniczna.

Źródła: [HL7 FHIR R5, Questionnaire.item.disabledDisplay](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.disabledDisplay), [kody hidden i protected](https://hl7.org/fhir/R5/codesystem-questionnaire-disabled-display.html).
