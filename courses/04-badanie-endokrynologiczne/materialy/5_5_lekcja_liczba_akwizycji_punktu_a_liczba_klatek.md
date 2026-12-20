# 5.5. Powtórzenia odczytu punktu w MR nie są liczbą klatek

**Cel:** rozróżnić w Enhanced MR liczbę zapisanych klatek od maksymalnej liczby pobrań punktu w przestrzeni k.

## Teoria

Przestrzeń k to reprezentacja danych pomiarowych wykorzystywana do rekonstrukcji obrazu MR. W makrze **MR Averages** pole **Number of Averages** `(0018,0083)` podaje, ile razy maksymalnie pobrano dowolny punkt tej przestrzeni dla danej klatki. Nie mówi, że każdy punkt pobrano tyle samo razy. Osobne pole **Number of Frames** `(0028,0008)` liczy zapisane klatki w instancji wieloklatkowej. W tabeli Enhanced MR makro MR Averages jest wymagane dla Image Type `ORIGINAL` lub `MIXED`; w samym makrze Number of Averages jest wymagane dla klatki o Frame Type `ORIGINAL` i może wystąpić w pozostałych.

## Przykład rozwiązany

Fikcyjna instancja ma **Number of Frames = 12**. Dla jednej z klatek `ORIGINAL` widnieje **Number of Averages = 3**. W zapisie jest 12 klatek, a dla tej klatki maksymalna liczba pobrań pojedynczego punktu wynosi 3. Nie mnożymy 12 przez 3, by ustalić liczbę klatek, i nie wnioskujemy, że każdy punkt odczytano trzy razy.

## Zadanie samodzielne

W fikcyjnej instancji wieloklatkowej Image Type to `MIXED`, Number of Frames wynosi 18, a makro MR Averages jest obecne. W klatce A (`ORIGINAL`) pole Number of Averages ma wartość 2. W klatce B (`DERIVED`) pole pozostawiono nieobecne.

1. Ile klatek opisuje nagłówek instancji? Co oznacza liczba 2 dla klatki A?
2. Czy brak pola w B oznacza automatycznie wartość 1? Co by się zmieniło, gdyby brak dotyczył A?
3. Czy z tych liczb można wyliczyć całkowitą liczbę wszystkich pobrań punktów dla całej instancji?

### Odpowiedź i uzasadnienie

1. **18 klatek.** Dla A wartość **2** to maksymalna liczba pobrań pojedynczego punktu przestrzeni k, nie kolejna liczba klatek.
2. **Nie.** Dla `DERIVED` pole może nie być podane; brak nie ustanawia wartości domyślnej. Dla `ORIGINAL` brak tego pola nie spełnia podanego warunku makra. Wyraz `MIXED` w nagłówku nie zwalnia klatki A z jej własnego warunku.
3. **Nie.** Nie znamy liczby pobrań każdego punktu ani pełnego rozkładu akwizycji. Maksimum z pojedynczej klatki nie opisuje całej instancji.

Ćwiczenie dotyczy metadanych i fikcyjnego rekordu, nie jakości klinicznej ani ustawiania aparatu.

**Źródła:** DICOM PS3.3 [MR Averages, C.8.13.5.10](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.8.13.5.10.html), [Enhanced MR, A.36.2.4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_a.36.2.4.html) i [Multi-frame, C.7.6.6](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.6.html).
