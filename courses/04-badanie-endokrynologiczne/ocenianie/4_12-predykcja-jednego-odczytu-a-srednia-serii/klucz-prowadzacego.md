# 4.12 · Klucz: predykcja zależy od liczby przyszłych odczytów

| Pytanie | Obliczenie połowy szerokości | Przedział po zaokrągleniu | Czy liczba 56 się mieści? |
|---|---|---|---|
| Średnia procesu | 2,131 × 4 / √16 = 2,131 | 47,87–52,13 | Nie |
| Jeden przyszły odczyt | 2,131 × 4 × √(1/16 + 1) ≈ 8,79 | 41,21–58,79 | Tak |
| Średnia z czterech nowych odczytów | 2,131 × 4 × √(1/16 + 1/4) ≈ 4,77 | 45,23–54,77 | Nie |

Wartość 56 może mieścić się w predykcji pojedynczej obserwacji, a nie mieścić się w predykcji średniej nowej serii. To nie sprzeczność: przedziały odnoszą się do innych wielkości. Przedział dla średniej procesu nie służy do sprawdzania pojedynczego odczytu.

Jeśli cztery wartości są kopiami jednej obserwacji, nie używaj `m = 4`. Zachowaj informację o jednym niezależnym odczycie i dobierz przedział do tej sytuacji. Nie uzasadniaj węższego zakresu liczbą zapisanych kopii.

## Kryteria (8 pkt)

- 3 pkt: po 1 pkt za każdy poprawnie obliczony i podpisany przedział.
- 2 pkt: po 1 pkt za poprawne odniesienie wartości 56 do każdej z dwóch predykcji.
- 1 pkt: poprawne odniesienie 56 do przedziału dla średniej, bez użycia go jako predykcji.
- 1 pkt: wyjaśnienie, dlaczego jeden odczyt i średnia czterech mają różne przewidywania.
- 1 pkt: odrzucenie `m = 4` dla kopii jednej obserwacji.

Dopuszczalne różnice wynikające z zaokrągleń. Materiał nie ustala zakresu referencyjnego ani kryterium klinicznego.

Źródło: [NIST, Prediction Limits (mean)](https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/predlimi.htm).
