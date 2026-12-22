# 1.3. Pole pod sygnałem a pole względem poziomu wyjściowego

**Cel:** policzysz dwie różne miary tego samego fikcyjnego przebiegu cAMP i wskażesz, na jakie pytanie odpowiada każda z nich.

## Teoria

Pole całkowite opisuje sumę poziomu sygnału w czasie. Gdy wiadomo, że pierwszy odczyt wyznacza poziom odniesienia, można także policzyć **pole zmiany względem tego poziomu**: od każdego odczytu odejmij tę samą wartość wyjściową, a następnie oblicz pole. Równoważnie odejmij od całkowitego pola prostokąt: poziom wyjściowy × długość okna. W tym ćwiczeniu liczymy pole ze znakiem, więc przebieg poniżej poziomu wyjściowego obniża wynik. Nie zastępuj takich wartości zerem bez jawnej zmiany miary.

## Rozwiązany przykład

| Minuta | 0 | 1 | 2 |
|---|---:|---:|---:|
| A | 2 | 6 | 2 |
| B | 4 | 5 | 4 |

Łączymy odczyty prostymi. A ma całkowite pole **8**, B **9**. Po odjęciu poziomów wyjściowych: A = 8 − 2 × 2 = **4**, B = 9 − 4 × 2 = **1**. B ma większy łączny poziom, ale A większe pole ponad własnym poziomem wyjściowym w tym przedziale. Te odpowiedzi nie są sprzeczne.

## Ćwiczenie samodzielne

Dla minut 0, 1 i 2 przebieg C to 3, 5, 2, a D to 1, 4, 1. Policz dla obu pole całkowite i pole zmiany względem pierwszego odczytu. Wskaż, czy ostatni odczyt C zmienia znak wkładu poniżej poziomu wyjściowego i czy należy go zamienić na zero.

## Odpowiedź i uzasadnienie

C ma pole całkowite **7,5** i pole zmiany **1,5** (7,5 − 3 × 2). D ma pole całkowite **5** i pole zmiany **3** (5 − 1 × 2). Ostatnia wartość C po odjęciu poziomu wyjściowego to −1; część odcinka poniżej poziomu odniesienia zmniejsza wynik. Nie ucinamy jej do zera, bo liczymy różnicę ze znakiem. Sam pierwszy punkt był poziomem odniesienia na mocy modelu zadania, nie regułą dla każdego doświadczenia.

**Źródło rachunku:** [NIST DLMF §3.5: reguły trapezowe](https://dlmf.nist.gov/3.5). Liczby są fikcyjne, w umownych jednostkach. Ćwiczenie nie interpretuje wyników pacjentów.
