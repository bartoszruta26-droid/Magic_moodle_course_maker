# 5.4. Radiografia: kalibracja znacznikiem nie wyznacza skali na każdej głębokości

**Cel:** rozróżnij dwa typy kalibracji pola Pixel Spacing i ustal, kiedy w ćwiczeniu można zastosować podaną skalę.

## Teoria

DICOM `Pixel Spacing Calibration Type (0028,0A02)` opisuje sposób uzyskania skali w obrazie. `FIDUCIAL` oznacza kalibrację na podstawie widocznego znacznika o znanej wielkości, blisko promienia centralnego. Skala odnosi się do obiektów blisko tego promienia i na głębokości znacznika. `GEOMETRY` oznacza korekcję powiększenia na podstawie znanej lub założonej geometrii, dla pewnej głębokości. Żaden z tych typów sam w sobie nie potwierdza prawidłowej skali dla obiektu na innej głębokości. Jeżeli nie można ustalić warunków kalibracji, nie uzupełniaj ich domysłem.

## Rozwiązany przykład

W fikcyjnym obrazie układu z kartonu znacznik ma 20 mm i rozciąga się na 50 odstępów między środkami pikseli w poziomie. To **0,4 mm na odstęp**. Kreska na tej samej głębokości i blisko promienia centralnego obejmuje 30 odstępów, więc jej długość w modelu to **12 mm**. Druga kreska w innej płaszczyźnie również obejmuje 30 odstępów, ale tej samej skali nie możemy do niej automatycznie zastosować.

## Zadanie

W drugiej symulacji pole typu kalibracji ma wartość `FIDUCIAL`. Znacznik 15 mm obejmuje 60 odstępów. Kreski A i B obejmują po 32 odstępy. A jest blisko promienia centralnego i na głębokości znacznika; głębokość B nie jest znana. Podaj długość A, wyjaśnij ograniczenie dla B i opisz, co oznaczałaby etykieta `GEOMETRY`.

## Odpowiedź i uzasadnienie

Skala to 15/60 = **0,25 mm na odstęp**. Długość A to 32 × 0,25 = **8 mm**. Dla B nie podajemy długości fizycznej z tej kalibracji, bo nie znamy jej głębokości. `GEOMETRY` wskazywałaby na korekcję według założonej lub znanej geometrii, a nie na dowód użycia widocznego znacznika. Przykłady są fikcyjne i dotyczą wyłącznie warunków pomiaru, nie rozpoznania.

Źródło: [DICOM PS3.3, Basic Pixel Spacing Calibration Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_10.7.html).
