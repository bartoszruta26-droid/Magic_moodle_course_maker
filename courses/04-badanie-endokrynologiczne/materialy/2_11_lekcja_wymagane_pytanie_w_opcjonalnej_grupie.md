# 2.11. Obowiązkowe pytanie w opcjonalnej sekcji wywiadu

[Wróć do programu](../course.md) · [Pytanie warunkowe a brak odpowiedzi](2_11_lekcja_pytanie_warunkowe_a_brak_odpowiedzi.md)

**Cel:** Rozstrzygniesz, czy brak odpowiedzi narusza regułę `required` przy zamykaniu fikcyjnego kwestionariusza FHIR R5.

## Teoria

W odpowiedzi oznaczonej jako `completed` pole `required` w definicji formularza dotyczy elementów włączonych i takich, których element nadrzędny jest obecny. Wymagane **pytanie** musi mieć własną odpowiedź; odpowiedź na pytanie podrzędne jej nie zastępuje. Wymagana **grupa** musi zawierać co najmniej jedną odpowiedź na któreś pytanie w jej obrębie, ale nie zmienia wszystkich pytań w wymagane. Jeśli opcjonalnej grupy w ogóle nie ma w odpowiedzi, jej obowiązkowe pytanie nie sprawia, że trzeba dopisać grupę.

## Rozwiązany przykład

W fikcyjnym formularzu jest opcjonalna grupa „Dodatkowy zapis wywiadu”. Zawiera wymagane pole „Skąd pochodzi informacja?” i opcjonalne „Uwagi”. Oba pytania są włączone.

| Zapis | Czy spełnia tę regułę przy `completed`? | Dlaczego? |
| --- | --- | --- |
| Grupa pominięta całkowicie | Tak | Grupa nie jest obowiązkowa. |
| Grupa obecna, wpisano tylko „Uwagi” | Nie | Włączone wymagane pytanie o źródło nie ma odpowiedzi. |
| Grupa obecna, wpisano tylko „Skąd pochodzi informacja?” | Tak | Brakuje jedynie odpowiedzi opcjonalnej. |

## Ćwiczenie samodzielne

Zmień samą definicję grupy: teraz jest wymagana, ale oba pytania są **opcjonalne** i włączone. Oceń trzy przypadki: A – grupy nie ma w zapisie; B – grupa jest, ale na żadne pytanie nie odpowiedziano; C – odpowiedziano tylko na „Uwagi”. Czy trzeba uzupełnić drugie pytanie?

## Odpowiedź i uzasadnienie

A – **nie spełnia** reguły, bo brakuje wymaganej grupy. B – **nie spełnia**, bo sama obecność grupy bez żadnej odpowiedzi nie wystarcza. C – **spełnia**, bo jest grupa i ma odpowiedź na jedno pytanie; drugie nadal jest opcjonalne. To ocena tylko tej reguły kompletności, nie cała walidacja FHIR ani potwierdzenie prawdziwości wywiadu. Nie wstawiaj fikcyjnej odpowiedzi do prawdziwego rekordu tylko po to, żeby można było go zamknąć.

**Źródło:** [HL7 FHIR R5: Questionnaire.item.required](https://hl7.org/fhir/R5/questionnaire-definitions.html#Questionnaire.item.required).
