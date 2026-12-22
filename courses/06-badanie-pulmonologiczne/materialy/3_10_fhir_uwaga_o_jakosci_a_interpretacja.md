# 3.10. Uwaga o jakości pomiaru to nie interpretacja wyniku

**Cel:** Rozdzielisz w zapisie obserwacji wartość, wynik porównania z ustaloną regułą i komentarz o wiarygodności pomiaru.

## Teoria

W HL7 FHIR R5 pole `Observation.interpretation` służy do zapisania, jak odczytano znaczenie wyniku, np. że jest niższy lub wyższy od wartości odniesienia. Pole `Observation.note` służy do dodatkowego opisu, np. dlaczego odczyt może być niewiarygodny. Uwaga o poruszeniu czujnika nie jest równoznaczna z kodem „wynik niski”. I odwrotnie: kod „wynik niski” nie mówi sam z siebie, czy sprawdzono jakość sygnału.

Brak flagi nie jest flagą „w normie”. Uwaga może współistnieć z interpretacją, jeśli obie są faktycznie znane i dotyczą tej samej obserwacji. Nie dodawaj flagi przez zgadywanie. Szczegółowe kodowanie jakości zależy od przyjętego profilu wymiany danych; tu ćwiczymy rozróżnienie treści, nie wdrożenie profilu.

## Rozwiązany przykład

Na trenażerze pojawiła się liczba 19. Operator zauważył, że uchwyt czujnika się poruszył, a sygnał był niestabilny. Fikcyjna instrukcja nakazuje zachować surowy odczyt do omówienia, lecz nie kwalifikować go według zakresu porównawczego. W notatce wpisujesz „Ruch uchwytu, sygnał niestabilny”. Nie dopisujesz „niski”, „wysoki” ani „w normie”. Tak pozostaje czytelne, co odczytano i czego nie ustalono.

## Zadanie do samodzielnego wykonania

Na stanowisku szkoleniowym trenażer ma umowny przedział od 12 do 18 jednostek. Interpretację wpisuje się tylko dla stabilnego odczytu. Zdecyduj, co zapiszesz jako interpretację, a co jako notatkę w dwóch oddzielnych obserwacjach.

| Próba | Odczyt | Opis operatora |
| --- | ---: | --- |
| A | 19 | Sygnał stabilny, użyto uchwytu szkoleniowego nr 2 |
| B | 19 | Na wyświetlaczu wystąpiły przerwy; brak podstaw do kwalifikacji odczytu |

### Odpowiedź i uzasadnienie

- **A:** interpretacja „powyżej umownego przedziału”, bo odczyt jest stabilny i 19 > 18. Informacja o użytym uchwycie może zostać w `note`, jeżeli pomaga w odtworzeniu warunków.
- **B:** w `note` odnotuj przerwy i brak podstaw do kwalifikacji. Nie wpisuj flagi. Obie liczby są takie same, lecz tylko dla A spełniony jest warunek ćwiczenia. Liczba 19, zakres i decyzja o zapisie surowego odczytu dotyczą wyłącznie trenażera, a nie oceny zdrowia.

**Źródło:** HL7 FHIR R5, [`Observation.interpretation`](https://hl7.org/fhir/R5/observation-definitions.html#Observation.interpretation) i [`Observation.note`](https://hl7.org/fhir/R5/observation-definitions.html#Observation.note).
