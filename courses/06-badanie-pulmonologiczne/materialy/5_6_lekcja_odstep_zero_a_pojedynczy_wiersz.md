# 5.6. Odstęp równy zero a pojedynczy wiersz lub kolumna

**Cel:** sprawdzić, czy zero w parze DICOM Pixel Spacing odpowiada osi, na której zapisano tylko jedną próbkę. Używamy fikcyjnych tablic, bez obrazów klinicznych.

## Teoria

Pierwsza wartość Pixel Spacing to odległość między środkami kolejnych wierszy w milimetrach, druga to odległość między środkami kolejnych kolumn. DICOM wymaga wartości dodatnich z wyjątkiem osi z jednym wierszem lub jedną kolumną, dla której odpowiednia wartość może wynosić zero. Zero w takim przypadku nie oznacza zerowej grubości warstwy ani nie dostarcza odległości do nieistniejącego sąsiedniego wiersza lub kolumny. Oceniamy wyłącznie tę regułę, nie zgodność całego obiektu ze standardem.

## Przykład rozwiązany

Fikcyjna tablica ma 1 wiersz, 5 kolumn i parę (0; 0,7) mm. Zero jest dopuszczalne w pierwszej pozycji. Między środkami kolumn 1 i 5 są cztery odstępy po 0,7 mm, czyli 2,8 mm. Jeśli przy tych samych wymiarach para wynosiłaby (0,7; 0), zero dotyczyłoby osi o pięciu kolumnach i nie spełniałoby reguły.

## Ćwiczenie samodzielne

- A: 4 wiersze, 1 kolumna; para (0,8; 0) mm.
- B: 4 wiersze, 2 kolumny; para (0,8; 0) mm.
- C: 1 wiersz, 1 kolumna; para (0; 0) mm.

W których tablicach zero jest dopuszczalne? Oblicz odległość między środkami pierwszego i ostatniego wiersza w A. Czy z C można odczytać zasięg fizyczny pojedynczej próbki w dwóch osiach?

## Odpowiedź i uzasadnienie

A spełnia tę regułę: jedna kolumna dopuszcza drugie zero, a odległość pionowa wynosi 3 × 0,8 = 2,4 mm. B jej nie spełnia: dwie kolumny wymagają dodatniego odstępu. C dopuszcza dwa zera, ale nie pozwala na tej podstawie wywnioskować fizycznych wymiarów próbki. Gdy para nie spełnia reguły, nie odwracaj wartości ani nie wstawiaj domyślnej skali, by uzyskać wynik.

Źródło: [DICOM PS3.3, §10.7.1.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_10.7.html#sect_10.7.1.3).
