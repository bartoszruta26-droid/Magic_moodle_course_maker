# Zadanie oceniane: dwie ramki, dwa środki kontrastowe

**Cel:** przypisz zapis o rozpoczęciu podania, wykryciu i fazie do właściwej pary ramka–środek. Maksymalnie 8 pkt.

DICOM w sekwencji Contrast/Bolus Usage wiąże opis z numerem konkretnego środka i ramką. *Administered* dotyczy rozpoczęcia podania do czasu rejestracji ramki. *Detected* mówi o wykryciu w ramce; pusta wartość jest dopuszczona, gdy urządzenie nie potrafi wykryć danego środka. *Phase* to etykieta fazy nominalnej, nie zegar. To ćwiczenie z metadanych, bez rzeczywistych badań i bez zaleceń klinicznych.

**Rozwiązany przykład:** ramka R0, środek nr 4: *Administered* = YES, *Detected* = NO. Opis potwierdza rozpoczęcie podania środka 4, ale nie jego wykrycie w R0. Nie mówi, co zdarzyło się z innym środkiem.

| Ramka | Środek | Administered | Detected | Phase |
|---|---:|---|---|---|
| R1 | 1 | YES | YES | ARTERIAL |
| R1 | 2 | YES | pusta wartość | nie dotyczy ćwiczenia |
| R2 | 1 | YES | NO | DELAYED |

Dla środka 2 w R2 ćwiczenie nie dostarcza żadnego wpisu. Tabela jest wycinkiem, nie pełnym obiektem DICOM. Załóż, że urządzenie nie potrafiło wykrywać środka 2.

1. Opisz zapis dla środka 1 w R1 i R2, bez dopisywania wyniku do niewskazanej ramki (3 pkt).
2. Wyjaśnij różnicę między pustym *Detected* w R1 a brakiem całego wpisu (środek 2 w R2). Czy któryś oznacza *Detected* = NO? (3 pkt)
3. Oceń zdanie: „R2 zapisano dokładnie pięć minut po rozpoczęciu podania, bo podano DELAYED”. Co należałoby porównać, aby obliczyć upływ czasu? (2 pkt)

[Źródło: DICOM PS3.3, C.7.6.16.2.12](https://dicom.nema.org/medical/dicom/2026c/output/chtml/part03/sect_C.7.6.16.2.html).
