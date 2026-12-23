# 7.1. Dwie zgodne próbki nie oznaczają ciągłego stanu

**Cel:** po lekcji uczestnik potrafi odróżnić odsetek punktowych odczytów od czasu trwania stanu w zapisie.

## Teoria
Obserwacje techniczne mogą opisywać pojedynczą chwilę albo cały przedział. W przypadku punktowych odczytów nie wiadomo, co zachodziło między nimi, jeśli nie ma dodatkowego zapisu lub uzasadnionego modelu. Większa liczba próbek pozwala sprawdzić więcej chwil, ale nie zamienia ich w ciągłe potwierdzenie. Liczba próbek W podzielona przez liczbę próbek odpowiada na pytanie o próbki, nie o procent czasu ciągłego stanu W.

## Rozwiązany przykład
W fikcyjnym modelu wskaźnik może przyjmować W lub N. Odczyty w chwilach 0 i 4 s dają W. Model A ma W przez całe 4 s. Model B ma W tylko w przedziałach [0,1) i [3,4], z N między nimi. Oba modele zgadzają się z dwoma odczytami, lecz czas W wynosi odpowiednio 4 s i 2 s. Dodatkowy odczyt w 2 s rozróżniłby te dwa modele: A=W, B=N. Nie potwierdzi jednak całej dowolnej krzywej.

## Zadanie praktyczne
Na papierowej osi 0–6 s zapisano punktowe odczyty:
| Chwila (s) | Stan |
|---:|---|
| 0 | W |
| 2 | W |
| 4 | N |
| 6 | W |

Dwa możliwe przebiegi:
- P: W w [0; 3) i [5; 6], N w pozostałym czasie;
- Q: W w [0; 0,5), [1,5; 2,5) i [5,5; 6], N w pozostałym czasie.

Zapis przedziałów czytaj jako „początek w sekundach; koniec w sekundach”, np. [0; 0,5).

1. Oblicz odsetek odczytów W.
2. Oblicz łączny czas W i procent czasu W w modelach P i Q.
3. Czy oba modele są zgodne z czterema punktowymi odczytami? Wskaż jedną dodatkową chwilę, która pozwoli je rozróżnić.
4. Napisz zdanie do dokumentacji, jeżeli otrzymano wyłącznie powyższe cztery próbki.

## Odpowiedź i uzasadnienie
1. 3/4 = 75% próbek.
2. P: 3+1=4 s, 4/6≈66,7%; Q: 0,5+1+0,5=2 s, 2/6≈33,3%.
3. Tak, 0, 2 i 6 należą do W, 4 do N w obu. W chwili 1 s P ma W, Q ma N.
4. „W wystąpiło w trzech z czterech punktowych odczytów; czas ciągłego występowania W pozostaje nieustalony bez danych o przebiegu między punktami”.

Umowne W/N nie oznaczają progu chorobowego, objawu ani zalecenia pomiarowego. Ćwiczenie dotyczy jakości interpretacji danych, a nie diagnostyki.

Źródło ogólne: [OpenStax, Introductory Statistics, 1.2 Data, Sampling, and Variation](https://openstax.org/books/introductory-statistics/pages/1-2-data-sampling-and-variation-in-data-and-sampling). Przebiegi skonstruowano wyłącznie dla ćwiczenia.
