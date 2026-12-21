# 5.4. Odstęp pikseli detektora a skala na obrazie RTG

**Cel:** przeliczysz odległość między środkami pikseli i wskażesz, na której płaszczyźnie taką skalę można zastosować.

## Teoria

W DICOM pole Imager Pixel Spacing (0018,1164) opisuje odstęp na detektorze. Pixel Spacing (0028,0030) może zawierać skalę po korekcji powiększenia albo po kalibracji względem znacznika. Jeżeli obie pary są różne, skala została poddana takiej korekcji lub kalibracji. Typ FIDUCIAL oznacza odniesienie do obiektu znanej wielkości. Według standardu skalę można wówczas stosować do obiektów blisko promienia centralnego i na tej samej głębokości co znacznik. Jeśli brak typu kalibracji i obu pól porównawczych (Imager Pixel Spacing oraz Nominal Scanned Pixel Spacing), sam Pixel Spacing nie rozstrzyga, czy dokonano korekcji. W parach pierwsza liczba dotyczy odstępu między wierszami, druga między kolumnami.

## Przykład rozwiązany

Na papierowym obrazie mamy Imager Pixel Spacing (0,20; 0,20) mm i Pixel Spacing (0,16; 0,16) mm z typem FIDUCIAL. Punkty A i B leżą blisko osi, na głębokości znacznika, w jednym wierszu, w kolumnach 10 i 35. Rozdziela je 25 odstępów, nie 26. Na detektorze to 25 × 0,20 = 5,0 mm; po kalibracji na tej głębokości 25 × 0,16 = 4,0 mm. Nie przypisujemy automatycznie 4,0 mm obiektowi na innej głębokości.

## Ćwiczenie samodzielne

Zmień dane: odstęp kolumn detektora wynosi 0,25 mm, a skalibrowany odstęp kolumn 0,20 mm. Dwa znaczniki leżą w kolumnach 12 i 42, na głębokości wzorca. Oblicz odległość na detektorze i wynik po kalibracji. Co można potwierdzić w kopii pliku, która zawiera tylko Pixel Spacing i nie zawiera typu kalibracji ani obu pól porównawczych?

## Odpowiedź i uzasadnienie

Różnica indeksów to 30. Mamy **7,5 mm na detektorze** i **6,0 mm po przeliczeniu dla głębokości wzorca**. W kopii widzimy deklarowaną skalę Pixel Spacing, ale bez dodatkowych metadanych nie potwierdzimy, czy została skorygowana lub skalibrowana. Nie opisujemy tego jako pomiaru rzeczywistej zmiany ani nie wyciągamy wniosków klinicznych z papierowego modelu.

Źródło: [DICOM PS3.3, Basic Pixel Spacing Calibration Macro, §10.7](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_10.7.html).
