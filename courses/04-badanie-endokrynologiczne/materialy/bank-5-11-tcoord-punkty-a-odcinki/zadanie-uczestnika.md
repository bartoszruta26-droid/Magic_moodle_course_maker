# 5.11. Cztery chwile czy dwa odcinki czasu?

**Cel:** rozpoznasz z kodu DICOM TCOORD, czy cztery znaczniki wskazują chwile, czy przedziały. Zadanie na 8 pkt; metadane i przebiegi są fikcyjne.

## Teoria i przykład

W TCOORD pole Temporal Range Type określa, jak czytać listę wartości. MULTIPOINT oznacza kilka osobnych chwil. SEGMENT oznacza jeden przedział między dwiema chwilami. MULTISEGMENT oznacza kilka przedziałów, z których każdy ma dwie granice. Referenced Time Offsets podaje chwile w sekundach od początku danych źródłowych, nie od startu odtwarzacza.

Przykład: wartości 1, 2, 4, 6 dla MULTIPOINT oznaczają cztery chwile. Te same wartości w MULTISEGMENT oznaczają przedziały od 1 do 2 s i od 4 do 6 s. Ich łączna długość to 3 s, a nie 5 s od pierwszej do ostatniej granicy.

## Zadanie

Karty dotyczą tego samego fikcyjnego przebiegu, a offsety zapisano od początku tego przebiegu.

| Karta | Temporal Range Type | Referenced Time Offsets |
|---|---|---|
| A | MULTIPOINT | 0,5; 1,5; 3,0; 5,0 |
| B | MULTISEGMENT | 0,5; 1,5; 3,0; 5,0 |
| C | SEGMENT | 1,5; 3,0 |

1. Co dokładnie oznacza lista w karcie A? Czy wyznacza cztery przedziały?
2. Zapisz oba przedziały B, podaj ich łączną długość i długość przerwy między nimi.
3. Podaj długość C i wyjaśnij, czy ten przedział jest odcinkiem z karty B.
4. Od jakiego początku liczy się podane sekundy? Czy same offsety wskazują godzinę zegarową?

Źródło: [DICOM PS3.3, C.18.7 Temporal Coordinates Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.7.html).
