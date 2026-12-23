# 1.3. Wspólne okno obserwacji dwóch sygnałów

**Cel:** rozróżnisz pokrycie czasowe każdego sygnału osobno od pokrycia wspólnego i obliczysz dwie średnie dla tych samych odcinków.

## Teoria

W osi podwzgórze–przysadka–nadnercza sygnały zmieniają się w czasie; wydzielanie ACTH jest pulsacyjne i może być związane czasowo ze zmianami kortyzolu. Nie wynika z tego, że średnie z różnych odcinków przedstawiają jednoczesne wartości. Jeżeli w fikcyjnym modelu porównujemy dwa sygnały, trzeba najpierw ustalić przecięcie odcinków, dla których istnieją wartości. Brak wartości nie jest zerem. Przecięcie modelowych odcinków nie dowodzi klinicznej synchronizacji ani związku przyczynowego.

## Rozwiązany przykład

Okno [0,6) min. Model X ma wartość 2 na [0,4); model Y ma wartość 6 na [2,6). Oba obejmują po 4/6 okna, ale wspólnie tylko [2,4), czyli 2/6. Wspólne pokrycie nie jest średnią dwóch odsetków pokrycia. Porównanie w [2,4) obejmuje X=2 i Y=6. Liczby są umowne, nie są stężeniami hormonów.

## Ćwiczenie samodzielne

Narysuj osiem pól minutowych [0,8). W tabeli odcinki są lewostronnie domknięte, prawostronnie otwarte. Poza nimi model nie przypisuje wartości.

| Model X (j.u.) | Model Y (j.u.) |
|---|---|
| [0,3): 2 | [0,1): 4 |
| [5,8): 8 | [2,7): 6 |

1. Oblicz pokrycie każdego modelu osobno.
2. Wypisz wszystkie wspólne odcinki i oblicz ich łączną długość i pokrycie.
3. Oblicz średnią X oraz średnią Y wyłącznie w ich wspólnych odcinkach (wartość razy długość, podzielone przez wspólną długość).
4. Porównaj ze średnimi X i Y liczonymi osobno ze wszystkich odcinków każdego modelu. Czy wynik dowodzi zależności fizjologicznej?

## Odpowiedź i uzasadnienie

X: 3+3=6 min, Y: 1+5=6 min. Każdy obejmuje 6/8=75% okna. Wspólne odcinki [0,1), [2,3), [5,7) mają 1+1+2=4 min, czyli 50%. Średnia X we wspólnych odcinkach: (2×1+2×1+8×2)/4=5 j.u. Średnia Y: (4×1+6×1+6×2)/4=5,5 j.u. Średnie osobne: X=(2×3+8×3)/6=5; Y=(4×1+6×5)/6=34/6≈5,67. Zgodność jednej średniej jest przypadkowa dla tego zadania; zmiana mianownika i przedziałów zmienia pytanie. Żaden wynik nie dowodzi zależności biologicznej, opóźnienia ani stanu zdrowia.

Źródło fizjologiczne: [Endotext – Normal Physiology of ACTH and GH Release in the Hypothalamus and Anterior Pituitary in Man](https://www.endotext.org/wp-content/uploads/pdfs/normal-physiology-of-acth-and-gh-release-in-the-hypothalamus-and-anterior-pituitary-in-man.pdf), część dotycząca pulsacyjności ACTH. Odcinki i wartości są fikcyjnym modelem matematycznym, nie protokołem klinicznym.
