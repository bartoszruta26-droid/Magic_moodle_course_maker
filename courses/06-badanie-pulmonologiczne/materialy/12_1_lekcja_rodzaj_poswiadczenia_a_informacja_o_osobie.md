# 12.1. Rodzaj poświadczenia nie wskazuje sam z siebie, kto go udzielił

**Cel:** odróżnić rodzaj poświadczenia od poświadczającego i czasu w pojedynczym wpisie `DocumentReference.attester` w FHIR R5.

## Teoria

`attester` jest elementem opcjonalnym i może się powtarzać. W każdym występującym wpisie pole `mode` ma kardynalność 1..1: określa rodzaj poświadczenia. `party` określa poświadczającego, a `time` moment poświadczenia. Oba są opcjonalne w bazowym R5. Dane o rodzaju nie zastępują danych o osobie, organizacji ani czasie. Preferowany zestaw słownictwa rozróżnia m.in. `professional` (w roli zawodowej) i `official` (poświadczenie organizacji). Zapis rodzaju to metadane; nie jest samodzielnym dowodem autentyczności pliku lub uprawnień.

## Rozwiązany przykład

W fikcyjnym odsyłaczu do arkusza szkoleniowego wpis zawiera `mode=professional` i `party=Practitioner/demo-a`, ale nie ma `time`. Można zapisać, że metadane wskazują poświadczenie zawodowe i konkretne odwołanie do poświadczającego. Godzina pozostaje niepodana. Nie można jej zastąpić datą utworzenia arkusza ani czasem ostatniej aktualizacji odsyłacza.

## Zadanie samodzielne

| Fikcyjny odsyłacz | Dane wpisu |
|---|---|
| A | Brak całego elementu `attester`. |
| B | `party=Practitioner/demo-b`, `time` podane, brak `mode`. |
| C | `mode=official`, `time` podane, brak `party`. |

1. Który przypadek ma problem z wymaganą kardynalnością pola rodzaju?
2. Czy w C można wskazać nazwę organizacji na podstawie samego kodu?
3. Czy w A można stwierdzić, że dokument nigdy nie był poświadczony?

### Odpowiedź i uzasadnienie

1. **B.** Wpis istnieje, więc musi mieć `mode`, nawet gdy znani są poświadczający i czas. A nie narusza tej kardynalności, bo nie ma wpisu.
2. **Nie.** Kod opisuje typ deklaracji, nie identyfikator organizacji. Brak `party` jest dopuszczalny w bazowym R5, ale nie daje podstaw do uzupełnienia go danymi z innego pola.
3. **Nie.** W tych metadanych poświadczenia nie odnotowano; nie wynika z tego, co zdarzyło się poza zapisem. Do rzeczywistego obiegu należy zastosować obowiązujący profil danych i procedurę weryfikacji.

[HL7 FHIR R5: pola `DocumentReference.attester`](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.attester) · [HL7: preferowane kody rodzaju poświadczenia](https://hl7.org/fhir/R5/codesystem-composition-attestation-mode.html). Wszystkie identyfikatory są fikcyjne.
