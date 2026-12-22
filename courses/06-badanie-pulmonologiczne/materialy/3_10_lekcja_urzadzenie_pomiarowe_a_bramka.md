# 3.10. Urządzenie wykonujące pomiar a bramka przekazująca wynik

**Cel:** w fikcyjnym przebiegu rozpoznasz urządzenie, które wytworzyło wynik, i nie pomylisz go z urządzeniem tylko przekazującym dane.

## Teoria

W FHIR R5 pole `Observation.device` może wskazywać urządzenie pomiarowe (`Device`) albo stosowny opis jego kanału lub ustawień (`DeviceMetric`), zgodnie z kontekstem zapisu. Nie jest polem na bramkę, która tylko przekazuje już wytworzony wynik. Informacja o udziale bramki może wymagać osobnego zapisu pochodzenia danych (`Provenance`), jeśli jest istotna dla danego procesu. Nie trzeba uzupełniać pola urządzenia domysłem tylko dlatego, że znamy nadawcę wiadomości. [HL7 FHIR R5: Observation.device](https://hl7.org/fhir/R5/observation-definitions.html#Observation.device).

## Przykład rozwiązany

W fikcyjnym ćwiczeniu urządzenie `Device/symulator-a` tworzy odczyt. Bramka `Device/bramka-1` przesyła go bez przeliczenia. W `Observation.device` wskazujemy `Device/symulator-a`. To, że bramka jest ostatnim nadawcą, nie czyni jej źródłem pomiaru.

## Ćwiczenie samodzielne

- **Zapis P:** symulator B utworzył odczyt. W dokumentacji ćwiczenia znany jest konkretny kanał opisany w `DeviceMetric/sym-b-kanal-2`; wymagane jest wskazanie właśnie kanału pomiarowego. Wiadomość wysłała bramka 1.
- **Zapis Q:** bramka 1 przekazała gotowy odczyt, ale w wyciągu utracono informację o urządzeniu pomiarowym i kanale. Nie ma innego wiarygodnego źródła tej informacji na tym etapie.

1. Co wpiszesz w `Observation.device` dla P i Q przy podanych założeniach?
2. Czy wspólna bramka dowodzi wspólnego urządzenia pomiarowego? Jak rozdzielisz w notatce to, co wiadomo, od tego, czego nie wiadomo?

## Odpowiedź i uzasadnienie

1. **P:** odsyłacz do `DeviceMetric/sym-b-kanal-2` spełnia założenie o konkretnym kanale. **Q:** w podstawowym FHIR R5 pole jest opcjonalne, więc go nie uzupełniamy bez danych; ewentualne wymagania profilu wymagałyby osobnego sprawdzenia.
2. **Nie.** Jedna bramka może przekazywać odczyty z różnych urządzeń. Bezpieczna notatka brzmi: „Oba zapisy przesłała bramka 1; w P znamy kanał, w Q źródło pomiaru nieustalone”. Nie wnioskujemy stąd o dokładności lub ważności wyniku.

Przykład dotyczy dokumentacji, nie interpretacji klinicznej ani konfiguracji sprzętu. [Program kursu](../course.md).
