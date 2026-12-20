# 5.11. TCOORD: numer próbki, przesunięcie i zakres czasu

**Cel:** dobrać zapis czasu do fikcyjnego fragmentu raportu DICOM SR i wyjaśnić, co nie wynika z wartości liczbowej.

## Przypomnienie i rozwiązany przykład

W `TCOORD` wartość w `Referenced Sample Positions` jest numerem próbki przebiegu, numerowanym od 1. Ta postać odniesienia dotyczy kanałów z jednej grupy multipleksowej. `Referenced Time Offsets` określa przesunięcie w sekundach od początku danych, a `Referenced DateTime` odnosi się do czasu bezwzględnego. Typ `SEGMENT` oznacza zakres między dwoma punktami, a `POINT` jeden punkt.

W szkolnym zapisie pierwsza próbka odpowiada początkowi danych, a następne są co 0,5 s. Próbki 2 i 6 wypadają odpowiednio w 0,5 i 2,5 s od początku. Zapisany na ich podstawie odcinek ma 2 s. Numer 6 nie oznacza 6 sekund.

## Zadanie (8 pkt)

W fikcyjnej grupie G1 pierwsza próbka ma przesunięcie 0 s, kolejne są co 0,25 s. Znacznik A obejmuje od próbki 3 do próbki 11 w jednym kanale G1. Znacznik B ma wskazywać dwa punkty 0,5 s i 2,5 s od **wspólnie ustalonego** początku danych w dwóch kanałach z różnych grup G1 i G2. Nie podano daty ani strefy czasowej. Znacznik C ma opisać zakres rozpoczynający się w 2,5 s i sięgający poza koniec zarejestrowanych danych.

1. Dla A wybierz typ zakresu i pole dla numerów próbek. Podaj oba przesunięcia i długość odcinka.
2. Dla B wybierz typ zakresu i pole współrzędnych. Wyjaśnij, dlaczego nie wolno użyć jednego pola z numerami próbek obu grup ani dopisać godziny UTC.
3. Dla C wybierz typ zakresu. Czy samotna wartość 2,5 s pozwala zapisać dokładny czas trwania, w tym po zakończeniu rejestracji?

Odpowiedz krótko, ale każdą decyzję uzasadnij. Dane nie opisują pacjenta ani wyniku badania.
