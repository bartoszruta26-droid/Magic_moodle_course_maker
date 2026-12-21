# 3.11. Wynik, kategoria i uwaga to trzy różne informacje

**Cel:** rozdzielisz w dokumentacji FHIR R5 wartość obserwacji, jej ocenę kategorialną i notatkę o okolicznościach odczytu.

## Teoria

`Observation.value[x]` przechowuje zgłoszony wynik. `Observation.interpretation` służy do zapisania jego oceny w określonej kategorii, np. „poniżej” albo „powyżej” przyjętego zakresu. `Observation.note` służy do przekazania komentarza o obserwacji. Komentarz o metodzie, niesprawdzonym porównaniu lub warunkach pomiaru nie staje się automatycznie kategorią wyniku. Kategoria „poniżej” również nie zastępuje wartości ani jej jednostki.

## Przykład rozwiązany

Fikcyjna makieta pomiaru w ćwiczeniu z dokumentowania badania daje **22 punkty**. Instruktor zdefiniował dla tej symulacji zakres 15–20 i nadał kategorię „powyżej zakresu ćwiczenia”. Napisał również „Porównano tylko z zakresem makiety”. 22 punkty trafiają do wyniku, kategoria do `interpretation`, komentarz do `note`. Z kartoteki nie należy odczytać „22” z samego kodu kategorii. Zakres makiety nie jest klinicznym przedziałem odniesienia.

## Ćwiczenie samodzielne

Zapis A zawiera 14 punktów, kategorię „poniżej zakresu ćwiczenia” oraz uwagę „Wynik przepisano z karty papierowej”. Zapis B zawiera 14 punktów dla innej wersji makiety; autor napisał „Nie ustalono zgodnego zakresu do porównania” i nie nadał kategorii. Rozdziel pola obu obserwacji. Czy można dopisać do B taką samą kategorię tylko dlatego, że wartości liczbowe są równe?

## Odpowiedź i uzasadnienie

A: wynik **14 punktów**, kategoria **poniżej zakresu ćwiczenia**, notatka **o przepisaniu wyniku**. B: wynik **14 punktów**, notatka **o braku porównywalnego zakresu**, brak przypisanej kategorii. Równa liczba nie ustanawia wspólnego odniesienia. Braku kategorii nie zamieniamy na „w normie”, a notatki nie używamy jako diagnozy. Ćwiczenie pokazuje znaczenie pól, nie kompletne zasoby ani poradę kliniczną.

Źródło: [HL7 FHIR R5, Observation.interpretation i Observation.note](https://hl7.org/fhir/R5/observation-definitions.html#Observation.interpretation).
