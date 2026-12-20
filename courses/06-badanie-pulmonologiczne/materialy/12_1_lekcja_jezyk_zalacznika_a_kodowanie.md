# 12.1. FHIR R5: język załącznika a kodowanie znaków

**Cel:** wybierz wersję językową fikcyjnej karty obserwacji bez zgadywania na podstawie formatu pliku lub języka odsyłacza.

## Teoria

`DocumentReference.language` to odziedziczone pole określające podstawowy język rekordu FHIR. `DocumentReference.content.attachment.language` określa język treści konkretnego załącznika za pomocą tagu BCP 47, np. `pl`. Parametr `charset` w `Attachment.contentType` mówi, jak odczytać znaki zapisane w bajtach. UTF-8 może kodować zarówno tekst polski, jak i angielski. Brak języka przy załączniku nie daje podstaw do automatycznego przypisania mu języka rekordu.

## Rozwiązany przykład

Rekord opisany po polsku (`language: pl`) zawiera dwie wersje szkoleniowej karty obserwacji. Obie mają `contentType: text/plain; charset=UTF-8`. Załącznik A ma `language: en`, a B `language: pl`. Wybieramy B na podstawie pola języka załącznika, nie kodowania. Po odczycie przykładowego pliku sprawdzamy, czy opis języka zgadza się z treścią.

## Zadanie

W rekordzie `language: en` są trzy pliki tekstowe UTF-8. C ma `Attachment.language: pl-PL`, D nie ma tego pola, E ma `Attachment.language: en`. Wskaż kandydat na wersję polską. Zapisz, jak opisać język D w zestawieniu i co zweryfikować przed oznaczeniem karty jako polskojęzycznej.

## Odpowiedź i uzasadnienie

Kandydatem jest **C**, bo `pl-PL` oznacza polski z oznaczeniem regionu. Przy D wpisz **„języka nie zadeklarowano”**, nie „angielski” ani „polski”. Sprawdź treść szkoleniowego pliku lub uzyskaj potwierdzenie od autora metadanych. Język rekordu opisuje inny obiekt, a UTF-8 nie rozróżnia języków.

Materiały są fikcyjne. Ćwiczenie dotyczy dokumentacji, nie interpretacji wyniku ani postępowania z pacjentem.

Źródła: [HL7 FHIR R5: Attachment.language](https://hl7.org/fhir/R5/datatypes-definitions.html#Attachment.language) i [Resource.language](https://hl7.org/fhir/R5/resource-definitions.html#Resource.language).
