# 5.4. Podanie kontrastu a jego wykrycie w klatce TK

**Cel:** w fikcyjnych metadanych oddziel informację o rozpoczęciu podania środka od informacji o wykryciu go w danej klatce.

## Teoria

Makro Contrast/Bolus Usage w DICOM odnosi pola do wskazanego środka i określonej klatki. **Agent Administered** `(0018,9342)` informuje, czy podawanie wybranego środka rozpoczęło się do chwili uzyskania klatki. Nie mówi, że podanie już się skończyło. **Agent Detected** `(0018,9343)` informuje, czy środek wykryto w tej klatce; może pozostać bez wartości. Brak podanej wartości nie jest kodem `NO`. Osobne pole nominalnej fazy `(0018,9344)` nie wynika automatycznie z tych dwóch flag.

## Rozwiązany przykład

W papierowej karcie A wpisano dla środka nr 1 `Administered=YES`, `Detected=NO`. Metadane mówią, że podanie już się rozpoczęło, lecz w tej klatce nie odnotowano wykrycia. Nie mówią, że środka nie podano w ogóle, ani nie określają przyczyny niewykrycia. W karcie B jest `Administered=YES` i brak wartości Detected. O wykryciu w B nie rozstrzygamy.

## Zadanie

Porównujesz trzy karty wyłącznie dla umownego środka nr 1:

| Klatka | Agent Administered | Agent Detected | Nominalna faza w wyciągu |
|---|---|---|---|
| C | NO | NO | brak |
| D | YES | YES | brak |
| E | YES | bez wartości | brak |

1. Co w C i D wiadomo o rozpoczęciu podania do czasu klatki?
2. Która karta ma jawne potwierdzenie wykrycia? Jak opisać E, by nie zamienić braku na `NO`?
3. Czy z D wolno przypisać nazwę fazy, gdy jej nie podano?

## Odpowiedź i uzasadnienie

1. W C podanie wybranego środka nie rozpoczęło się do uzyskania klatki; w D już się rozpoczęło. Nie wnioskujemy o innych klatkach ani środkach.
2. **D** ma `Detected=YES`. E: „Podanie rozpoczęte; brak wartości pola o wykryciu dla tej klatki”.
3. Nie. D pozwala odczytać dwa fakty z metadanych, lecz nie nazwę nominalnej fazy ani czas od początku podania.

Źródło: [DICOM PS3.3, C.7.6.16.2.12, Contrast/Bolus Usage Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.12). Wyłącznie fikcyjne metadane. Lekcja nie uczy podawania kontrastu, wyboru protokołu ani rozpoznania.
