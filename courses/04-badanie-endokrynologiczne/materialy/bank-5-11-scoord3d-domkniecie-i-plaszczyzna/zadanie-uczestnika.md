# 5.11. Zadanie oceniane: domknięcie i płaskość w DICOM SCOORD3D

**Cel:** sprawdzić, czy lista punktów spełnia warunki typu POLYGON, oraz uzasadnić, kiedy poprawniejszy jest typ POLYLINE.

## Teoria i przykład

SCOORD3D w raporcie strukturalnym DICOM opisuje pozycje w przestrzeni jako uporządkowane trójki (x, y, z) w określonym układzie odniesienia. Typ **POLYGON** wymaga domknięcia przez powtórzenie pierwszego punktu na końcu oraz współpłaszczyznowości wszystkich punktów. Typ **POLYLINE** opisuje połączone odcinki; punkty nie muszą leżeć w jednej płaszczyźnie. Rozpatrujemy tu tylko te warunki geometrii, a nie wszystkie wymagania wybranego szablonu raportu.

**Przykład rozwiązany:** (0,0,1) → (2,0,1) → (2,3,1) → (0,3,1) → (0,0,1) spełnia oba warunki POLYGON. Pierwszy i ostatni punkt są równe, a każdy ma z = 1.

## Zadanie (8 pkt)

Wszystkie punkty na kartach należą do jednego fikcyjnego układu odniesienia.

- **Karta A**, oznaczona POLYGON: (0,0,0) → (4,0,0) → (0,3,0) → (0,0,2) → (0,0,0).
- **Karta B**, oznaczona POLYGON: (0,0,3) → (2,0,3) → (2,1,3) → (0,1,3).

1. Sprawdź domknięcie A i B (2 pkt).
2. Sprawdź współpłaszczyznowość A i B, uzasadniając wybór płaszczyzny (2 pkt).
3. Na karcie A zachowaj wszystkie punkty i wskaż właściwy typ łamanej. Na karcie B uzupełnij zapis tak, by spełniał warunek domknięcia (2 pkt).
4. Wyjaśnij, dlaczego samo domknięcie nie wystarcza do typu POLYGON i dlaczego nie wolno po cichu zmieniać z na karcie A (2 pkt).

[DICOM PS3.3, C.18.9.1.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.9.html#sect_C.18.9.1.2).
