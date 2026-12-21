# 1.3. Nasycenie jednej drogi usuwania nie wyznacza granicy całego układu

**Cel:** sprawdzić, czy stały dopływ może zostać zrównoważony, gdy model obejmuje jedną drogę nasycającą się i jedną liniową.

## Teoria

W dydaktycznym modelu o stałej objętości stan ustalony wymaga, by łączna szybkość usuwania była równa dopływowi. Pierwsza droga ma tempo M × C/(K + C), które przy rosnącym stężeniu C zbliża się do M. Druga droga usuwa k × C jednostek na minutę. Jeśli działają równolegle na tę samą pulę, ich szybkości dodajemy. Granica M dotyczy więc pierwszej drogi, nie sumy. W tym modelu k > 0 sprawia, że suma nadal rośnie przy zwiększaniu C.

## Rozwiązany przykład

Stały dopływ wynosi 8 jednostek/min. Pierwsza droga ma M = 6 i K = 2, więc sama nie może usunąć 8 jednostek/min. Dodajmy drogę liniową o k = 1. Przy C = 4 pierwsza droga usuwa 6 × 4/(2 + 4) = 4 jednostki/min, a druga 4 jednostki/min. W tym punkcie łączny odpływ wynosi 8 i bilans jest zerowy.

## Zadanie samodzielne

Stały dopływ wynosi 10 jednostek/min. Droga nasycająca się ma M = 9 i K = 4, a droga liniowa k = 0,5. Oblicz łączne usuwanie dla C = 4 oraz dla C = 8. Wskaż stan ustalony spośród tych dwóch stężeń. Czy pierwsza droga mogłaby sama osiągnąć taki bilans?

## Odpowiedź i uzasadnienie

Dla C = 4 drogi usuwają 4,5 i 2 jednostki/min, razem 6,5. Dopływ przeważa. Dla C = 8 drogi usuwają 6 i 4 jednostki/min, razem 10, więc to stan ustalony modelu. Pierwsza droga nie wystarczy sama, bo jej tempo jest mniejsze niż 9 przy każdym skończonym C. To umowny model rachunkowy, nie opis konkretnego hormonu ani zalecenie kliniczne.
