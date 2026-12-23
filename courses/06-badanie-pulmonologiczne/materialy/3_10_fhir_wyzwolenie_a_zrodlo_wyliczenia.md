# 3.10. Co uruchomiło pomiar, a z czego obliczono wynik?

**Cel:** rozdzielić powód wykonania obserwacji od danych, na których oparto jej wynik.

## Teoria

W HL7 FHIR R5 pole `triggeredBy` wskazuje inną obserwację, która doprowadziła do wykonania bieżącej; powód jest relacją opisaną m.in. kodem rodzaju. `derivedFrom` wskazuje źródło wykorzystane do uzyskania wyniku. Te dwa pytania nie są zamienne: „dlaczego wykonano?” i „z czego powstał wynik?”. Same odsyłacze nie podają wartości ani wzoru obliczenia.

## Przykład rozwiązany

Na papierowym stanowisku dydaktycznym wynik W ma `triggeredBy: A (repeat)` i `derivedFrom: B, C`. A spowodowała wykonanie powtórki. B i C są zadeklarowanymi źródłami W. Z tej karty nie ma podstaw, aby doliczyć A do danych użytych w obliczeniu albo uznać, że wynik W jest średnią B i C.

## Zadanie

W dwóch fikcyjnych kartach zapisano następujące odsyłacze:

| Wynik | `triggeredBy` | `derivedFrom` |
|---|---|---|
| U | D (repeat) | E i F |
| V | D (repeat) | D i G |

Wskaż obserwację inicjującą oba wyniki, liczbę jawnych źródeł każdego wyniku oraz wiersz, w którym D ma obie role. Czy z tych informacji można obliczyć U lub V?

## Odpowiedź i uzasadnienie

D inicjuje oba wyniki. Każdy ma dwa jawnie wskazane źródła, ale dla U są to E i F, a dla V D i G. D pełni obie role tylko przy V. Nie znamy wartości ani metody, więc nie możemy wyliczyć żadnego wyniku. Przykład jest uproszczonym zapisem dydaktycznym, nie pełnym dokumentem FHIR ani wskazaniem do powtórki badania.

Źródło: [HL7 FHIR R5, Observation: definicje pól](https://hl7.org/fhir/R5/observation-definitions.html#Observation.triggeredBy).
