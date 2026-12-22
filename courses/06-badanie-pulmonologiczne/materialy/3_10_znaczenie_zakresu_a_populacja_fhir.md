# 3.10. Ten sam przedział, różne znaczenie w dokumentacji

**Cel:** sprawdzisz, czy zakres w fikcyjnym rekordzie FHIR R5 jest zakresem normalnym, czy terapeutycznym. Oddzielisz to od informacji, dla kogo dany zakres zapisano.

## Teoria

Pole **Observation.referenceRange.type** określa znaczenie zakresu, np. normalny lub terapeutyczny. **appliesTo** określa populację, do której zakres się odnosi. To różne informacje, nawet jeśli granice liczbowe są identyczne. W bazowym FHIR R5 bez pola `type` przyjmuje się znaczenie zakresu normalnego. Przy wielu zakresach standard zaleca jawne podanie typu; brak typu nie pozwala potraktować wpisu jako zakresu terapeutycznego.

## Rozwiązany przykład

W fikcyjnym eksporcie dwa wpisy mają granice 10–14 i tę samą jednostkę. Pierwszy ma znaczenie „normalny” dla grupy A, drugi „terapeutyczny” dla grupy A. Wartość 12 mieści się liczbowo w obu, lecz dwa wpisy odpowiadają na różne pytania. Nie usuwamy jednego jako duplikatu. Podpis „normalny” nie nadaje wartości 12 indywidualnego celu leczenia.

## Samodzielna praktyka

W kolejnym fikcyjnym rekordzie wszystkie zakresy są w tej samej jednostce:

| Wpis | Granice | Typ | Populacja |
| --- | --- | --- | --- |
| 1 | 24–28 | Nie zapisano pola | Grupa A |
| 2 | 24–28 | Terapeutyczny | Grupa A |
| 3 | 30–34 | Normalny | Grupa B |

Pomiar szkoleniowy ma wartość 27, a grupy w jego opisie nie podano. Wskaż, któremu wpisowi FHIR przypisuje domyślne znaczenie, czego nadal nie wiesz o tej obserwacji i czy możesz opisać wpisy 1 i 2 jedną wspólną etykietą.

## Odpowiedź i uzasadnienie

Domyślne znaczenie „zakres normalny” dotyczy wpisu 1, nie wpisu 2 z jawnym typem terapeutycznym. Nie wiemy, czy obserwacja dotyczy grupy A, czy B; liczba 27 nie ustala populacji. Wpisy 1 i 2 trzeba zachować oddzielnie, mimo tych samych granic. W raporcie warto pokazać, że typ wpisu 1 przyjęto zgodnie z regułą FHIR, a nie odczytano go wprost. W praktyce znaczenie kliniczne ustala wykwalifikowany zespół na podstawie pełnego kontekstu.

Źródło: [HL7 FHIR R5, Observation.referenceRange.type oraz appliesTo](https://hl7.org/fhir/R5/observation-definitions.html#Observation.referenceRange.type). Fikcyjne liczby nie są wartościami referencyjnymi, zaleceniami ani progami dla badań pulmonologicznych.
