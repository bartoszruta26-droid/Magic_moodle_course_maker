# 1.6. Zero na wykresie a pominięty mały przepływ

**Cel:** obliczysz, ile pola pod wykresem znika, gdy uproszczony filtr zamienia małe przepływy różne od zera na zera. To rachunek na fikcyjnych danych, nie instrukcja ustawiania aparatury ani oceny oddechu.

## Teoria

Rozważmy filtr, który raportuje zero, gdy bezwzględna wartość przepływu jest **mniejsza niż** 0,05 L/s. Przepływy równe progowi i większe pozostawia bez zmian, razem z ich znakiem. Taki zapis tłumi małe wahania, ale może też ukryć rzeczywisty mały przepływ. Z zera po filtracji nie wynika, że sygnał wejściowy był dokładnie zerowy.

Objętość ze znakiem obliczamy jako pole ze znakiem pod wykresem przepływu. W modelu z odcinkami stałego przepływu mnożymy wartość każdego odcinka przez jego czas. Dlatego długi, niski fragment może wnieść zauważalną objętość, nawet gdy zniknie z wykresu po filtracji.

## Rozwiązany przykład

Model podaje +0,30 L/s przez 1 s, potem +0,04 L/s przez 5 s i −0,10 L/s przez 3 s. Przed filtrem bilans wynosi 0,30 + 0,20 − 0,30 = **+0,20 L**. Po filtrze odcinek +0,04 staje się zerem, więc bilans wynosi **0 L** mimo dodatniego bilansu wejścia. To efekt zdefiniowanego filtru, nie dowód braku ruchu powietrza.

## Zadanie

Od początku zapisano: +0,05 L/s przez 2 s, −0,04 L/s przez 3 s oraz +0,02 L/s przez 4 s. Oblicz bilans przed i po filtracji. Wskaż, który odcinek przechodzi mimo małego przepływu, i wyjaśnij różnicę między usunięciem dodatniego a ujemnego pola.

## Odpowiedź i uzasadnienie

Przed filtrem: 0,10 − 0,12 + 0,08 = **+0,06 L**. Po filtrze pozostaje tylko pierwszy odcinek, bo +0,05 L/s jest równe progowi, nie mniejsze. Bilans po filtracji to **+0,10 L**. Usunięcie ujemnego pola zwiększa sumę o 0,12 L, a usunięcie dodatniego ją zmniejsza o 0,08 L. Razem bilans rośnie o 0,04 L, choć oba małe odcinki znikają.

Źródło pojęcia całki i pola ze znakiem: [OpenStax, Calculus Volume 2, §1.2](https://openstax.org/books/calculus-volume-2/pages/1-2-the-definite-integral). Próg jest wyłącznie założeniem zadania.
