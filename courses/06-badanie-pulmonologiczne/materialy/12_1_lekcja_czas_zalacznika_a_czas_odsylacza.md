# 12.1. Kiedy powstał załącznik, a kiedy utworzono odsyłacz?

**Cel:** prawidłowo przypisać daty do pliku i odsyłacza w fikcyjnej karcie dokumentacji. Nie ustalamy na tej podstawie daty badania ani daty odczytu przez odbiorcę.

## Teoria

W HL7 FHIR R5 pole `DocumentReference.date` określa czas utworzenia konkretnego odsyłacza do dokumentu. `Attachment.creation` określa datę pierwszego utworzenia załącznika. Odsyłacz można założyć później niż sam plik. Późniejsze skatalogowanie pliku nie dowodzi nowego badania, utworzenia nowej treści ani doręczenia jej odbiorcy.

## Przykład rozwiązany

Fikcyjna karta została zapisana jako plik 4 marca. Pracownik dodał do katalogu odsyłacz 7 marca. Przy założeniu, że przypisujemy te same daty zapisanym zdarzeniom, `Attachment.creation` to 4 marca, a `DocumentReference.date` to 7 marca. Z tych dwóch informacji nie da się ustalić daty czynności opisanej w karcie.

## Ćwiczenie samodzielne

- 12 maja: udokumentowano wykonanie fikcyjnej czynności.
- 13 maja: po raz pierwszy utworzono załącznik z jej opisem.
- 16 maja: założono odsyłacz do tego załącznika w katalogu.
- 18 maja: inna uprawniona osoba otworzyła plik; wynika to z osobnego rejestru.

Wskaż daty odpowiadające polom `DocumentReference.date` i `Attachment.creation`. Wyjaśnij, czy zdanie „Czynność wykonano 16 maja, bo wtedy utworzono odsyłacz” jest zasadne. Jak opisać przypadek, w którym znasz utworzenie odsyłacza, ale nie znasz daty pliku?

## Odpowiedź i uzasadnienie

`DocumentReference.date` to 16 maja, `Attachment.creation` to 13 maja. Ustalenie daty czynności wymaga osobnego źródła, tutaj wpisu z 12 maja. Z kolei odczyt 18 maja wynika z niezależnego rejestru, nie z utworzenia odsyłacza. Jeśli data pliku jest nieznana, nie zastępuj jej datą odsyłacza. Daty w ćwiczeniu oznaczają dni zdarzeń w opisie, nie pełne przykłady serializacji FHIR.

Źródła: [HL7 FHIR R5, DocumentReference.date](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.date) oraz [Attachment.creation](https://hl7.org/fhir/R5/datatypes-definitions.html#Attachment.creation).
