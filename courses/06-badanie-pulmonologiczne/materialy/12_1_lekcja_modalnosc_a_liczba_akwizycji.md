# 12.1. Dwie modalności w indeksie nie oznaczają dwóch akwizycji

**Cel:** odróżnić modalność zadeklarowaną w indeksie dokumentów obrazowych od liczby zdarzeń pozyskania obrazów.

## Teoria

W HL7 FHIR R5 pole `DocumentReference.modality` ma krotność 0..*: może nie występować albo zawierać więcej niż jeden wpis. Opisuje modalności związane z obrazowaniem, w tym takie, które nie oznaczają pozyskania nowego obrazu. Przykładowo DICOM używa kodu `SEG` dla serii z segmentacją. Segmentacja może powstać z istniejących obrazów. Licząc wpisy w indeksie, liczymy zadeklarowane pozycje, nie skany ani zdarzenia pozyskania. W tym ćwiczeniu „akwizycja” oznacza zarejestrowane zdarzenie pozyskania obrazów źródłowych.

## Rozwiązany przykład

Indeks fikcyjnego zestawu A zawiera `CT` i `SEG`. Dziennik źródłowy wskazuje jedną akwizycję TK oraz jedną segmentację utworzoną później z jej obrazów. Filtr „ma zadeklarowane CT” zwraca A. A ma dwie pozycje modalności, ale w dzienniku udokumentowano **jedną** akwizycję. Drugą pozycję wyjaśnia opracowanie obrazu, nie drugi skan.

## Zadanie

Przejrzyj trzy fikcyjne indeksy.

| Zestaw | Wpisy w `modality` | Dziennik źródłowy |
|---|---|---|
| B | `CT` | Dwie odrębne akwizycje TK z różnymi identyfikatorami. |
| C | `SEG` | Zapisano obiekt segmentacji; logu akwizycji nie dostarczono. |
| D | pole nieobecne | Jedna akwizycja TK z podanym identyfikatorem. |

1. Co zwróci filtr **wyłącznie po zadeklarowanym `CT` w indeksie**?
2. Ile akwizycji TK możesz udokumentować dla każdego zestawu na podstawie dziennika?
3. Czy można opisać pominięcie D przez filtr jako dowód, że nie wykonano tam TK?

## Odpowiedź i uzasadnienie

1. Filtr zwróci tylko B, niezależnie od tego, że w dzienniku są dwie akwizycje.
2. B: dwie. C: nie można ustalić liczby, a brak dziennika to nie zero. D: jedna.
3. Nie. Filtr nie przeszukuje dziennika, a brak pola nie neguje zapisu w źródle. Gdy stawką jest wyliczenie zdarzeń, podaj osobno wynik filtra i liczbę potwierdzoną w dokumentacji źródłowej.

To ćwiczenie z indeksowania i sprawozdawczości na danych fikcyjnych, nie z interpretacji klinicznej ani oceny dawki.

Źródła: [HL7 FHIR R5: DocumentReference.modality](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.modality), [DICOM PS3.3: Segmentation Series Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.html).
