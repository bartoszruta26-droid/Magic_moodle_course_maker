# 5.6 · Zadanie: co tracimy w projekcji maksimum?

**Cel:** oblicz wartość piksela fikcyjnej projekcji i odróżnij metodę jego obliczenia od rodzaju reprezentowanej objętości.

W Enhanced CT `Volumetric Properties` (0008,9206) opisuje związek pikseli z objętością. `Volume Based Calculation Technique` (0008,9207) oznacza metodę obliczenia. W `MAX_IP` piksel reprezentuje maksimum na drodze promienia, a nie zestaw wartości źródłowych.

**Rozwiązany przykład:** wartości 4, 6 i 8 dają w `MAX_IP` wartość 8, chociaż ich średnia wynosi 6. Wybór maksimum usuwa informację o pozostałych wartościach.

## Przypadek testowy

Dwie fikcyjne klatki projekcji X i Y mają `SAMPLED` oraz `MAX_IP`. Jeden promień w X ma źródłowe wartości 3, 10, 5, a promień w Y: 10, 1, 1. Karta Z ma tylko opis `VOLUME`; techniki nie pokazano w wyciągu.

1. Oblicz piksel X i piksel Y oraz średnią dla obu zestawów.
2. Oceń twierdzenie: „Z samych pikseli projekcji można ustalić, czy maksimum było na początku, czy na końcu promienia”. Użyj danych przykładu.
3. Czy z opisu Z można rozstrzygnąć, że technika to `MPR`? Który tag należy odczytać?

Maksymalnie 8 pkt. Liczby są umowne, nie są pomiarami HU.

Źródło: [DICOM PS3.3, C.8.16.2.1.2–3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.16.2.html).
