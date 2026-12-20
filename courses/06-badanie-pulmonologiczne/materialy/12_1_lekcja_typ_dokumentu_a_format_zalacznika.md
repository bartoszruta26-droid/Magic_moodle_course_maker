# 12.1. Typ dokumentu a format załącznika w FHIR

**Cel:** wybierzesz pola potrzebne do wyszukania właściwego dokumentu i otwarcia jego załącznika, nie myląc klasyfikacji dokumentu z formatem pliku.

## Teoria

W FHIR R5 `DocumentReference.type` opisuje, **jaki to dokument**. `DocumentReference.category` służy do szerszego grupowania. Pole `DocumentReference.content.attachment.contentType` mówi, **jakiego rodzaju dane zawiera dany załącznik**, na przykład PDF lub zwykły tekst. Różne dokumenty mogą mieć ten sam format, a dokument może być dostępny w więcej niż jednej reprezentacji. Typ MIME nie zastępuje typu dokumentu ani nie potwierdza zgodności treści z opisem.

## Rozwiązany przykład

| Fikcyjna karta | category | type | contentType |
|---|---|---|---|
| A | Ocena funkcjonalna | Notatka z oceny wstępnej | application/pdf |
| B | Ocena funkcjonalna | Karta obserwacji | application/pdf |
| C | Ocena funkcjonalna | Notatka z oceny wstępnej | text/plain |

Jeśli potrzebujesz notatki z oceny wstępnej, użyj `type`: pasują A i C. Jeżeli narzędzie odczytu obsługuje tylko zwykły tekst, wybierz następnie reprezentację `text/plain`: z tych rekordów pasuje C. Sam filtr „PDF” zwróci również B, czyli inny dokument.

## Zrób samodzielnie

W drugiej fikcyjnej liście w jednej kategorii „Rehabilitacja” są: D — podsumowanie zajęć z załącznikami `application/pdf` oraz `text/plain`; E — plan kolejnej wizyty z załącznikiem `text/plain`.

1. Jak wybierzesz tekstowe podsumowanie zajęć? Wskaż rekord i oba potrzebne pola.
2. Czy wspólna kategoria albo wspólny typ MIME pozwala stwierdzić, że D i E to ten sam dokument?
3. Czy z samego wpisu `application/pdf` można potwierdzić, że w załączniku jest podsumowanie?

### Odpowiedź i uzasadnienie

1. **D**, najpierw przez `type` „Podsumowanie zajęć”, następnie jego załącznik `contentType = text/plain`.
2. **Nie.** Kategoria grupuje różne dokumenty, a typ MIME opisuje sposób zapisu, nie tożsamość lub przeznaczenie.
3. **Nie.** PDF określa format deklarowany dla załącznika. Aby zweryfikować treść, trzeba mieć autoryzowany dostęp i sprawdzić właściwy plik w jego kontekście.

Etykiety są fikcyjne, nie są gotowymi kodami terminologicznymi. Źródło: [HL7 FHIR R5, DocumentReference – definicje](https://hl7.org/fhir/R5/documentreference-definitions.html) oraz [parametr contenttype](https://hl7.org/fhir/R5/documentreference-search.html#10.2.22).
