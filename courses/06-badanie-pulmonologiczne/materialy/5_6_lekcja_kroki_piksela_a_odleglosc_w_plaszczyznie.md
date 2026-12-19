# Lekcja 5.6. Kroki w siatce pikseli a odległość w milimetrach

**Cel:** Przeliczysz odstęp między dwoma środkami pikseli na milimetry w jednej płaszczyźnie TK, również gdy skala w pionie i poziomie jest różna.

Uzupełnienie [modułu 5.6](../course.md). Używamy wyłącznie fikcyjnej prostokątnej siatki, bez obrazów medycznych i oceny anatomii.

## Teoria

Indeksy wierszy i kolumn mówią, o ile kroków przesunięto się w siatce. Jeden krok w pionie może jednak odpowiadać innej liczbie milimetrów niż jeden krok w poziomie. W polu DICOM Pixel Spacing (0028,0030) pierwsza liczba dotyczy odstępu między środkami sąsiednich wierszy, a druga między środkami sąsiednich kolumn. Do różnicy indeksów nie dodajemy jedynki: między środkami wierszy 2 i 3 jest jeden krok.

Przelicz oba przesunięcia oddzielnie. Na prostokątnej siatce odległość w linii prostej to pierwiastek z sumy kwadratów dwóch przesunięć w milimetrach. Grubości warstwy nie podstawia się za skalę w płaszczyźnie. Rozmiar obrazu na ekranie sam nie wystarcza do ustalenia tej skali.

## Przykład rozwiązany

Załóżmy odstęp wierszy 0,8 mm i kolumn 0,5 mm. Z punktu (wiersz 2, kolumna 3) do (wiersz 5, kolumna 9) są trzy kroki w pionie i sześć w poziomie. Po przeliczeniu: 3 × 0,8 = 2,4 mm i 6 × 0,5 = 3,0 mm. Odległość w linii prostej to √(2,4² + 3,0²) ≈ 3,84 mm, nie 5,4 mm. Ta druga liczba byłaby długością drogi po dwóch bokach.

## Zrób samodzielnie

W drugiej siatce odstęp wierszy to 0,6 mm, a kolumn 0,4 mm. Punkt A to (wiersz 2, kolumna 4), B to (wiersz 7, kolumna 4), C to (wiersz 2, kolumna 9), a D to (wiersz 7, kolumna 14).

1. Oblicz odległości A–B i A–C. Czy pięć kroków oznacza w obu kierunkach tę samą odległość?
2. Oblicz długość prostej A–D.
3. Na osobnej karcie zapisano tylko liczbę kroków oraz grubość warstwy 1 mm. Czy z tych danych da się obliczyć długość podobnej prostej w płaszczyźnie? Jakiej informacji brakuje?

## Odpowiedź i uzasadnienie

1. A–B = 5 × 0,6 = 3 mm; A–C = 5 × 0,4 = 2 mm. Liczba kroków jest taka sama, skala nie.
2. Pięć kroków w pionie daje 3 mm, dziesięć w poziomie daje 4 mm. A–D = √(3² + 4²) = 5 mm.
3. Nie. Potrzebny jest fizyczny odstęp wierszy i kolumn w tej płaszczyźnie. Grubość warstwy opisuje inny kierunek i nie zastępuje tych dwóch wartości.

**Źródło:** [DICOM PS3.3, sekcja 10.7.1.3: kolejność wartości Pixel Spacing](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_10.7.html#sect_10.7.1.3).
