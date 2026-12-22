# Moduł 3.10 · Jedna liczba, ale który zakres? (8 pkt)

**Cel:** dobierzesz zakres odniesienia do właściwego miejsca wyniku w syntetycznym zapisie FHIR R5. To ćwiczenie z dokumentacji, nie interpretacja kliniczna.

## Teoria i rozwiązany przykład

W FHIR R5 pole `Observation.referenceRange` opisuje zakres odniesienia na poziomie obserwacji, a `Observation.component.referenceRange` umożliwia zapisanie zakresu dla konkretnej składowej. Brak zakresu przy składowej nie oznacza, że można skopiować zakres z poziomu obserwacji albo sąsiedniej składowej. W tej makiecie porównujemy wyłącznie liczby w identycznych, umownych jednostkach.

Przykład: wynik główny to 12, zakres główny 9–13. W składowej X wynik to także 12, lecz jej własny zakres wynosi 14–19. Liczba główna mieści się w przypisanym jej zakresie, a liczba X jest poniżej swojego. To dwa różne porównania, nie sprzeczność i nie diagnoza.

## Samodzielna praktyka

| Miejsce wyniku | Kod fikcyjny | Wartość | Zakres wpisany przy wyniku |
|---|---|---:|---|
| Poziom obserwacji | G | 21 | 20–25 |
| Składowa A | A | 21 | 15–19 |
| Składowa B | B | 21 | brak |
| Składowa C | C | 18 | 17–22 |

1. Dla G, A, B i C wpisz: „w zakresie”, „poza zakresem” albo „nie można porównać na podstawie rekordu”. Uzasadnij wybór wskazaniem właściwego zakresu lub jego braku. (4 pkt)
2. Ktoś wpisał automatycznie „B: w zakresie 20–25”. Wyjaśnij błąd i zaproponuj bezpieczny komunikat zastępczy. (2 pkt)
3. W kopii rekordu pojawia się własny zakres B: 22–26, a wartość B się nie zmienia. Jak zmienił się wynik porównania i czego nadal nie można z niego wnioskować? (2 pkt)

[Źródło: HL7 FHIR R5, Observation.component.referenceRange](https://hl7.org/fhir/R5/observation-definitions.html#Observation.component.referenceRange).
