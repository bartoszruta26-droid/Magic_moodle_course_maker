# 5.6. Projekcja: pozycja obrazu nie jest pozycją maksimum

**Cel:** rozróżnić długość toru, kierunek promienia i punkt opisujący położenie ramki. Zadanie pisemne, 8 pkt.

W rozpatrywanym przykładzie DICOM z `Volumetric Properties=SAMPLED` oraz `MAX_IP` piksel pokazuje maksimum wzdłuż promienia. Metadane geometryczne opisują sposób tworzenia ramki. Nie podają współrzędnych próbki, która dała maksimum.

**Przykład rozwiązany:** w papierowym modelu promień użyty do projekcji środka biegnie wewnątrz objętości od (0,0,0) do (0,6,8) mm. Długość wynosi √(6²+8²)=10 mm. Osobny promień górnego lewego narożnika przecina płaszczyznę środkową w (2,3,4) mm. Ten punkt i długość 10 mm opisują różne rzeczy.

**Do samodzielnego rozwiązania:**
1. W drugiej fikcyjnej ramce promień środka biegnie od (2,1,1) do (2,10,13) mm. Oblicz długość i wskaż, w którym polu geometrycznym ją zapisano.
2. Promień górnego lewego narożnika przecina płaszczyznę środkową w (1,5,7) mm. Wskaż pole dla tych współrzędnych. Co zamiast nich opisuje tu `Image Orientation`?
3. Obie projekcje pokazują taki sam maksymalny sygnał pikseli pośrodku. Czy to dowodzi tego samego położenia jego źródła? Czy odczytana długość to odstęp między dwiema warstwami źródłowymi?

Dane są fikcyjne. [DICOM PS3.3 C.7.6.16.2.3.1](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.3.1).
