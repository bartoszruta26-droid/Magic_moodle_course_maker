# 1.3. Stały sygnał, krótkotrwała odpowiedź: dwie drogi wpływu

**Cel:** rozpoznać, że przejściowy wzrost odpowiedzi przy niezmienionym wejściu nie dowodzi obecności sprzężenia zwrotnego.

## Teoria

Jedno wejście może wpływać na wynik dwiema drogami. W fikcyjnym modelu sygnał przyspiesza odpowiedź bezpośrednio, a jednocześnie uruchamia wolniejsze działanie hamujące. Obie drogi spotykają się na wyjściu. Jeżeli wyjście nie oddziałuje z powrotem na wejście lub wcześniejszą część tej sieci, nie powstaje zamknięta pętla sprzężenia zwrotnego. Mimo to wynik może najpierw wzrosnąć, a potem wrócić do poziomu wyjściowego. [Mangan i Alon, teoretyczna analiza sieci z dwiema drogami wpływu](https://pmc.ncbi.nlm.nih.gov/articles/PMC218699/). Tu używamy wyłącznie papierowego schematu, którego nie przypisujemy konkretnej osi hormonalnej.

## Rozwiązany przykład

Wynik wyjściowy to 10. Po włączeniu stałego sygnału szybka droga dodaje 4, a droga hamująca odejmuje kolejno 0, 2 i 4. Wynik wynosi zatem kolejno **14, 12, 10**. W ostatnim kroku nie wrócił sygnał do zera; wyrównały się dwa przeciwne wkłady. Nie dodano żadnej strzałki od wyniku do poprzedniego etapu.

## Zadanie samodzielne

W drugim modelu wynik początkowy to 12. Sygnał włącza się w kroku 1 i pozostaje stały w każdym następnym kroku. Wkład szybki wynosi stale +5. Droga wolna w krokach 1–4 odejmuje 0, 2, 4 i 5.

1. Oblicz wynik w każdym kroku.
2. Czy wynik w kroku 4 dowodzi, że sygnał wyłączono? Uzasadnij.
3. Narysuj schemat strzałkami. Jaki rodzaj połączenia trzeba byłoby wykazać dodatkowo, żeby uzasadnić twierdzenie o sprzężeniu zwrotnym?

## Odpowiedź i uzasadnienie

1. **17, 15, 13, 12.**
2. **Nie.** Sygnał nadal działa zgodnie z opisem. W czwartym kroku +5 i −5 znoszą się na wyjściu.
3. Sygnał prowadzi do wyniku przez szybką drogę oraz przez wolniejszą drogę hamującą. Żeby mówić o sprzężeniu zwrotnym, trzeba wykazać wpływ wyjścia albo jego następstwa na wcześniejszy etap, który może ponownie wpłynąć na wyjście. Sam kształt odpowiedzi tego nie rozstrzyga.

Liczby pokazują możliwość w modelu. Nie wyjaśniają konkretnego wyniku hormonalnego i nie są zaleceniem klinicznym.
