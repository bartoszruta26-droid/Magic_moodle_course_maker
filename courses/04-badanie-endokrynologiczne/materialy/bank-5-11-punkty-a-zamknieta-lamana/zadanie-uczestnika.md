# Zadanie 5.11. Te same punkty: znaczniki, łamana czy obrys?

**Cel:** rozpoznać, czy zapis DICOM SCOORD koduje punkty, odcinki czy zamknięty obrys, i obliczyć długość łamanej na fikcyjnej siatce. **Maksimum: 8 pkt.**

W SCOORD współrzędne obrazu zapisuje się parami (kolumna, wiersz). Typ `MULTIPOINT` oznacza znaczniki w różnych punktach, a `POLYLINE` łączy kolejne wierzchołki. Sam typ `POLYLINE` nie dopisuje brakującego odcinka zamykającego.

**Przykład rozwiązany:** dla punktów P=(1,1) i Q=(1,3) typ `MULTIPOINT` pokaże dwa znaczniki. Typ `POLYLINE` z tym samym ciągiem opisze odcinek P–Q o długości 2 jednostek siatki.

W zadaniu użyj punktów **A=(2,2), B=(5,2), C=(5,6)** w obrębie jednej fikcyjnej klatki. Jedna jednostka siatki jest taka sama w obu osiach rysunku; nie podano przelicznika na milimetry.

1. Porównaj `MULTIPOINT` A,B,C oraz `POLYLINE` A,B,C. Wypisz odcinki kodowane przez każdy zapis. (2 pkt)
2. Policz łączną długość `POLYLINE` A,B,C i powiedz, czy zapis jest zamknięty. (2 pkt)
3. Zmień listę A,B,C tak, aby powstał obrys zamknięty bez zmiany kolejności tych trzech wierzchołków. Policz jego obwód. (2 pkt)
4. Kolega przesortował wiersze na B,A,C i otrzymał inną długość otwartej łamanej. Oblicz nową długość i wyjaśnij, czy którakolwiek z tych liczb jest odległością w milimetrach. (2 pkt)

**Źródło:** [DICOM PS3.3, C.18.6, Spatial Coordinates Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.6.html). Materiał ćwiczeniowy, bez obrazów klinicznych.
