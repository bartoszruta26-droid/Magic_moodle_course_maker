# 2.11 · Wersja formularza to nie rewizja zapisanej odpowiedzi

**Cel:** w fikcyjnej karcie wywiadu wskażesz, która informacja identyfikuje wersję formularza, a która kolejny zapis rekordu odpowiedzi.

## Teoria

W FHIR R5 pole `QuestionnaireResponse.questionnaire` wskazuje definicję formularza. Wersję definicji można wskazać przez zapis kanoniczny `adres|wersja`. Pole `QuestionnaireResponse.meta.versionId`, jeśli dostępne, dotyczy wersji samego rekordu odpowiedzi na serwerze. To dwie osie zmian: korekta wpisu może zmienić wersję rekordu bez zmiany formularza, a nowa wersja formularza nie przepisuje treści już udzielonych odpowiedzi. Samo odwołanie bez dopisku wersji nie udokumentuje, którą historyczną wersję widziała osoba wypełniająca.

## Przykład rozwiązany

W fikcyjnym formularzu „Dziennik” wersja 1 pyta „Ile godzin wczoraj?”, a wersja 2 „Ile godzin średnio w ostatnim tygodniu?”. Rekord R wskazuje `https://example.invalid/forms/dziennik|1`. W dwóch odczytach R jego `meta.versionId` to kolejno `a` i `b`, lecz odwołanie do definicji nadal kończy się `|1`. To dwie rewizje R pod tym samym formularzem. Nie interpretuj odpowiedzi 7 jako średniej tygodniowej tylko dlatego, że istnieje wersja 2.

## Ćwiczenie samodzielne

- R1 wskazuje formularz `dziennik|2` i ma `meta.versionId = k`.
- R2 wskazuje formularz `dziennik|1` i również ma `meta.versionId = k`.
- R3 w udostępnionym fragmencie wskazuje `dziennik` bez wersji i ma `meta.versionId = 2`.

Odpowiedz: dla których zapisów znasz wersję pytania? Czy zgodne `k` pozwala zestawić oba wyniki jako odpowiedzi na identyczne pytanie? Co należałoby ustalić przed porównaniem liczby z R3?

## Odpowiedź i uzasadnienie

R1 wskazuje wersję 2, a R2 wersję 1. Zgodne `k` dotyczy rewizji oddzielnych rekordów, nie wersji definicji i nie potwierdza identycznego znaczenia pytania. Dla R3 nie zamieniaj `meta.versionId = 2` w dowód użycia formularza w wersji 2. Jeśli kontekst porównania ma znaczenie, potrzebna jest faktyczna wersja lub zachowany zapis treści pytania z chwili wypełnienia. W tym ćwiczeniu skrócone odwołania w tabeli są notacją dydaktyczną, nie kompletnym zapisem FHIR.

Źródła: [HL7 FHIR R5, QuestionnaireResponse.questionnaire](https://hl7.org/fhir/R5/questionnaireresponse-definitions.html#QuestionnaireResponse.questionnaire) oraz [odwołania kanoniczne i wersje](https://hl7.org/fhir/R5/references.html#canonical).
