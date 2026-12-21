# 5.5. Szybkość odtwarzania nie wyznacza odstępów między zapisanymi klatkami

**Cel:** obliczysz odstępy w fikcyjnej sekwencji Cine z metadanych czasowych i porównasz je z tempem prezentacji. Ćwiczenie nie dotyczy rozpoznawania zmian w rzeczywistym obrazie.

## Teoria

DICOM ma osobne pole Recommended Display Frame Rate (0008,2144), które opisuje zalecane tempo prezentacji w klatkach na sekundę. Nie zastępuje ono czasu przypisanego do zapisanych klatek. Gdy Frame Increment Pointer wskazuje Frame Time Vector (0018,1065), wektor podaje kolejne przyrosty w milisekundach, pierwszy równy zero. Aby dostać odstęp od pierwszej klatki do dowolnej następnej, sumujemy przyrosty do tej klatki. W zadaniu pomijamy wspólne przesunięcie pierwszej klatki.

## Rozwiązany przykład

Wektor to [0, 40, 100, 60] ms. Czasy względem pierwszej klatki wynoszą 0, 40, 140 i 200 ms. Zalecenie 10 klatek/s oznacza 100 ms między wyświetleniami **jeśli odtwarzacz stosuje stałe tempo zgodne z zaleceniem**. Cztery wyświetlenia wypadają wtedy przy 0, 100, 200 i 300 ms. Odstęp od pierwszej do czwartej klatki w źródle wynosi nadal 200 ms.

## Zadanie

W fikcyjnym pliku A wektor to [0, 20, 70, 50] ms; w B [0, 40, 40, 40] ms. W obu Recommended Display Frame Rate = 20 klatek/s. Podaj czas trzeciej oraz czwartej klatki względem pierwszej w obu zapisach. Oblicz czas wyświetlenia czwartej klatki w odtwarzaczu przy założeniu stałego zalecanego tempa. Czy z identycznego zalecenia wynika identyczny rytm zapisu?

## Odpowiedź i uzasadnienie

- A: trzecia klatka przy **90 ms**, czwarta przy **140 ms**.
- B: trzecia przy **80 ms**, czwarta przy **120 ms**.
- Odtwarzacz: 1/20 s = 50 ms, więc trzy odstępy do czwartej klatki dają **150 ms**. To czas prezentacji, a nie odczyt czasu źródłowego. Identyczne zalecenie może towarzyszyć różnym odstępom między zapisanymi klatkami.

Źródło: [DICOM PS3.3, C.7.6.5 Cine Module, tabela C.7-13 oraz C.7.6.5.1.2](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.5.html).
