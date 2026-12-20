# 2.11. Identyfikator pytania a jego pozycja w odpowiedzi

**Cel:** przypiszesz fikcyjne odpowiedzi do właściwych pytań formularza FHIR R5, nawet gdy pominięto opcjonalną pozycję.

## Teoria

`QuestionnaireResponse.questionnaire` wskazuje użyty formularz. W obrębie tego formularza `Questionnaire.item.linkId` rozróżnia pytania i grupy. Odpowiadające mu `QuestionnaireResponse.item.linkId` wiąże odpowiedź z właściwą pozycją. Kolejny element na liście odpowiedzi nie musi odpowiadać kolejnemu pytaniu, bo niektóre pozycje mogą być pominięte. Pole `QuestionnaireResponse.item.text` opisuje treść widzianą przez osobę odpowiadającą, jeśli ją zapisano; nie zastępuje identyfikatora. Sam `linkId` nie identyfikuje globalnie pytania ze wszystkich formularzy.

## Rozwiązany przykład

| Pozycja w formularzu | linkId | Pytanie |
|---|---|---|
| 1 | start | Kiedy zauważono zmianę? |
| 2 | notatka | Czy chcesz dodać komentarz? (opcjonalne) |
| 3 | okno | Z jakiego okresu pochodzi opis? |

W odpowiedzi są tylko pozycje `start` → „w poniedziałek” i `okno` → „ostatni tydzień”. Drugą zapisaną odpowiedź przypisujemy do pytania trzeciego, po identyfikatorze `okno`. Brak pozycji `notatka` nie oznacza, że udzielono odpowiedzi „nie”.

## Zrób samodzielnie

W formularzu U pytania mają identyfikatory: `rano` (liczba notatek rano), `komentarz` (opcjonalny komentarz) i `wieczor` (liczba notatek wieczorem). W zapisie wskazującym U są kolejno `rano` → 2 oraz `wieczor` → 5. Inny formularz V ma również identyfikator `wieczor`, lecz pyta o długość obserwacji w minutach.

1. Co oznacza liczba 5 w zapisie wskazującym U?
2. Czy można traktować brak `komentarz` jako tekst „nie”?
3. Czy samo `wieczor` i liczba 5, skopiowane bez informacji o użytym formularzu, rozstrzygają, co zostało policzone?

### Odpowiedź i uzasadnienie

1. **Pięć notatek wieczorem.** `wieczor` wskazuje trzecie pytanie U, mimo że odpowiedź jest drugą w zapisie.
2. **Nie.** Nie ma tam zapisanej odpowiedzi na pytanie o komentarz.
3. **Nie.** `linkId` łączy pozycje w kontekście konkretnego formularza. W U liczba oznacza liczbę notatek, a w V mogłaby oznaczać minuty. Najpierw ustal użyty formularz, zamiast dopowiadać znaczenie na podstawie wspólnego identyfikatora.

To uproszczone, fikcyjne wyciągi, nie kompletne zasoby FHIR ani rozpoznanie kliniczne. Źródła: [HL7 FHIR R5, Questionnaire](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.linkId) i [QuestionnaireResponse](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item.linkId).
