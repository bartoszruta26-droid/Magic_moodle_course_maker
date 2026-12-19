# 5.4. Odstęp skośnych przekrojów nie jest różnicą współrzędnych z

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązane: [Grubość warstwy a odstęp środków](5_4_lekcja_grubosc_warstwy_a_odstep_srodkow.md), [Wspólne badanie a wspólny układ](5_11_lekcja_wspolne_badanie_a_wspolny_uklad.md).

## Cel

Na fikcyjnych danych geometrycznych obliczysz odstęp pomiędzy równoległymi przekrojami, uwzględniając ich orientację.

## Teoria

DICOM rozróżnia **pozycję pierwszego woksela** `Image Position (Patient)` i **kierunki wiersza oraz kolumny** `Image Orientation (Patient)`. Pozycja daje punkt na płaszczyźnie obrazu, a kierunki pozwalają wyznaczyć wektor prostopadły do niej. W równoległych przekrojach zgodnego układu przestrzennego odstęp mierzy się prostopadle do płaszczyzn. Różnica samych współrzędnych z działa w szczególnym przypadku, gdy ta oś jest do nich prostopadła.

Jeżeli **n** jest wektorem jednostkowym prostopadłym do obu płaszczyzn, a **Δ = B − A** różnicą ich przykładowych pozycji, to odstęp wynosi **|Δ · n|**. Kropka oznacza pomnożenie par współrzędnych i dodanie iloczynów, a pionowe kreski oznaczają wartość bezwzględną. Element przesunięcia wzdłuż płaszczyzny nie zwiększa jej odstępu od drugiej płaszczyzny. Nie jest to miara grubości przekroju.

## Rozwiązany przykład

W fikcyjnym modelu równoległym kierunki wiersza i kolumny to (1; 0; 0) i (0; 0,8; −0,6). Ich iloczyn wektorowy daje jednostkowy **n = (0; 0,6; 0,8)**. Pozycje to A = (0; 0; 0) mm oraz B = (0; 3; 4) mm.

Różnica z to 4 mm. Odstęp płaszczyzn wynosi **|0 × 0 + 3 × 0,6 + 4 × 0,8| = 5 mm**. Tutaj przesunięcie jest w całości prostopadłe do przekroju, więc przypadkiem również długość całego wektora przesunięcia wynosi 5 mm. W zadaniu nie zakładaj tego z góry.

## Zadanie do samodzielnego wykonania

Zachowaj A i wektor **n**. Przyjmij fikcyjne pozycje C = (5; 3; 4) mm oraz D = (0; 4; 0) mm. W obu kartach orientacja pozostaje taka sama jak w przykładzie.

1. Oblicz prostopadły odstęp A–C. Czy 5 mm przesunięcia w osi x zwiększa odstęp?
2. Oblicz odstęp A–D. Czy równe z w obu zapisach oznacza tę samą płaszczyznę?
3. Czy można użyć tej samej reguły jako pojedynczej stałej odległości między dwoma przekrojami o różnych, nierównoległych orientacjach?

## Odpowiedź i uzasadnienie

1. **5 mm**. Pierwsza współrzędna n jest zerem, więc 5 mm w osi x biegnie w płaszczyźnie i nie wnosi nic do odstępu.
2. **2,4 mm**, bo 4 × 0,6 = 2,4. Takie samo z nie czyni z dwóch skośnych przekrojów jednej płaszczyzny.
3. Nie. Nierównoległe płaszczyzny nie mają jednego stałego odstępu mierzonego wspólną normalną. Najpierw trzeba sprawdzić orientację oraz zgodność układu, zamiast porównywać same liczby z.

To ćwiczenie z geometrii umownej, bez rzeczywistych obrazów i wniosków diagnostycznych.

Źródło metadanych: [DICOM PS3.3, C.7.6.2.1.1: Image Position and Image Orientation](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.2.html#sect_C.7.6.2.1.1).
