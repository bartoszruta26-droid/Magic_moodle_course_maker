# 12.1. Wersja dokumentu a wersja rekordu

Moduł 12 · Dokumentacja badania pulmonologicznego · 10 minut  
[Wróć do programu](../course.md) · [Zastąpienie dokumentu a dopisek](12_1_lekcja_zastapienie_a_dopisek_do_dokumentu.md)

**Cel:** w fikcyjnym przekazaniu dokumentacji odróżnisz wersję treści dokumentu od wersji rekordu utrzymywanej przez serwer.

## Teoria

W HL7 FHIR R5 `DocumentReference.version` oznacza jawnie przypisany identyfikator wersji treści. `meta.versionId` odnosi się do wersji **zasobu**, czyli rekordu przechowywanego przez dany serwer. Aktualizacja metadanych lub przeniesienie rekordu do innego serwera może zmienić identyfikator wersji zasobu bez zmiany deklarowanej wersji treści. Nie zakładaj też, że wyższy numer albo dalsza litera zawsze oznacza nowszy rekord. Gdy wersji treści nie podano, nie odtwarzaj jej z wartości `meta.versionId`.

## Przykład rozwiązany

W fikcyjnym rejestrze dokument „SZK-01” ma wersję treści `wydanie-2` i wersję rekordu `r08`. Administrator poprawia opis kategorii bez zmiany dokumentu. Rejestr wskazuje teraz `meta.versionId = r13`, ale `DocumentReference.version` nadal zawiera `wydanie-2`. Zmienił się rekord; w przykładzie nie powstało nowe wydanie dokumentu.

## Zrób samodzielnie

Zespół przekazuje trzy odczyty tego samego fikcyjnego dokumentu. Opis czynności zapisano osobno.

| Odczyt | Serwer | Wersja rekordu | Wersja treści | Opis czynności |
|---|---|---|---|---|
| A | pierwszy | r13 | wydanie-2 | ostatni odczyt przed migracją |
| B | drugi | x1 | wydanie-2 | przeniesiono rekord i nie zmieniono załącznika |
| C | drugi | x2 | nie podano | zapisano kolejną wersję rekordu, bez opisu zmiany |

1. Co wiesz o wersji treści między A i B? Czy `x1` zastępuje napis `wydanie-2`?
2. Czy na podstawie C możesz przekazać, że istnieje „wydanie-3” lub że załącznik jest identyczny z B? Jaką informację wpiszesz do notatki?

**Odpowiedź:** 1. Deklarowana wersja treści to nadal `wydanie-2`, a opis migracji mówi, że załącznik nie został zmieniony. `x1` to identyfikator wersji rekordu drugiego serwera. 2. C nie zawiera deklarowanej wersji treści ani wyjaśnienia zmiany. Zapisz: „Odczyt C: wersja rekordu `x2`; wersji treści nie podano; zgodność załącznika z B niepotwierdzona”. Inną wersję treści albo zgodność pliku potwierdź w źródle.

Źródła: [HL7 FHIR R5, DocumentReference.version](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.version) i [wersjonowanie zasobów FHIR](https://hl7.org/fhir/R5/resource.html#versions). Wyłącznie dane fikcyjne; ćwiczenie nie dotyczy decyzji klinicznych.
