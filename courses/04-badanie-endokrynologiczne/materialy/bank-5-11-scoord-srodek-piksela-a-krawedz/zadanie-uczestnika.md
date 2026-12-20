# Zadanie 5.11. Środek ostatniego piksela a krawędź obrazu

**Cel:** sprawdzić zakres współrzędnych DICOM SCOORD w jednej fikcyjnej klatce. **Maksimum: 8 pkt.**

W tym ćwiczeniu mówimy wyłącznie o `Graphic Data` elementu **SCOORD**, a nie o indeksie elementu tablicy pikseli. Para to **(kolumna, wiersz)**. Lewy górny narożnik pierwszego piksela to (0,0), a jego dolny prawy narożnik — (1,1). Współrzędne mogą mieć część ułamkową. Lewy górny narożnik całego obrazu i prawy dolny narożnik ostatniego piksela wyznaczają dopuszczalne granice.

**Przykład rozwiązany:** w klatce o czterech kolumnach i dwóch wierszach środek ostatniego piksela to **(3,5; 1,5)**. Natomiast **(4; 2)** to prawy dolny narożnik, nie środek. Obie pary mieszczą się w dopuszczalnym zakresie.

## Zadanie

Klatka fikcyjnego obrazu ma **7 kolumn i 4 wiersze**. Nie chodzi o obraz kafelkowy ani o przeliczenie na milimetry.

1. Podaj współrzędne środka pierwszego i środka ostatniego piksela. (2 pkt)
2. Czy pary **(7; 4)** i **(7,01; 4)** mieszczą się w zakresie? Oceń każdą. (2 pkt)
3. Oceń parę **(3,9; 6,9)**. Czy można przesunąć ją do zakresu, zamieniając osie bez sprawdzenia źródła? (2 pkt)
4. W rejestrze wykryto punkt poza obrazem, a aplikacja proponuje przyciąć jego wartości do granicy. Wyjaśnij, dlaczego nie wolno uznać skorygowanego punktu za pierwotną adnotację. Wskaż jedną rzecz, którą trzeba sprawdzić. (2 pkt)

[Źródło: DICOM PS3.3, C.18.6, Graphic Data w SCOORD](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.6.html). Dane fikcyjne, bez analizy obrazów klinicznych.
