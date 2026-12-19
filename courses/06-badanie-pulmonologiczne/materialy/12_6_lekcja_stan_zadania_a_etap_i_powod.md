# 12.6. Stan zadania, etap lokalny i powód wstrzymania

**Cel:** w fikcyjnej karcie przekazania dokumentacji odróżnisz ogólny stan zadania od etapu pracy i przyczyny wstrzymania. Materiał nie dotyczy danych osób ani obsługi pilnych sytuacji.

## Teoria

FHIR R5 oddziela trzy informacje w zasobie `Task`:

- `status`: bieżący stan zadania we wspólnym słowniku, np. `in-progress` (w toku), `on-hold` (wstrzymane) lub `completed` (ukończone).
- `businessStatus`: bardziej szczegółowy etap według lokalnego obiegu, np. „kontrola kompletu załączników”. To nie jest zamiennik dla ogólnego statusu.
- `statusReason`: przyczyna bieżącego stanu, np. „brakuje załącznika z listą wyposażenia”. Powód wcześniejszego stanu odczytuje się z historii, nie z pola bieżącego.

## Rozwiązany przykład

W fikcyjnym zespole weryfikacja pakietu szkoleniowego została zatrzymana. Koordynator podaje, że zespół jest na etapie kontroli dokumentów i brakuje jednego załącznika. W karcie zapisz `status = on-hold`, etap „kontrola dokumentów” i powód „brak załącznika”. Po dosłaniu pliku koordynator potwierdza wznowienie. Wtedy `status = in-progress`, etap na razie ten sam, a starego powodu nie przenosimy jako przyczyny bieżącego stanu. Dosłanie pliku nie oznacza jeszcze ukończenia kontroli.

## Samodzielna praktyka

W fikcyjnym obiegu przed przekazaniem instrukcji trzeba porównać dwie wersje i zapisać wynik porównania.

| Wpis | Informacja od koordynatora |
| --- | --- |
| A | Porównanie trwa. |
| B | Porównanie wstrzymano, bo druga wersja nie jest dostępna. |
| C | Obydwie wersje dotarły, zespół porównał je i potwierdził zapis wyniku. |

Przypisz każdemu wpisowi ogólny stan, nazwę lokalnego etapu i, gdzie znany, powód wstrzymania. Wyjaśnij, czy sama wiadomość „druga wersja dotarła” wystarczyłaby zamiast wpisu C.

### Odpowiedź i uzasadnienie

A: `in-progress`, „porównanie wersji”, bez odnotowanego powodu wstrzymania. B: `on-hold`, ten sam etap, powód „brak dostępu do drugiej wersji”. C: `completed`, lokalny etap końcowy „wynik porównania zapisany”, bez bieżącego powodu wstrzymania. Samo otrzymanie pliku zmienia warunki pracy, ale nie potwierdza porównania ani zapisu. Nie zmieniaj statusu na ukończony bez informacji o wykonaniu obu kroków.

Źródło: [HL7 FHIR R5: definicje Task.status, statusReason i businessStatus](https://hl7.org/fhir/R5/task-definitions.html#Task.status).
