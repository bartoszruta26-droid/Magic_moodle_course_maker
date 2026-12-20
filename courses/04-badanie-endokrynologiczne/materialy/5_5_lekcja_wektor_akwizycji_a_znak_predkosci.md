# 5.5. Enhanced MR: kierunek akwizycji a znak prędkości na mapie

**Cel:** wyjaśnij znak prędkości na zrekonstruowanej mapie, wskazując wektor właściwy dla klatki.

## Teoria

W Enhanced MR kierunki użyte do zbierania danych opisuje `Velocity Encoding Acquisition Sequence` (0018,9092). Przy odczycie zrekonstruowanej mapy sprawdź właściwą pozycję w `MR Velocity Encoding Sequence` (0018,9197) dla klatki. Jej pole `Velocity Encoding Direction` (0018,9090) wskazuje wektor odniesienia względem układu pacjenta.

Dodatnia wartość fizyczna po mapowaniu `Real World Value Mapping Sequence` (0040,9096) oznacza zgodność zwrotu składowej z tym wektorem; ujemna oznacza zwrot przeciwny. Nie odczytuj znaku bezpośrednio z jasności piksela ani z listy kierunków akwizycji. Znak jednej składowej nie wystarcza do wyznaczenia całego wektora przepływu.

## Rozwiązany przykład

W fikcyjnym modelu A i B opisują tę samą składową w tym samym układzie. A ma wektor (1, 0, 0) i wartość +18 cm/s. B ma wektor (−1, 0, 0) i wartość −18 cm/s. Oba odczyty oznaczają +18 cm/s wzdłuż dodatniej osi X: w B ujemna liczba odwraca zwrot wektora odniesienia. Nie ma tu dowodu na odwrócenie przepływu.

## Zadanie

Klatka C pokazuje −12 cm/s względem (0, 1, 0). Klatka D pokazuje +12 cm/s względem (0, −1, 0). Podaj składową obu odczytów względem dodatniej osi Y. W klatce E odczytano +12 cm/s, ale w wyciągu jest tylko kierunek akwizycji. Czy z wyciągu da się przypisać znak względem dodatniej osi Y?

## Odpowiedź i uzasadnienie

C i D oznaczają −12 cm/s względem dodatniej osi Y. W C zmienia zwrot znak liczby, w D już sam wektor odniesienia wskazuje ujemną oś Y. W E nie można przypisać znaku względem osi Y: trzeba odczytać wektor właściwy dla zrekonstruowanej klatki, nie podstawiać kierunku akwizycji.

Fikcyjne odczyty ćwiczą interpretację metadanych. Nie stanowią wskazań do obrazowania ani podstawy rozpoznania.

Źródło: [DICOM PS3.3, C.8.13.5.13](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.13.html).
