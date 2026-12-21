# Klucz dla prowadzącego: domknięcie i płaskość w DICOM SCOORD3D

**Cel oceny:** uczestnik niezależnie sprawdza zamknięcie i współpłaszczyznowość zamiast oceniać jedynie kształt na rzucie.

1. **2 pkt:** A jest domknięta (1 pkt), B nie jest domknięta (1 pkt). W B pierwszy punkt to (0,0,3), ostatni (0,1,3).
2. **2 pkt:** w A pierwsze trzy niewspółliniowe punkty wyznaczają płaszczyznę z = 0, czwarty ma z = 2 (1 pkt); wszystkie punkty B mają z = 3 (1 pkt). Sama różnica z bez uzasadnienia nie wystarcza: płaszczyzna mogłaby być skośna.
3. **2 pkt:** A można geometrycznie opisać typem **POLYLINE**, zachowując punkty i ich kolejność, z zastrzeżeniem reguł szablonu (1 pkt). W B trzeba dopisać **(0,0,3)** jako ostatni punkt (1 pkt).
4. **2 pkt:** POLYGON wymaga obu warunków, nie tylko powrotu do pierwszego punktu (1 pkt). Wymuszenie z = 0 zmienia pozycję zapisanego punktu i nie jest tylko poprawką oznaczenia; jeżeli wymagany jest kontur płaski, należy wyjaśnić niezgodność, nie nadpisywać danych (1 pkt).

Maksimum **8 pkt**. Współrzędne są wymyślone i nie opisują anatomii ani rozpoznania. [Źródło: DICOM PS3.3, C.18.9](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.9.html).
