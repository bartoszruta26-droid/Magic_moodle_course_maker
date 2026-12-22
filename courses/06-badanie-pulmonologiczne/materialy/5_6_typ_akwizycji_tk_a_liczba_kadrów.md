# 5.6 · Typ akwizycji TK nie wynika z liczby obrazów

**Cel:** rozpoznasz z fikcyjnego dziennika różnicę między zapisem sekwencyjnym, spiralnym i zapisem w stałym położeniu stołu. Nie dobierasz parametrów skanera ani nie interpretujesz obrazu.

## Teoria

W Enhanced CT pole DICOM `Acquisition Type (0018,9302)` opisuje sposób zebrania danych. W `SEQUENCED` stół nie przesuwa się w trakcie zbierania danych przy danym położeniu, ale może zmienić pozycję między odcinkami akwizycji. W `SPIRAL` stół porusza się w sposób ciągły w czasie zbierania danych, kiedy źródło się obraca. `STATIONARY` opisuje jedną lub więcej akwizycji w tym samym położeniu stołu. W samym „nieruchomy podczas jednego bloku” brakuje informacji, czy kolejne bloki pozostały w tym samym miejscu. Liczba wyświetlanych obrazów po rekonstrukcji nie rozstrzyga typu.

## Przykład rozwiązany

Rekord A opisuje zbieranie danych w dwóch nieruchomych położeniach stołu, ze zmianą położenia tylko między blokami. Rekord B opisuje ciągły ruch stołu podczas zbierania danych z obracającym się źródłem. Oba zestawy mają w podglądzie po 48 obrazów. A odpowiada `SEQUENCED`, B odpowiada `SPIRAL`. O wyborze decyduje opis akwizycji, nie równa liczba obrazów.

## Ćwiczenie samodzielne

- K: trzy udokumentowane akwizycje w kolejnych chwilach, za każdym razem w tym samym położeniu stołu.
- L: trzy bloki, w których stół nie porusza się podczas zbierania danych z obracającym się źródłem, ale zmienia pozycję między blokami.
- M: widać 24 zrekonstruowane obrazy; pola typu i dziennika ruchu nie pokazano.

Podaj typ dla K i L na podstawie opisów. Co wpiszesz przy M? Czy ten wybór mówi, że któryś zestaw ma lepszą jakość?

## Odpowiedź i uzasadnienie

K odpowiada `STATIONARY`: położenie stołu jest takie samo we wszystkich opisanych akwizycjach. L odpowiada `SEQUENCED`: pozycja zmienia się między blokami, nie w ich trakcie. M: „typ nieustalony z dostępnych informacji”; liczba zrekonstruowanych obrazów nie zastępuje typu. Żadna z tych odpowiedzi sama w sobie nie jest oceną jakości, dawki ani rozpoznaniem.

Źródło: [DICOM PS3.3, C.8.15.3.2.1, Acquisition Type](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.2.html).
