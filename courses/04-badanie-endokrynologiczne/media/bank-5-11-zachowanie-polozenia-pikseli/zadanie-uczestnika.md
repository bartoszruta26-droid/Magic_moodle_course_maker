# 5.11. Czy współrzędne z obrazu źródłowego nadal pasują?

**Cel:** rozpoznać, kiedy można przenieść położenie znacznika z syntetycznego obrazu projekcyjnego, a kiedy potrzebne są dodatkowe dane.

## Teoria i rozwiązany przykład

W DICOM pole `Spatial Locations Preserved` w odnośniku do źródła opisuje zachowanie położenia pikseli po przetworzeniu, nie zachowanie ich jasności. `YES` może dotyczyć zmiany kontrastu bez przesunięcia pikseli. `NO` odpowiada sytuacji, w której proste przeniesienie współrzędnych nie jest możliwe, np. po deformacji obrazu. `REORIENTED_ONLY` przewidziano m.in. dla obrazu projekcyjnego obróconego o wielokrotność 90° lub odwróconego, kiedy orientacja pozwala wyznaczyć transformację. W takim wpisie źródłowa orientacja `Patient Orientation` jest wymagana.

Przykład: na obrazie A znacznik ma współrzędne (2,1) w numeracji od zera. Zmieniono tylko jasność pikseli, przy końcowym `YES`. Znacznik nadal przypada na (2,1), choć jasność tego miejsca mogła się zmienić.

## Zadanie (8 pkt)

Wszystkie obrazy są papierowymi schematami projekcji. Współrzędne zapisujemy jako (kolumna, wiersz), od zera, od lewego górnego rogu.

1. Obraz B ma flagę `YES` po wzmocnieniu kontrastu bez zmiany rozmiaru. Znacznik w źródle leży w (0,2). Gdzie jest po przetworzeniu i czego flaga nie mówi o jego jasności?
2. Obraz C jest tylko odbiciem lewo–prawo, ma szerokość 4 kolumn, flagę `REORIENTED_ONLY` i udokumentowaną orientację. Użyj podanej mapy: nowa kolumna = 3 − stara kolumna, wiersz bez zmian. Gdzie trafi (0,2)?
3. Druga kopia C nie podaje orientacji źródła przy odnośniku. Co jest niekompletne w tym opisie?
4. Obraz D został zdeformowany, ma flagę `NO`, a dokumentacja nie podaje mapy położeń. Czy można skopiować (0,2) z obrazu źródłowego i uznać znacznik za poprawnie umieszczony?

[Źródło: DICOM PS3.3, General Reference Module, tabela C.12-10](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.12.4.html). Nie pracujemy na rzeczywistych obrazach ani nie formułujemy rozpoznań.
