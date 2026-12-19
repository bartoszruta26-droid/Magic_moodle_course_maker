# Lekcja 5.6. Od adresu piksela do położenia w przestrzeni

**Cel:** Na dwóch fikcyjnych siatkach TK wyznaczysz położenie środka piksela i wyjaśnisz, dlaczego identyczny adres w siatce nie oznacza identycznego punktu w przestrzeni.

Uzupełnienie [modułu 5.6](../course.md) i [lekcji o odstępach w płaszczyźnie](5_6_lekcja_kroki_piksela_a_odleglosc_w_plaszczyznie.md). Wystarczy kartka w kratkę. Nie używamy obrazów ani danych pacjentów.

## Teoria

Indeksy wiersza i kolumny to adres w siatce. Żeby zamienić ten adres na współrzędne w milimetrach, trzeba wiedzieć, **gdzie leży środek pierwszego piksela**, **w którą stronę prowadzą osie siatki** i **ile milimetrów ma krok**. W DICOM odpowiadają za to odpowiednio Image Position (Patient), Image Orientation (Patient) i Pixel Spacing.

Liczymy od zera. Przejście do następnej kolumny to ruch wzdłuż wiersza; używamy drugiej liczby z Pixel Spacing. Przejście do następnego wiersza to ruch wzdłuż kolumny; używamy pierwszej liczby. Oba przesunięcia dodajemy do środka piksela (0, 0), nie do jego krawędzi. W przykładach wszystkie punkty pozostają na tej samej wysokości z, a siatki mają wspólny układ współrzędnych.

## Przykład rozwiązany

Środek piksela (wiersz 0, kolumna 0) jest w punkcie (10; 20; 30) mm. Kolejna kolumna leży w kierunku +x, kolejny wiersz w kierunku +y. Odstęp wierszy to 2 mm, kolumn 0,5 mm. Piksel (wiersz 2, kolumna 6) ma zatem przesunięcie (3; 4; 0) mm: 6 × 0,5 w osi x i 2 × 2 w osi y. Jego środek leży w punkcie **(13; 24; 30) mm**.

## Zrób samodzielnie

Siatka B ma ten sam środek pierwszego piksela i te same odstępy. Jednak kolejne kolumny biegną w kierunku +y, a kolejne wiersze w kierunku −x. Narysuj kierunki jako dwie strzałki.

1. Gdzie leży środek piksela (wiersz 2, kolumna 6) siatki B?
2. Czy środki piksela (0, 0) w obu siatkach są w tym samym punkcie? A środki piksela (2, 6)?
3. W opisie siatki C podano odstępy i kierunki, ale nie podano położenia pierwszego środka. Czy można wyznaczyć przesunięcie od tego środka? Czy można podać współrzędne punktu (2, 6) w układzie przestrzennym?

## Odpowiedź i uzasadnienie

1. Sześć kroków kolumn daje +3 mm w osi y, a dwa kroki wierszy −4 mm w osi x. Środek to **(6; 23; 30) mm**.
2. Początek jest wspólny: (10; 20; 30) mm. Piksel (2, 6) ma różne położenia: (13; 24; 30) i (6; 23; 30) mm. Ten sam adres i skala nie zastępują orientacji.
3. Można obliczyć przesunięcie od pierwszego środka, bo znamy kroki i ich kierunki. Nie można wyznaczyć współrzędnych przestrzennych bez miejsca startu. Położenie nie jest też podstawą do porównania różnych, niedopasowanych układów odniesienia.

**Źródło:** [DICOM PS3.3, C.7.6.2.1.1: położenie i orientacja obrazu](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html#sect_C.7.6.2.1.1).
