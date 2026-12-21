# 12.6. Stan zadania, przyczyna i etap to trzy różne informacje

**Cel:** na fikcyjnej karcie pracy zespołu odróżnisz bieżący stan zadania od przyczyny tego stanu i od szczegółowego etapu lokalnej procedury.

## Teoria

W HL7 FHIR R5 pole `Task.status` określa bieżący stan, np. „w toku” lub „wstrzymane”. `Task.statusReason` wyjaśnia, dlaczego zadanie ma **obecny** stan. `Task.businessStatus` pozwala doprecyzować etap przyjęty w lokalnym procesie. Dwa zadania o tym samym statusie mogą być na różnych etapach albo być wstrzymane z różnych powodów. Jeżeli przyczyna nie jest podana, nie wnioskuj jej ze statusu ani z opisu etapu.

## Przykład rozwiązany

Fikcyjna pracownia sprawdza poprawność pliku ćwiczeniowego przed przekazaniem go prowadzącemu. Część pliku zweryfikowano, ale brakuje załącznika:

| Pole | Treść ćwiczeniowa |
| --- | --- |
| `status` | `on-hold` (wstrzymane) |
| `statusReason` | Brak załącznika potrzebnego do przeglądu. |
| `businessStatus` | Zakończono weryfikację nagłówka pliku. |

Po dostarczeniu załącznika zadanie wraca do `in-progress` (w toku), a etap zmienia się na „Weryfikacja załącznika”. Brak załącznika opisywał wcześniejszy stan; nie kopiujemy go jako powodu aktualnego stanu. Jeśli potrzebujemy wcześniejszej przyczyny, szukamy poprzedniej wersji zapisu.

## Ćwiczenie samodzielne

Z dwóch syntetycznych kart odczytaj: (1) czy oba zadania są w tym samym bieżącym stanie, (2) na jakim etapie jest każde z nich, (3) które ma udokumentowaną przyczynę wstrzymania.

- **A:** `on-hold`; etap „Nagłówek sprawdzony”; przyczyna „Brak załącznika”.
- **B:** `on-hold`; etap „Załącznik odebrany”; brak pola przyczyny.

Następnie zapisz, które pole należy sprawdzić, szukając przyczyny **obecnego**, a nie wcześniejszego wstrzymania karty B.

## Odpowiedź i uzasadnienie

Obie karty mają stan `on-hold`, ale różny etap w `businessStatus`. Tylko karta A ma udokumentowaną przyczynę w `statusReason`. W B samo odebranie załącznika nie wyjaśnia, dlaczego zadanie nadal jest wstrzymane. Szukamy `statusReason` w aktualnej wersji; brak pola oznacza brak tej informacji w zapisie, nie brak przyczyny. To ćwiczenie o dokumentowaniu, nie o ocenie klinicznej ani zasadach kierowania pacjentów.

Źródło: [HL7 FHIR R5, Task: Detailed Descriptions](https://hl7.org/fhir/R5/task-definitions.html#Task.statusReason).
