# 2.11. Limit znaków odpowiedzi to nie limit bajtów

[Wróć do programu](../course.md) · [Lista opcji a typ odpowiedzi](2_11_lekcja_lista_opcji_a_typ_odpowiedzi.md)

**Cel:** Zastosujesz `Questionnaire.item.maxLength` w FHIR R5 do odpowiedzi tekstowej, bez mylenia znaków z bajtami ani limitu pytania z limitem całej grupy.

## Teoria

`maxLength` określa maksymalną liczbę znaków **odpowiedzi**. Nie dotyczy długości etykiety, tekstu polecenia ani liczby bajtów zapisu w UTF‑8. Można je podać dla pytania typu `string`; nie należy ustawiać go na pozycji typu `group` jako wspólnego limitu dla jej pytań. W zadaniu używamy wyłącznie prekomponowanych liter, bez sekwencji znaków złożonych i emoji.

## Rozwiązany przykład

Fikcyjny formularz wywiadu zawiera pytanie tekstowe „Jaką etykietę widzisz na karcie ćwiczeniowej?” z `maxLength: 4`. Odpowiedź **„żółć”** zawiera cztery znaki i zajmuje osiem bajtów UTF‑8. Spełnia limit długości. Odpowiedź **„ABCDE”** zawiera pięć znaków, więc go przekracza. Długość samej etykiety pytania nie wchodzi do tego rachunku.

## Ćwiczenie samodzielne

W grupie „Notatki pomocnicze” pierwsze pytanie typu `string` ma limit trzech znaków. Oceń odpowiedzi „AŁB” oraz „AŁBC”. Czy przejście na limit trzech bajtów da te same wyniki? Projektant chce usunąć ograniczenie z pytania i zamiast tego ustawić `maxLength: 3` na grupie. Czy będzie to równoważne?

## Odpowiedź i uzasadnienie

„AŁB” ma **trzy znaki**, więc spełnia limit, mimo że zajmuje **cztery bajty** w UTF‑8. „AŁBC” ma **cztery znaki**, więc nie spełnia limitu. Sprawdzanie bajtów odrzuciłoby również prawidłowe „AŁB”. Przeniesienie ograniczenia na grupę nie jest równoważne: reguła dotyczy wyrażenia odpowiedzi na pytanie. Spełnienie tej reguły nie oznacza jeszcze poprawności całej odpowiedzi ani sensowności jej treści.

**Źródło:** [HL7 FHIR R5, Questionnaire.item.maxLength i reguła que-10](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.maxLength). Fikcyjna dokumentacja szkoleniowa.
