# 3.10. Brak wyniku jednej składowej nie unieważnia drugiej

**Cel:** w fikcyjnej karcie pomiaru umieść powód braku przy właściwej wartości i zachowaj wyniki, które rzeczywiście zapisano.

## Teoria

Obserwacja w HL7 FHIR R5 może mieć składowe, każdą z własnym kodem i wynikiem. `Observation.component.dataAbsentReason` wyjaśnia, dlaczego oczekiwanej wartości tej składowej nie ma. Natomiast `Observation.dataAbsentReason` odnosi się do oczekiwanej wartości głównej `Observation.value[x]`, nie zastępuje powodów przy poszczególnych składowych. Jeżeli obserwacja jest tylko pojemnikiem i wartości głównej w danym przykładzie w ogóle nie przewidziano, nie nazywamy jej brakującą.

## Rozwiązany przykład

Karta szkolnego modelu oddechu wpisuje czas wdechu i czas wydechu jako dwie składowe. Zapisano czas wdechu 2 s. Czujnik modelu przerwał zapis przed pomiarem czasu wydechu. Wartość 2 s zostaje przy pierwszej składowej, a powód „nie wykonano pomiaru” wpisujemy przy drugiej. Nie wpisujemy 0 s, nie przenosimy powodu na cały rekord i nie wyliczamy czasu cyklu z niepełnej pary.

## Zadanie

Makieta karty zawiera trzy osobno nazwane pola: „liczba odnotowanych cykli”, „czas wdechu” i „czas wydechu”. Zapisano 0 cykli w określonym odcinku obserwacji, czas wdechu z oddzielnego cyklu próbnego jest chwilowo niedostępny, a czasu wydechu w tym cyklu nie zmierzono. Nie ustalono żadnej wartości głównej dla pojemnika.

1. Co zapiszesz w każdej składowej?
2. Czy dopiszesz powód braku wartości głównej? Czy na podstawie tych danych można obliczyć długość próbnego cyklu?

## Odpowiedź i uzasadnienie

1. **0 cykli** to odnotowana liczba i pozostaje wynikiem pierwszego pola. Przy czasie wdechu zapisujemy informację, że wynik jest obecnie niedostępny. Przy czasie wydechu opisujemy, że pomiaru nie wykonano. Oba powody należą do konkretnych składowych, nie są wartościami liczbowymi.
2. Nie dopisujemy powodu dla nieprzewidzianej wartości głównej. Długości próbnego cyklu nie da się obliczyć z tych wpisów, a liczba cykli z odrębnego odcinka nie zastąpi dwóch czasów.

Źródło: [HL7 FHIR R5: definicje Observation.dataAbsentReason i Observation.component.dataAbsentReason](https://hl7.org/fhir/R5/observation-definitions.html#Observation.component.dataAbsentReason). Przykłady służą czytaniu dokumentacji na makietach, nie ocenie zdrowia.
