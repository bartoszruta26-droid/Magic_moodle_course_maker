# 2.11. Lista opcji nie zawsze wyczerpuje dozwolone odpowiedzi

**Cel:** sprawdzić, czy odpowiedź spoza listy można zapisać według ograniczenia `Questionnaire.item.answerConstraint` w HL7 FHIR R5.

## Teoria

W pytaniu z podanymi opcjami `answerConstraint` określa, co wolno zapisać poza listą. `optionsOnly` dopuszcza tylko podane opcje. Dla pytania z listą tak samo interpretuje się brak tego pola. `optionsOrType` dopuszcza również inne wartości zgodne z zadeklarowanym typem pytania. `optionsOrString` dopuszcza dodatkowo tekst poza listą; takiego tekstu nie trzeba zamieniać na jedną z opcji. Dozwolony tekst zapisuje się jako wartość tekstową, a nie jako liczbę wywnioskowaną z jego wyglądu.

## Rozwiązany przykład

W fikcyjnym formularzu ćwiczeniowym pytanie typu `integer` ma opcje 1 i 2. Wpisane **3 jako liczba** jest poza listą: nie spełnia `optionsOnly`, ale może być zapisane przy `optionsOrType`. Wpis **„nie policzono”** nie jest liczbą, więc `optionsOrType` go nie dopuszcza. Przy `optionsOrString` może być przechowany jako tekst, o ile nie ma innych ograniczeń profilu. Nie powinien być przeliczany na zero.

## Zadanie samodzielne

Trzy wersje fikcyjnego pytania typu `integer` oferują opcje 2 i 4. Wersja A pomija `answerConstraint`, B ustawia `optionsOrType`, C ustawia `optionsOrString`. Oceń każdą z odpowiedzi **4 (liczba)**, **6 (liczba)** i **„6” (tekst)** w każdej wersji. Podaj, które pole reprezentuje wartość „6” w C, i wyjaśnij różnicę między odrzuceniem wartości a brakiem odpowiedzi.

### Odpowiedź i uzasadnienie

| Odpowiedź | A: domyślne `optionsOnly` | B: `optionsOrType` | C: `optionsOrString` |
|---|---|---|---|
| 4 jako liczba | tak | tak | tak |
| 6 jako liczba | nie | tak | nie |
| „6” jako tekst | nie | nie | tak |

W C zapis tekstu to `valueString`; w B liczba poza listą to `valueInteger`. Niedozwolona wartość oznacza próbę odpowiedzi niezgodną z regułą, a brak odpowiedzi oznacza, że nie ma zapisanej wartości. Żadne z tych zdarzeń samo nie potwierdza wyniku wywiadu. Zadanie nie sprawdza wszystkich pozostałych reguł FHIR ani profilu wdrożeniowego.

[HL7 FHIR R5: definicja `answerConstraint`](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.answerConstraint) · [HL7: dozwolone kody](https://hl7.org/fhir/R5/codesystem-questionnaire-answer-constraint.html). Dane fikcyjne.
