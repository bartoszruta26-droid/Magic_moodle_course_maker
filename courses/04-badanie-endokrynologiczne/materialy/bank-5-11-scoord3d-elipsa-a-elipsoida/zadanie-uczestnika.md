# 5.11. Zadanie oceniane: współrzędne 3D nie czynią elipsy elipsoidą

**Cel:** rozpoznać, czy lista punktów SCOORD3D opisuje elipsę, czy elipsoidę, oraz sprawdzić, czy osie elipsoidy mają wspólny środek.

## Teoria i przykład

W DICOM SCOORD3D każda pozycja jest trójką (x, y, z) w określonym układzie odniesienia. **ELLIPSE** ma cztery trójki: końce osi większej, potem mniejszej. **ELLIPSOID** ma sześć trójek: po dwa końce trzech prostopadłych osi przecinających się w środku figury. W trójwymiarowych współrzędnych nadal można zapisać elipsę płaską. Żeby znaleźć środek odcinka, uśrednij parami współrzędne jego końców.

**Przykład rozwiązany:** punkty (−3,0,2), (3,0,2), (0,−1,2), (0,1,2) opisują **ELLIPSE** o środku (0,0,2). Obecność wartości z = 2 nie dodaje trzeciej osi.

## Zadanie (8 pkt)

Wszystkie punkty są w tym samym fikcyjnym układzie odniesienia, w milimetrach.

- **Karta A:** (−4,0,0), (4,0,0), (0,−3,0), (0,3,0).
- **Karta B:** (−4,0,0), (4,0,0), (0,−3,0), (0,3,0), (0,0,−2), (0,0,2).
- **Karta C:** jak B, lecz ostatnią parę zapisano jako (1,0,−2), (1,0,2).

1. Wskaż właściwe typy dla A i B i uzasadnij (2 pkt).
2. Oblicz długości pełnych osi B, nie półosi (2 pkt).
3. Oblicz środki pierwszej i trzeciej osi C. Czy osie mają wspólny środek? (2 pkt)
4. Wyjaśnij, dlaczego sześć punktów nie wystarcza do zaakceptowania C i co należy zrobić z rozbieżnością w fikcyjnym raporcie (2 pkt).

[DICOM PS3.3, C.18.9.1.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.9.html#sect_C.18.9.1.2).
