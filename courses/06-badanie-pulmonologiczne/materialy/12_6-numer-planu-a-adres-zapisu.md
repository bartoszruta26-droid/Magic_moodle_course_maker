# 12.6 · Numer planu a adres zapisu planu

**Cel:** rozpoznasz ten sam identyfikator planu w dwóch systemach bez porównywania jedynie lokalnych numerów rekordów.

## Teoria

FHIR R5 rozróżnia identyfikator zasobu i identyfikator biznesowy planu:

- `CarePlan.id` identyfikuje zapis typu CarePlan w obrębie danego serwera. Numer 17 może występować na dwóch serwerach i oznaczać dwa różne zasoby.
- `CarePlan.identifier` opisuje identyfikator planu używany przez organizację lub inny system ewidencji. Porównuj parę `system` i `value`, gdzie `system` określa przestrzeń numeracji. Przy przekazaniu plan może dostać nowe lokalne `id`, a zachować tę parę.

Zgodność pary pomaga powiązać zapisy, ale nie dowodzi, że zawierają tę samą wersję treści albo że wolno je automatycznie scalić.

## Rozwiązany przykład

W fikcyjnym środowisku serwer P ma rekord `CarePlan/17` z parą `https://example.org/rejestr-a` + `P-301`. Serwer Q zapisał jego kopię pod `CarePlan/92` z tą samą parą. Różne numery lokalne nie przeszkadzają rozpoznać wspólny identyfikator planu. Inny rekord na Q może mieć lokalny numer 17, ale parę z `P-302`. Wystąpienie numeru 17 przed i po przekazaniu nie jest więc kryterium powiązania.

## Zadanie

Karta K z serwera P ma lokalne `id` 24 i parę `https://example.org/ewidencja` + `R-8`. W serwerze Q znaleziono trzy fikcyjne zapisy:

| Zapis | Lokalne id | system | value |
|---|---|---|---|
| A | 24 | `https://example.org/inny-rejestr` | R-8 |
| B | 71 | `https://example.org/ewidencja` | R-8 |
| C | 72 | brak w wyciągu | R-8 |

Wskaż, który zapis ma potwierdzoną zgodną parę. Co możesz stwierdzić o C? Jakiej informacji nadal potrzebujesz przed przyjęciem, że treść B jest bieżąca?

## Odpowiedź i uzasadnienie

B ma tę samą parę mimo innego `id`. A ma ten sam numer lokalny i ciąg znaków R-8, lecz należy do innej przestrzeni numeracji. Dla C brakuje potwierdzenia przestrzeni; odczytaj pełny identyfikator, nie zakładaj zgodności. Żeby ocenić aktualność treści B, sprawdź uzgodnioną informację o wersji lub pochodzeniu i samą treść. Numer z innego serwera ani zgodna para nie potwierdzają aktualności.

Źródła: [HL7 FHIR R5, CarePlan.identifier](https://hl7.org/fhir/R5/careplan-definitions.html#CarePlan.identifier), [identyfikator logiczny zasobu](https://hl7.org/fhir/R5/resource.html#id) i [Identifier.system](https://hl7.org/fhir/R5/datatypes-definitions.html#Identifier.system). Dane i adresy są przykładowe; ćwiczenie nie dotyczy prawdziwego przekazania dokumentacji.
