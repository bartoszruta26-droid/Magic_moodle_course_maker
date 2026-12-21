# 5.11. Czas na obrazie: najpierw ustal wspólną oś

**Cel:** porównasz czasy początku dwóch fikcyjnych akwizycji pomimo różnych przesunięć względem UTC, a brak informacji o przesunięciu oznaczysz jako ograniczenie zamiast dopowiadać godzinę.

## Teoria

W module General Acquisition DICOM pole `Acquisition DateTime (0008,002A)` opisuje początek zbierania danych, natomiast `Acquisition Duration (0018,9073)` podaje czas trwania akwizycji w sekundach. Czas trwania akwizycji nie jest czasem całej wizyty. Jeżeli wartość daty i czasu ma własne przesunięcie, np. `+0200`, odczytaj je z tej wartości. Atrybut `Timezone Offset From UTC (0008,0201)`, jeżeli zapisano go w tej samej instancji, podaje przesunięcie m.in. dla wartości DT bez własnego oznaczenia. Przesunięcia nie dodaje się dwukrotnie. Gdy nie ma ani przesunięcia w wartości, ani wiarygodnej informacji o nim, nie zakładaj, że zapis jest w UTC lub w strefie użytej w drugim pliku.

## Przykład rozwiązany

A: `20300108000100+0100`, czas trwania 90 s. B: `20300107230400+0000`.

A zaczyna się **7 stycznia o 23:01:00 UTC**, a B **7 stycznia o 23:04:00 UTC**. A zaczęła się trzy minuty wcześniej, mimo późniejszej daty na lokalnym zegarze. Na podstawie podanego czasu trwania koniec A wypada o 23:02:30 UTC, czyli 90 s przed początkiem B. To obliczenie z metadanych; nie dowodzi synchronizacji zegarów urządzeń.

## Zadanie samodzielne

- C: `20300107100400+0200`.
- D: `20300107090000`; w tej samej instancji wpisano `(0008,0201) = +0100`.
- E: `20300107090100`; brak atrybutu przesunięcia, brak informacji z innego wiarygodnego źródła.

Przelicz C i D na UTC, uporządkuj ich początki i podaj różnicę w minutach. Czy da się jednoznacznie wstawić E między C i D? Uzasadnij.

## Odpowiedź i uzasadnienie

C to 08:04 UTC, a D 08:00 UTC tego samego dnia. D zaczęła się o cztery minuty wcześniej. E nie da się wiarygodnie wstawić na tę oś: przy `+0100` byłoby 08:01 UTC, lecz przy `+0200` byłoby 07:01 UTC. Dane z pliku D nie dopisują automatycznie przesunięcia do E. To pracownia odczytu metadanych, nie interpretacja kliniczna.

Źródła: [DICOM PS3.3, General Acquisition Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.10.html) oraz [DICOM PS3.3, Timezone Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.12.5.html).
