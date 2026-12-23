# 4.1. Udostępniono wynik, ale czy odbiorca zapoznał się z tą wersją?

**Cel:** rozdzielić dostępność wyniku, potwierdzony odczyt konkretnej wersji i potwierdzenie zrozumienia treści.

## Teoria

W FHIR R5 `Observation.issued` opisuje chwilę udostępnienia danej wersji obserwacji. Nie jest potwierdzeniem, że określony odbiorca ją otworzył. Osobny wiarygodny dziennik może potwierdzić, która wersja była wyświetlona i kiedy. Nawet potwierdzenie wyświetlenia nie dowodzi przeczytania ze zrozumieniem. Raport powinien wyraźnie wskazać, jakie zdarzenie zostało sprawdzone.

## Przykład rozwiązany

Fikcyjny wynik X v1 udostępniono o 09:00, a v2 o 10:00. Dziennik testowy potwierdza wyświetlenie v1 o 09:20, lecz nie zawiera obserwacji po udostępnieniu v2. Wiadomo, że v2 była dostępna od 10:00 pod przyjętymi warunkami dostępu, nie wiadomo natomiast, czy odbiorca później ją otworzył. 60 minut między udostępnieniami nie jest czasem reakcji odbiorcy.

## Ćwiczenie samodzielne

W trzech fikcyjnych próbach każda wersja v2 była dostępna od 13:15. O 13:30 odnotowano:

| Karta | Zapis kontrolny |
|---|---|
| A | Wyświetlono v2 właściwego wyniku. |
| B | Otworzono katalog, ale nie odnotowano identyfikatora wersji wyniku. |
| C | Nie wykonano kontroli po udostępnieniu. |

1. Dla każdej karty zapisz, czy dostępność oraz wyświetlenie v2 są potwierdzone.
2. W której można obliczyć odstęp między udostępnieniem a wyświetleniem v2?
3. Czy z A wynika, że odbiorca rozumie treść? Wskaż, o jaką dodatkową informację można zapytać w ramach dydaktycznego ćwiczenia, bez zmieniania danych.

## Odpowiedź i uzasadnienie

Dostępność v2 potwierdzono we wszystkich kartach zgodnie z opisem scenariusza. Tylko A potwierdza wyświetlenie konkretnej wersji; odstęp wynosi 15 minut. W B potwierdzono otwarcie katalogu, lecz nie wyświetlenie v2. W C w ogóle nie dokonano odczytu kontrolnego. Dla A można dodatkowo poprosić uczestnika o opisanie własnymi słowami różnicy między poprzednią a obecną wersją; ocena odpowiedzi dotyczy zrozumienia, nie samego wyświetlenia. Sam zapis wydania wersji nie udowadnia tych zdarzeń.

Źródło: [HL7 FHIR R5, Observation.issued](https://hl7.org/fhir/R5/observation-definitions.html). Dzienniki są fikcyjne, bez danych pacjentów i bez interpretacji medycznej.
