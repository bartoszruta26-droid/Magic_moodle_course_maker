# 5.11. DICOM SR: ciąg tekstu czy niezależne pozycje?

**Cel:** rozpoznać, które pozycje raportu strukturalnego tworzą wspólną wypowiedź, a które zachowują samodzielny sens.

## Teoria i rozwiązany przykład

W DICOM SR pole Continuity of Content (0040,A050) określa, czy bezpośrednio zawarte pozycje kontenera tworzą ciąg tekstu (`CONTINUOUS`), czy są oddzielnymi pozycjami (`SEPARATE`). Dotyczy relacji `CONTAINS`; kontekst obserwacji nie staje się częścią zdania. Kontener zagnieżdżony określa tę właściwość dla własnych pozycji.

Przykład: w kontenerze `CONTINUOUS` pozycje `TEXT` „Znacznik ma szerokość” i `NUM` 7 mm, obie z relacją `CONTAINS`, można przedstawić jako „Znacznik ma szerokość 7 mm”. Pozycja z relacją `HAS OBS CONTEXT` nie dopisuje trzeciego fragmentu do tego zdania.

## Ćwiczenie samodzielne (8 pkt)

Poniżej uproszczone drzewo szkoleniowe. Wszystkie wartości dotyczą fikcyjnego fantomu pomiarowego; pominięto atrybuty niepotrzebne w zadaniu.

- Kontener A: `SEPARATE`
  - `CONTAINS` → `TEXT`: „Ćwiczenie z fantomem”
  - `CONTAINS` → kontener B: `CONTINUOUS`
    - `CONTAINS` → `TEXT`: „Odcinek kontrolny ma długość”
    - `CONTAINS` → `NUM`: 18 mm
    - `HAS OBS CONTEXT` → „sesja szkoleniowa 2”
  - `CONTAINS` → `TEXT`: „Drugiej próby nie zapisano”

1. Zapisz dwa samodzielne wpisy tekstowe A i wskaż, gdzie w tej kolejności znajduje się B.
2. Zrekonstruuj wypowiedź B, zachowując liczbę i jednostkę.
3. Wskaż pozycję, której nie należy dopisać do wypowiedzi B, i wyjaśnij dlaczego.
4. Czy zmiana samej flagi A na `CONTINUOUS` zmienia flagę B lub wartość 18 mm? Uzasadnij.

[Źródło: DICOM PS3.3, C.18.8.1.1, Continuity of Content](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.8.html#sect_C.18.8.1.1). To ćwiczenie z odczytu struktury, nie pełny przykład kodowania SR ani interpretacja kliniczna.
