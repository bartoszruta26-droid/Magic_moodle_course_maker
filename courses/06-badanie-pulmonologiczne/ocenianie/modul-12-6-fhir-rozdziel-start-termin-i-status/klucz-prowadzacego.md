# Klucz dla prowadzącego: dwa terminy celu

1. `Goal.startCodeableConcept`: zdarzenie „udostępnienie materiałów”; nie dodajemy równolegle `startDate`. `Goal.statusDate`: 2 lipca. Dla A `Goal.target.dueDate` to 12 lipca, a dla B w odrębnym elemencie `Goal.target` to 16 lipca.
2. Przywracamy zdarzenie zamiast daty akceptacji jako początek. Przywracamy termin A przy A, nie usuwając terminu B. Sam termin nie dowodzi wykonania ani osiągnięcia kryterium, podobnie jak sama akceptacja nie dowodzi udostępnienia materiałów.

## Rubryka (8 punktów)
- 2 pkt: wybór wariantu zdarzeniowego i właściwe zdarzenie, po 1 pkt.
- 1 pkt: data akceptacji pozostaje datą statusu.
- 2 pkt: po 1 pkt za prawidłowy termin powiązany z każdym kryterium.
- 2 pkt: po 1 pkt za sprostowanie błędnej daty rozpoczęcia i przywrócenie osobnego terminu A.
- 1 pkt: odróżnienie terminu od potwierdzenia wykonania lub osiągnięcia.

Uznaj równoważny opis bez znajomości składni JSON. To ćwiczenie dokumentacyjne, nie zalecenie kliniczne. Klucza nie dołączaj do materiału uczestnika.
