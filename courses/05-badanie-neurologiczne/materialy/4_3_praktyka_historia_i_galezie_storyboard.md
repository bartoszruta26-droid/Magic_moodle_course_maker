# NIEOPERACYJNA SPECYFIKACJA H5P — 4.3

Cel: uczestnik odróżnia zmianę wzdłuż jednej gałęzi od różnicy gałęzi przy tym samym x. Brak zweryfikowanego zgodnego lokalnego pakietu H5P w kursie neurologii. Nie ma pliku .h5p, renderu ani testu Moodle. Projekt docelowy: cztery ekrany odkrywania z własnymi zasobami [SVG](4_3_praktyka_historia_i_galezie.svg) i [GIF bez dźwięku](4_3_praktyka_historia_i_galezie_etapy.gif). Oryginalny GIF zawiera cztery fazy. Alternatywa: na każdym ekranie pokaż identyczny opis tekstowy i kontrolki Dalej/Wstecz dostępne klawiaturą.

| Ekran | Działanie | Poprawny wynik i feedback | Błędna ścieżka |
|---|---|---|---|
| 1 | Odkryj U: 0,1,2,3,4 | Rosnąca kolejność x; yU(2)=2 | 3 to inna pozycja; wróć do kolumny 2 |
| 2 | Odkryj D: 0,2,3,4,4 | D w kolejności 4→0, yD(2)=3 | 2 pochodzi z U, sprawdź identyfikator |
| 3 | Zaznacz różnicę przy x=2 | D−U=1; dwa wpisy w tej samej pozycji | 5 jest sumą, nie różnicą |
| 4 | Porównaj końce oraz środek | końce 0 i 4 zgodne, środek różny | zgodne końce nie dowodzą identyczności gałęzi |

Tekstowy odpowiednik: U przy x od 0 do 4 wynosi 0,1,2,3,4; D wynosi 0,2,3,4,4. Przy x=2 różnica wynosi 1. Zgodność wartości w 0 i 4 nie identyfikuje środkowych punktów. GIF można pominąć bez utraty treści. Zadanie końcowe: stacja 5, własna tabela. Użyj wysokiego kontrastu, jawnych etykiet i linii różniących się stylem, nie tylko kolorem. Ewentualna implementacja wymaga weryfikacji biblioteki i dostępności. Źródło teoretyczne: [Oregon State University](https://sites.science.oregonstate.edu/~mpesz/gallery.html), bez wykorzystania cudzych grafik. Żadna faza nie przedstawia badania osoby ani modelu mięśnia.
