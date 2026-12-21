# Moduł 5.11. Zadanie: adnotacja względem obrazu lub względem widoku

**Cel:** przeliczysz punkt adnotacji z jednostek DISPLAY na układ obrazu i odróżnisz go od punktu w jednostkach PIXEL.

## Teoria

DICOM Graphic Annotation używa m.in. dwóch układów. PIXEL opisuje pozycję względem całego obrazu z dokładnością poniżej piksela, licząc od lewego górnego narożnika pierwszego piksela. DISPLAY opisuje ułamek obszaru wyświetlanego: (0,0) to jego lewy górny, (1,1) prawy dolny narożnik. W tej symulacji prostokąty mają krawędzie podane bezpośrednio w ciągłym układzie obrazu. Nie przeliczamy numerów pikseli z atrybutów DICOM ani nie stosujemy obrotu.

## Rozwiązany przykład

W widoku o krawędziach od x=100 do x=300 i od y=40 do y=140 punkt DISPLAY (0,5; 0,5) leży w połowie obu rozpiętości. W obrazie to (200; 90). Punkt PIXEL (0,5; 0,5) nie jest w środku widoku: leży w środku pierwszego piksela obrazu.

## Zadanie (8 punktów)

Syntetyczny obraz ma 800 kolumn i 600 wierszy. Widok A ma krawędzie x=200 do 600, y=100 do 300. Widok B ma krawędzie x=100 do 500, y=140 do 340.
1. Oblicz pozycję w układzie obrazu dla punktu DISPLAY (0,5; 0,25), osobno dla obu widoków.
2. Druga adnotacja jest zapisana jako PIXEL (400; 150). Czy sama zmiana wyświetlanego obszaru zmienia jej pozycję w obrazie?
3. Czy można traktować dwa punkty DISPLAY o tych samych liczbach jako oznaczenie tego samego miejsca w obrazie? Wyjaśnij na podstawie obliczeń.

Źródło: [DICOM PS3.3, Graphic Annotation Module](https://dicom.nema.org/Medical/dicom/current/output/chtml/part03/sect_C.10.5.html). Przykłady nie zawierają obrazów osób.
