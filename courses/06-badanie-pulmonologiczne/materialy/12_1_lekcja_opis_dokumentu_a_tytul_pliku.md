# 12.1. Opis dokumentu a tytuł załącznika

**Cel:** rozróżnij opis dokumentu od etykiety, którą można pokazać zamiast zawartości konkretnego załącznika.

## Teoria

FHIR R5 `DocumentReference.description` to opis dokumentu dla człowieka. `DocumentReference.content.attachment.title` to etykieta danego załącznika, przydatna także wtedy, gdy treść pliku nie może być pokazana. Jeden dokument może mieć kilka reprezentacji, np. PDF i tekst. Ich etykiety mogą się różnić, ale lista `content` nie powinna zbierać odrębnych dokumentów pod jednym opisem.

Tytuł pliku nie potwierdza jego treści, formatu ani dostępności. Format ma własne pole `Attachment.contentType`. Gdy podgląd zawodzi, etykieta nadal pomaga odróżnić pozycje, ale nie oznacza udanego otwarcia.

## Rozwiązany przykład

Opis dokumentu to „Karta obserwacji oddechu, ćwiczenie 8”. Ten sam dokument ma tytuły załączników „Karta obserwacji (PDF)” oraz „Karta obserwacji (tekst)”. Gdy zaplanowany podgląd PDF się nie otwiera, system może wyświetlić ten tytuł i osobny komunikat „Podgląd niedostępny”. Druga pozycja nadal jest odrębną reprezentacją tej samej karty.

## Zadanie

W fikcyjnym rejestrze dokument „Instrukcja prowadzenia dzienniczka” ma wersję PDF i wersję zwykłego tekstu. Obie mają etykietę „Plik”. Podpowiedz, w którym polu zostawić wspólny opis, jak nazwać oba załączniki oraz co wyświetlić, gdy podgląd jednego z nich się nie wczyta. Zdecyduj też, czy odrębny dokument „Wypełniony dzienniczek” powinien wejść jako trzecia reprezentacja instrukcji.

## Odpowiedź i uzasadnienie

Zostaw „Instrukcja prowadzenia dzienniczka” w `DocumentReference.description`. Nadaj reprezentacjom etykiety „Instrukcja (PDF)” i „Instrukcja (tekst)”. Obok właściwej etykiety pokaż „Podgląd niedostępny”, zamiast sugerować, że przeczytano plik. Wypełniony dzienniczek to inny dokument; nie jest kolejnym formatem tej samej instrukcji.

Źródła: [HL7 FHIR R5: DocumentReference.description i content](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.description) i [Attachment.title](https://hl7.org/fhir/R5/datatypes-definitions.html#Attachment.title). Wszystkie dokumenty są fikcyjne.
