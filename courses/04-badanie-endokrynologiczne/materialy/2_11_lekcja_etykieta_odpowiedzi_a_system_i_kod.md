# 2.11. Etykieta odpowiedzi nie jest jej identyfikatorem

**Cel:** W fikcyjnym formularzu FHIR odróżnisz zmianę tekstu wyświetlanego użytkownikowi od zmiany znaczenia zakodowanej odpowiedzi.

## Teoria

Odpowiedź w `QuestionnaireResponse` może być zapisana jako `valueCoding`. Pole `system` wskazuje słownik, `code` oznaczenie w tym słowniku, a `display` jest napisem dla człowieka. Przy porównywaniu zakodowanej odpowiedzi z opcjami formularza FHIR R5 nie opiera dopasowania na `Coding.display`, jeśli są inne pola pozwalające porównać wartości. Ten sam napis nie zastępuje kodu i nie identyfikuje słownika. W przykładach zakładamy tę samą lub jawnie różną wersję słownika zgodnie z opisem; nie oceniamy innych reguł profilu.

## Rozwiązany przykład

Opcja formularza brzmi „Na siedząco” i ma kod `poz-1` ze słownika ćwiczeniowego A. Zapis odpowiedzi ma ten sam słownik, tę samą wersję i kod `poz-1`, ale etykietę „Siedząc”. Kod odpowiada opcji. Inna etykieta nie zmienia kodu. Gdy napis faktycznie wprowadza użytkownika w błąd, trzeba osobno sprawdzić, co pokazano w chwili udzielania odpowiedzi; zgodność kodu tego nie rozstrzyga.

## Zadanie samodzielne

Formularz dopuszcza tylko zakodowaną opcję `poz-1` ze słownika A (wersja 1), o etykiecie „Na siedząco”. Oceń trzy wiersze:

| Wiersz | Słownik i wersja | Kod | Etykieta |
|---|---|---|---|
| X | A, 1 | poz-1 | Siedząc |
| Y | B, 1 | poz-1 | Na siedząco |
| Z | A, 1 | poz-2 | Na siedząco |

Wskaż, który wiersz odpowiada zakodowanej opcji. Czy na podstawie samego dopasowania możesz potwierdzić, że użytkownik prawidłowo zrozumiał pytanie?

### Odpowiedź i uzasadnienie

**X** odpowiada opcji, bo identyczny jest słownik, wersja i kod. **Y** pochodzi z innego słownika; identyczny ciąg znaków i etykieta nie wykazują tożsamości pojęcia. **Z** ma inny kod mimo takiego samego napisu. Zgodność X nie potwierdza zrozumienia pytania. To osobne zagadnienie wywiadu, którego nie rozstrzyga sama walidacja metadanych.

Źródła: [HL7 FHIR R5: porównywanie odpowiedzi z opcjami](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.item.answer.value_x_) i [pola Coding](https://hl7.org/fhir/R5/datatypes-definitions.html#Coding). Dane są fikcyjne i nie opisują pacjenta.
