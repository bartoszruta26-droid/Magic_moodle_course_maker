# 2.11. Wersja formularza nie określa wersji słownika odpowiedzi

**Cel:** wyczytasz z fikcyjnego rekordu FHIR wersję kwestionariusza i wersję słownika kodów, a brak jednej z nich opiszesz bez zgadywania.

## Teoria

`QuestionnaireResponse.questionnaire` wskazuje kwestionariusz, na podstawie którego zebrano odpowiedź. Odwołanie kanoniczne może wskazać konkretną wersję po znaku `|`. Jeżeli odpowiedź jest zapisana jako `valueCoding`, jej `system` wskazuje słownik, `code` oznacza pojęcie w tym słowniku, a `version` opisuje edycję słownika używaną przy wyborze kodu. Numer formularza i numer słownika są niezależne. Nie każdy dobrze utrzymany słownik wymaga podawania edycji przy każdym kodzie; gdy znaczenie nie jest gwarantowane między wydaniami, FHIR zaleca przekazywanie wersji.

## Rozwiązany przykład

W fikcyjnym formularzu dzienniczka widnieje `https://example.invalid/fhir/Questionnaire/dzienniczek|3.1`. Odpowiedź ma kod `P` ze słownika `https://example.invalid/CodeSystem/czestosc` w wersji `2025-02`. Późniejszy formularz 3.2 poprawia układ pytań, ale zachowuje ten sam słownik 2025-02. Zmieniła się wersja formularza, nie wersja kodowania odpowiedzi.

## Ćwiczenie samodzielne

- A: kwestionariusz dzienniczka w wersji 3.2; słownik częstości w wersji 2025-02; kod `P`.
- B: ten sam kwestionariusz w wersji 3.2; ten sam słownik w wersji 2026-01; kod `P).
- C: ten sam kwestionariusz w wersji 3.2; słownik i kod `P` podane, ale `Coding.version` nie zapisano.

Repozytorium fikcyjnego słownika nie gwarantuje zachowania znaczenia kodów między wydaniami. Zapisz, które wersje da się odczytać z A, B i C. Czy możesz z samego rekordu potwierdzić, że `P` oznacza to samo w A i B? Czy dla C możesz przepisać wersję z formularza albo przyjąć najnowszą wersję ze słownika?

## Odpowiedź i uzasadnienie

A i B odwołują się do formularza 3.2; ich wersje słownika to odpowiednio 2025-02 i 2026-01. Równość kodu i adresu nie rozstrzyga tu równości znaczenia: trzeba sprawdzić oba wydania słownika. C potwierdza wersję formularza, nie wersję słownika. Napisz „edycja słownika nie została podana w rekordzie”. Jeżeli wdrożenie ma archiwalne, wiarygodne mapowanie wersji, można je sprawdzić osobno. Numer 3.2 ani obecnie dostępne wydanie słownika nie wystarczą.

To przykładowe metadane do nauki dokumentowania wywiadu, bez danych pacjentów i bez interpretacji klinicznej.

**Źródła:** [HL7 FHIR R5: odniesienie do kwestionariusza](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.questionnaire), [HL7 FHIR R5: Coding.version](https://hl7.org/fhir/R5/datatypes-definitions.html#Coding.version), [HL7 FHIR R5: canonical](https://hl7.org/fhir/R5/datatypes.html#canonical).
