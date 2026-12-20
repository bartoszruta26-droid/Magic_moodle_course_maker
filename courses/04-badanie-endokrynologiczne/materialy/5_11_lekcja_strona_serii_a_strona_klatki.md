# Lekcja 5.11. Strona serii a strona pojedynczej klatki

**Cel:** W papierowych metadanych rozróżnisz stronę opisaną dla całej serii i stronę opisaną dla klatki oraz odnotujesz sytuację, której nie wyjaśnia brak pola serii.

Uzupełnienie [modułu 5.11](../course.md) i [lekcji o orientacji na ekranie](5_11_lekcja_strona_ekranu_a_orientacja.md). Używamy kart, nie obrazów pacjentów.

## Teoria

W DICOM `Laterality` w module serii opisuje stronę badanej struktury parzystej: **R** to prawa, a **L** lewa. Nie ma w tym polu kodu „obie”. W modelu, który wykorzystuje `Frame Laterality`, informację przypisuje się do klatki i dostępne są również **B** (obie strony) i **U** (struktura nieparzysta). U nie oznacza „nie wiadomo”. Nie wszystkie typy obrazów mają te same pola, więc przed odczytem trzeba sprawdzić, jaki poziom opisu jest użyty.

W ćwiczeniu mówimy o stronie **badanej struktury**, a nie o położeniu piksela na ekranie. Brak wspólnej strony serii nie każe zgadywać, po której stronie znajduje się każda klatka.

## Przykład rozwiązany

Seria przechowuje dwie klatki parzystej struktury. Pierwszą oznaczono w metadanych klatki **L**, drugą **R**. Nie nadajemy całej serii strony L na podstawie pierwszej klatki. Nie wstawiamy też kodu B do pola serii, bo ten kod należy do bardziej szczegółowego opisu. W notatce zachowujemy oddzielne oznaczenia klatek.

## Zrób samodzielnie

1. Klatka A ma `Frame Laterality: B`, a klatka B ma `Frame Laterality: U`. Opisz osobno, co oznacza każda wartość.
2. Wydruk pokazuje tylko „seria 3”; nie ma na nim ani wartości strony serii, ani opisu konkretnej klatki. Czy sam numer serii pozwala wpisać stronę?
3. Karta ćwiczeniowa opisuje tę samą strukturę raz jako prawą na poziomie serii, raz jako lewą na poziomie klatki. Co zapiszesz przed wyjaśnieniem rozbieżności?

## Odpowiedź i uzasadnienie

1. A: **obie strony** badanej struktury parzystej w tej klatce. B: **struktura nieparzysta**. Nie są to dwa sposoby oznaczenia braku danych.
2. **Nie.** Numer identyfikuje serię w dokumentacji, nie stronę. Odnotuj, że wydruk nie rozstrzyga, i odszukaj metadane źródłowe.
3. **Zapisz konkretną sprzeczność: seria R, klatka L.** Nie rozstrzygaj na podstawie pozycji na ekranie ani nie wybieraj po prostu nowszej etykiety. W prawdziwym badaniu poproś o weryfikację pracownię lub osobę uprawnioną.

**Źródła:** [DICOM PS3.3, General Series Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.3.html) oraz [Frame Anatomy Macro, C.7.6.16.2.8](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.2.html#sect_C.7.6.16.2.8).
