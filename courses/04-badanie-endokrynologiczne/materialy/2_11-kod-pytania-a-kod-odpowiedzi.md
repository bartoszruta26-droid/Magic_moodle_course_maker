# 2.11. Kod pytania a kod odpowiedzi

**Cel:** przypisać odpowiedź do właściwej pozycji fikcyjnego wywiadu i nie pomylić identyfikatora tej pozycji ze znaczeniem pytania lub odpowiedzi.

## Teoria
W FHIR R5 `Questionnaire.item.code` opisuje pojęcie związane z pytaniem lub grupą. `QuestionnaireResponse.item.linkId` wskazuje odpowiadającą pozycję z konkretnego formularza; nie zastępuje kodu pojęcia. Jeśli odpowiedź ma postać kodowaną, zapisuje się ją w `QuestionnaireResponse.item.answer.valueCoding`. Kod odczytuj razem z systemem, który go nadał. Dwa identyczne napisy w dwóch systemach nie muszą oznaczać tego samego.

## Przykład rozwiązany
Fikcyjne pytanie o pory wstawania ma `linkId` = `pobudka`, kod `P7` w słowniku pytań i otrzymuje odpowiedź `A2` ze słownika odpowiedzi („różne pory”). Inną pozycję, o pory posiłków, oznaczono `linkId` = `posilek`, kod `P8`. Jej odpowiedź także mogłaby mieć kod `A2`.

W zapisie pierwszej odpowiedzi zachowuję `linkId=pobudka` oraz odpowiedź `A2` z jej systemem. Kod `P7` pozwala rozpoznać pojęcie opisane w formularzu; nie wpisuję go jako odpowiedzi. Samo `A2` nie rozstrzyga, której pozycji dotyczy wpis.

## Zadanie
W tym samym formularzu pozycje `rano` i `wieczor` mają w ćwiczeniu wspólny kod pojęcia `P9`, ale osobne etykiety, wskazujące porę. Otrzymujesz zapis `linkId=wieczor` i `valueCoding.code=A1` ze słownika odpowiedzi. Którą pozycję uzupełniono? Czy możesz wpisać tę samą odpowiedź w drugiej?

## Odpowiedź i uzasadnienie
Uzupełniono pozycję `wieczor`; `A1` oznacza wybraną odpowiedź tylko po odczytaniu jej słownika. Nie kopiuję jej do `rano`. Wspólne pojęcie `P9` nie łączy dwóch odrębnych odpowiedzi i nie przesądza, czy drugą w ogóle zebrano.

Ćwiczenie dotyczy zapisu, nie rozpoznawania zaburzeń. Kody i dane są fikcyjne. [HL7 FHIR R5: Questionnaire](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.code), [QuestionnaireResponse](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item.answer.value_x_).
