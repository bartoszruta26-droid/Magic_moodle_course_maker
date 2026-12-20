# Lekcja 1.6. Stały błąd przepływu może dać narastający błąd objętości

**Cel:** Na podstawie fikcyjnego przepływu obliczysz przyrost zarejestrowanej objętości i oddzielisz zmianę rzeczywistą od błędu zerowania.

Uzupełnienie [modułu 1.6](../course.md). Wszystkie dane są wymyślone. Zadanie nie jest instrukcją kalibracji ani podstawą oceny wyniku pacjenta.

## Teoria

Objętość przepływającą przez przekrój można obliczyć, sumując przepływ pomnożony przez czas w kolejnych odcinkach. Dla stałego przepływu Q przez czas t otrzymujemy **ΔV = Q × t**. Jeżeli czujnik dodaje stałe przesunięcie b do każdej wartości przepływu, błąd przyrostu objętości po czasie t jest równy **b × t**. Czujnik może zatem pokazywać stale tę samą odchyłkę przepływu, podczas gdy błąd zsumowanej objętości rośnie z czasem. To nie dowodzi dryfu samego czujnika.

W pomiarach spirometrycznych kontrola zera przepływu jest częścią kontroli jakości. Nie używamy papierowego modelu do poprawiania gotowego raportu bez sprawdzenia pomiaru właściwą metodą.

## Przykład rozwiązany

Rzeczywisty przepływ na papierze wynosi **0 l/s**. Czujnik pokazuje stale **+0,02 l/s**. Po 5 s przyrost wyliczony z odczytu wynosi **0,10 l**, a po 10 s **0,20 l**, choć rzeczywisty przyrost to zero. Podwojenie czasu podwoiło błąd objętości, nie błąd każdej próbki przepływu.

## Zrób samodzielnie

Przez pierwsze 4 s rzeczywisty przepływ wynosi 0,30 l/s, przez kolejne 6 s wynosi zero. Czujnik przez cały czas dodaje +0,01 l/s.

1. Oblicz rzeczywisty przyrost objętości po 10 s.
2. Oblicz przyrost zarejestrowany w obu odcinkach i ich sumę.
3. Obok zdania „po zatrzymaniu przepływu objętość rzeczywiście dalej rosła” napisz, czy z tej karty wynika taki wniosek.

## Odpowiedź i uzasadnienie

1. **0,30 × 4 + 0 × 6 = 1,20 l**.
2. **0,31 × 4 = 1,24 l** oraz **0,01 × 6 = 0,06 l**, razem **1,30 l**. Błąd **0,10 l** odpowiada 0,01 l/s × 10 s.
3. **Nie.** W drugim odcinku rzeczywisty przepływ w modelu jest zerowy. Rośnie tylko suma obciążonych odczytów, więc nie należy mylić zapisu z rzeczywistym przepływem.

Źródło praktyki kontroli zera: [ATS/ERS, Standardization of Spirometry 2019 Update](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/). Obliczenia powyżej są modelem dydaktycznym.
