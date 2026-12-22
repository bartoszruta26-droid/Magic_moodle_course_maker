# 3.11. Kto potwierdził obserwację, a kto wprowadził ją do systemu?

**Cel:** rozdziel odpowiedzialność za treść wyniku i udział w utworzeniu lub przepisaniu jego zapisu.

## Teoria

W HL7 FHIR R5 `Observation.performer` wskazuje tego, kto odpowiada za stwierdzenie, że wartość obserwacji jest prawdziwa. W zapisie pochodzenia `Provenance.agent.who` wskazuje uczestnika określonej czynności dotyczącej rekordu. Rola tego uczestnika i opis czynności pomagają ustalić, czy chodzi np. o przeniesienie informacji, a nie jej merytoryczne potwierdzenie. Te role mogą wypaść na jedną osobę, ale sam dostęp do formularza lub nazwisko osoby wprowadzającej wartość tego nie dowodzi.

## Rozwiązany przykład

W ćwiczeniu szkolnym instruktorka A potwierdza odczyt 14 umownych jednostek z atrapy stanowiska. Pracownik B przepisuje ten odczyt z podpisanej karty. Obserwacja może wskazywać A w `performer`, a zapis pochodzenia dotyczący przepisania wskazuje B jako `agent.who`. Oba wpisy odpowiadają na różne pytania, mimo że liczba w kartach jest ta sama.

## Ćwiczenie samodzielne

- Formularz X pokazuje osobę C jako odpowiedzialną za obserwację i odrębny zapis pochodzenia, że system D przeniósł wartość bez jej zmiany.
- Formularz Y zawiera tylko ślad, że osoba E wpisała odczyt do katalogu. Nie ma informacji, kto potwierdził wartość.

Dla X wskaż, kto odpowiada za treść, a kto za przeniesienie. Dla Y ułóż jedno zdanie, które zachowuje tę niepewność. Czy brak osoby potwierdzającej w widocznym wykazie oznacza, że liczba jest fałszywa?

## Odpowiedź i uzasadnienie

W X C odpowiada za treść obserwacji, D uczestniczył w jej przeniesieniu. W Y: „Wpis wprowadziła osoba E; w udostępnionym zapisie nie ustalono osoby potwierdzającej wartość”. Brak tej informacji ogranicza możliwość weryfikacji, ale sam w sobie nie dowodzi błędu liczbowego. Przykład dotyczy fikcyjnych danych i nie określa odpowiedzialności zawodowej ani decyzji klinicznych.

Źródła: [HL7 FHIR R5, Observation.performer](https://hl7.org/fhir/R5/observation-definitions.html#Observation.performer) i [Provenance.agent.who](https://hl7.org/fhir/R5/provenance-definitions.html#Provenance.agent.who).
