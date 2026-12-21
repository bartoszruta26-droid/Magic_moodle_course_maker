# 5.5. Lekcja: zakres wyświetlania nie zmienia numerów zapisanych klatek

**Cel:** obliczyć liczbę wyświetlanych klatek i odróżnić ich pozycję w widoku od numeru w obrazie wieloklatkowym.

## Teoria

W module DICOM Cine opcjonalne pola **Start Trim** (0008,2142) i **Stop Trim** (0008,2143) oznaczają pierwszą i ostatnią klatkę przewidzianą do wyświetlenia. Liczymy obie granice: **ostatnia − pierwsza + 1**. To pola dotyczące wyświetlania, a nie licznik klatek zapisanych w obrazie. Jeśli moduł określa czas klatek przez stałe **Frame Time**, we wzorze **Frame Delay + (n − 1) × Frame Time** n jest pierwotnym numerem klatki w obrazie, nie pozycją w skróconym widoku. Ustawienia odtwarzacza mogą odrębnie pokazać czas od początku widoku.

## Przykład rozwiązany

Zapis ma 12 klatek, a do pokazania wskazano 4–9. Widzimy **6 klatek**. Przy Frame Delay = 10 ms i Frame Time = 40 ms pierwsza widoczna klatka to nadal numer 4 i jej czas względem Content Time wynosi **130 ms**. Jeżeli odtwarzacz osobno pokazuje czas od początku widoku, ta sama klatka może mieć tam 0 ms. To dwa różne punkty odniesienia.

## Zadanie do samodzielnego wykonania

Na fikcyjnej karcie zapisano 20 klatek, Start Trim = 5, Stop Trim = 12, Frame Delay = 20 ms i Frame Time = 25 ms. Załóż, że Frame Increment Pointer wskazuje Frame Time. Podaj liczbę klatek do pokazania, pierwotny numer trzeciej widocznej klatki i jej czas względem Content Time. Czy z tego, że widok kończy się klatką 12, wynika usunięcie klatek 13–20?

## Odpowiedź i uzasadnienie

Pokazujemy **8 klatek**. Trzecia widoczna ma pierwotny numer **7**, więc jej czas to **20 + (7 − 1) × 25 = 170 ms**. Nie wynika stąd usunięcie klatek 13–20; są poza wskazanym zakresem widoku. Ćwiczenie wymaga jedynie fikcyjnych metadanych i nie jest opisem badania.

Źródło: [DICOM PS3.3, moduł Cine i wzór na czas względny](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.5.html).
