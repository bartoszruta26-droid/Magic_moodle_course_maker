# 1.3. Te same średnie, inny czas utrzymywania się odchylenia

**Cel:** obliczyć najdłuższy ciągły czas powyżej poziomu odniesienia i nie mylić go z sumą czasu dodatniego.

## Teoria

W papierowym modelu sygnału regulacyjnego w każdej minucie utrzymuje się jedna podana wartość odchylenia. Liczba dodatnia oznacza „powyżej umownego zera”, ujemna „poniżej”. Średnią liczymy ze wszystkich wartości; średnią wielkość odchylenia z ich wartości bezwzględnych. Zmiana kolejności nie zmienia tych średnich, ale może zmienić długość nieprzerwanego dodatniego odcinka. Rysunek z minutami po kolei pomaga sprawdzić, gdzie ciąg się urywa.

## Przykład rozwiązany

A: +2, +2, −2, −2. B: +2, −2, +2, −2. W obu przypadkach średnia to 0, średnia wielkość odchylenia to 2, a łączny czas powyżej zera to 2 minuty. Najdłuższy odcinek dodatni trwa jednak 2 minuty w A i 1 minutę w B.

## Zadanie samodzielne

Zapisz w dwóch wierszach sześć jednominutowych odcinków:

- C: +3, +3, −1, +3, −1, −1.
- D: +3, −1, +3, −1, +3, −1.

Oblicz średnią, średnią wielkość odchylenia, łączny czas powyżej zera i najdłuższy nieprzerwany czas powyżej zera. Zaznacz, których danych potrzebujesz do ostatniej odpowiedzi.

## Odpowiedź i uzasadnienie

Dla obu: średnia (9−3)/6 = 1, średnia wielkość (9+3)/6 = 2, łącznie 3 minuty powyżej zera. Najdłuższy dodatni ciąg w C obejmuje minuty 1–2, a w D tylko jedną minutę. Do ostatniej odpowiedzi potrzebne są kolejność i długości odcinków; sama lista wartości bez kolejności nie wystarcza. Model opisuje odcinki stałe z założenia. Punkty odczytane w równych odstępach nie dowodzą utrzymania się sygnału między odczytami.

Źródło pomocnicze o wykresie zachowującym kolejność obserwacji: [NIST, Run Sequence Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/runseqpl.htm). Fikcyjna skala i liczby, bez interpretacji klinicznej.
