# 5.11. DICOM SCOORD3D: wspólny układ a identyfikator obrazu

**Cel:** rozpoznasz, kiedy można obliczyć odległość dwóch fikcyjnych punktów 3D bez transformacji układów. Maksymalnie 8 punktów.

## Teoria

W DICOM SR typu `SCOORD3D` wartości `Graphic Data` zawierają trójki (x, y, z) w milimetrach. `Referenced Frame of Reference UID` wskazuje układ odniesienia tych współrzędnych. Jest inną informacją niż identyfikator poszczególnego obrazu. Dwa różne obrazy mogą odnosić się do jednego układu. Dla punktów z różnych układów sama zgodność liczb nie dowodzi zgodności przestrzennej. Potrzebne jest wiarygodne powiązanie układów.

## Rozwiązany przykład

W fikcyjnym wspólnym układzie U punkty (0, 0, 0) i (3, 4, 0) są oddalone o √(3² + 4²) = **5 mm**. Jeżeli drugi punkt zapisano w innym układzie V i nie znamy transformacji, nie używamy tych samych liczb do wyliczenia odległości przestrzennej między punktami.

## Zadanie

Punkt A ma (2, 1, 0) w układzie U, punkt B (5, 5, 12) w U, a C ma identyczną trójkę jak B, lecz w układzie V. A i B powiązano z różnymi obrazami, ale ich wpisy SCOORD3D wskazują ten sam U. Oblicz odległość A–B. Czy możesz podać odległości A–C lub B–C bez dodatkowych danych? Uzasadnij odpowiedź. U i V są etykietami ćwiczebnymi zamiast rzeczywistych identyfikatorów.

Źródło: [DICOM PS3.3, C.18.9 Spatial Coordinates 3D Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.9.html).
