# Moduł 5. DICOM SR: wartość daty i czasu a czas obserwacji

**Cel:** odróżnij czas będący wartością elementu raportu od czasu ukończenia obserwacji zapisanej w tym elemencie. Maksymalnie 8 punktów.

## Teoria

W DICOM SR element o typie `DATETIME` zawiera wartość w `DateTime (0040,A120)`. Jej znaczenie wynika z nazwy pojęcia: może to być na przykład deklarowana godzina początku sesji. `Observation DateTime (0040,A032)` ma inną rolę: opisuje moment ukończenia elementu (dla pomiaru jest to koniec pozyskiwania danych). Różne wartości tych pól same w sobie nie są sprzecznością.

## Rozwiązany przykład

Fikcyjny element „Początek demonstracji” ma wartość `20261220110500+0100`, a jego czas obserwacji to `20261220110800+0100`. Zgłoszony początek to 11:05, a ukończenie bieżącej obserwacji to 11:08 w tej samej strefie, czyli trzy minuty później. Nie oznacza to automatycznie, że demonstracja trwała trzy minuty.

## Zadanie

W ćwiczebnym raporcie obrazowania element „Deklarowany początek sesji demonstracyjnej” ma `Value Type = DATETIME`, `(0040,A120) = 20261220235800+0100` i `(0040,A032) = 20261221000300+0100`.

1. Z którego pola odczytasz deklarowany początek i jaką datę oraz godzinę podasz?
2. Z którego pola odczytasz ukończenie obserwacji i jaki czas podasz?
3. Oblicz odstęp między dwiema chwilami.
4. Czy te pola wystarczają do ustalenia końca sesji? Uzasadnij.

Źródła: DICOM PS3.3 [Document Content Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.17.3.3.html) i [Document Relationship Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.17.3.4.html). Dane są fikcyjne.
