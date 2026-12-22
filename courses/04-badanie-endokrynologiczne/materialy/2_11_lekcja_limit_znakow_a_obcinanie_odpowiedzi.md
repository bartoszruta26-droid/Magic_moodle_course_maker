# 2.11. Limit znaków odpowiedzi nie oznacza zgody na jej skrócenie

**Cel:** sprawdzisz limit znaków w fikcyjnym formularzu FHIR R5 i odróżnisz liczbę znaków od rozmiaru tekstu w bajtach.

## Teoria

`Questionnaire.item.maxLength` określa maksymalną liczbę znaków odpowiedzi, aby spełniała to wymaganie formularza. To ograniczenie formatu, a nie polecenie obcięcia wpisu. Przy zbyt długiej odpowiedzi pokaż różnicę i daj osobie wpisującej możliwość poprawy, zamiast usuwać fragment bez wiedzy użytkownika. Nie używaj liczby bajtów UTF‑8 jako liczby znaków.

Źródło: [HL7 FHIR R5, Questionnaire.item.maxLength](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.maxLength). Przykłady używają wyłącznie prostych, pojedynczych liter, bez znaków składanych.

## Rozwiązany przykład

W fikcyjnym polu tekstowym limit wynosi 5 znaków. Odpowiedź „źródło” ma 6 znaków, ale 9 bajtów w UTF‑8. Przekracza limit o jeden znak. Dobra reakcja ćwiczebnego formularza to wskazać „6/5 znaków” i zachować szkic do świadomej poprawy. Zapisanie samego „źródł” bez potwierdzenia nie jest równoważne.

## Zadanie samodzielne

Dla limitu 5 oceń trzy wpisy: „cichy”, „żółty” i „krótko”. Podaj liczbę znaków i wyjaśnij, dlaczego jeden wpis z polskimi literami może zmieścić się w limicie mimo większej liczby bajtów. Który wpis wymaga poprawy? Czy spełnienie limitu wystarcza do potwierdzenia poprawności treści wywiadu?

## Odpowiedź i uzasadnienie

„cichy” i „żółty” mają po 5 znaków i mieszczą się w limicie. „żółty” zajmuje 8 bajtów, bo ż, ó i ł w UTF‑8 zajmują po dwa. „krótko” ma 6 znaków i wymaga decyzji osoby wpisującej albo wskazania przez formularz innego miejsca na pełny opis. Zgodność z limitem nie weryfikuje prawdziwości ani kompletności informacji.

To fikcyjna próba tekstu, bez danych pacjentów i bez porady klinicznej.
