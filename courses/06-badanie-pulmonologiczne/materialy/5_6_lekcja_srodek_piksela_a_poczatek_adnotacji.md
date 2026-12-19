# Lekcja 5.6. Środek pierwszego piksela a początek adnotacji

**Cel:** Przeliczysz położenie punktu między siatką indeksów pikseli a współrzędnymi adnotacji. Wyjaśnisz, jak pomylenie krawędzi ze środkiem przesuwa znacznik.

Uzupełnienie [lekcji o położeniu piksela](5_6_lekcja_srodek_piksela_a_polozenie_w_przestrzeni.md). Ćwiczenie jest na papierze, bez obrazów medycznych. Pary zapisujemy jako **(kolumna; wiersz)**. W przykładach chodzi tylko o układ adnotacji `PIXEL` z DICOM C.10.5, nie o każdy układ współrzędnych DICOM.

## Teoria

Indeksy całkowite numerują piksele od zera; punkt piksela o indeksach (0; 0) oznacza jego środek. W układzie adnotacji `PIXEL` para (0; 0) oznacza natomiast **lewy górny róg** pierwszej komórki, a (1; 1) jej przeciwległy róg. Środek tej samej komórki ma więc w układzie adnotacji współrzędne (0,5; 0,5).

Gdy chcesz umieścić adnotację dokładnie w środku piksela, do obu indeksów dodaj 0,5. Gdy przeliczasz przesunięcie na milimetry, pamiętaj, że pół kroku w poziomie i pół kroku w pionie mogą mieć różne długości.

## Przykład rozwiązany

Środek piksela (2; 3) ma współrzędne adnotacji **(2,5; 3,5)**. Jeżeli zamiast środka wpiszemy (2; 3), trafimy w lewy górny róg tej komórki. Przy odstępie kolumn 0,6 mm i wierszy 1,0 mm znacznik przesunie się o 0,3 mm w lewo i 0,5 mm w górę względem środka.

## Zrób samodzielnie

Siatka ma 8 kolumn i 6 wierszy. Odstęp kolumn wynosi 0,4 mm, a wierszy 0,8 mm.

1. Podaj współrzędne adnotacji dla środka piksela o indeksach (5; 1).
2. Jeżeli przez pomyłkę wpisano (5; 1) jako współrzędne adnotacji, o ile i w którą stronę przesunięto punkt względem środka?
3. Czy adnotacja (8; 6) oznacza środek dodatkowego piksela, czy inny punkt? Zaznacz go na rysunku.

## Odpowiedź i uzasadnienie

1. **(5,5; 1,5)**, po dodaniu 0,5 do obu indeksów.
2. **0,2 mm w lewo** i **0,4 mm w górę**, czyli o pół kroku w każdym kierunku. Różne odstępy dają różne przesunięcia w milimetrach.
3. To **prawy dolny róg całej siatki**, nie środek dodatkowego piksela. Ostatni środek ma indeks (7; 5), czyli odczyt adnotacji (7,5; 5,5).

**Źródła:** [DICOM PS3.3, C.10.5: układ adnotacji PIXEL](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.10.5.html) i [C.7.6.2: całkowite indeksy środków pikseli](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html).
