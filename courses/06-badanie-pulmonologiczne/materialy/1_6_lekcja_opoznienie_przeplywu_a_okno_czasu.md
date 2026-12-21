# 1.6. Opóźnienie przepływu a pole ucięte przez okno

**Cel:** wyjaśnić, dlaczego samo przesunięcie sygnału nie zmienia całkowitej objętości, ale może zmienić wynik liczony do sztywnej granicy czasu.

## Teoria

W prostym modelu pole pod wykresem przepływu oznacza objętość: przy stałym przepływie mnożymy wartość w L/s przez czas w sekundach. Czyste opóźnienie przesuwa cały wykres w prawo, nie zmieniając wysokości ani długości impulsu. Całe pole zostaje takie samo. Jeśli jednak oprogramowanie sumuje tylko wartości w ustalonym oknie, część przesuniętego impulsu może znaleźć się poza jego granicą.

## Rozwiązany przykład

W fikcyjnym modelu przepływ 2 L/s trwa od 1 s do 3 s. Pełne pole to 4 L. Po opóźnieniu o 1 s ten sam impuls widać od 2 s do 4 s. W sztywnym oknie 0–3 s widać tylko sekundę, więc wynik to 2 L. Jeśli uwzględnimy cały impuls, nadal otrzymamy 4 L.

## Zadanie samodzielne

Symulator podaje przepływ 1,5 L/s od 0,5 s do 2,5 s; poza impulsem przepływ wynosi 0. Zapis ma czyste opóźnienie 0,75 s. Jakie pole w sztywnym oknie 0–3 s otrzymamy bez opóźnienia i po opóźnieniu? Ile sygnału pozostaje poza oknem? Czy opóźnienie zmienia pełne pole impulsu?

## Odpowiedź i uzasadnienie

Bez opóźnienia całe 2 s mieszczą się w oknie: 1,5 × 2 = 3 L. Z opóźnieniem impuls trwa od 1,25 do 3,25 s. W oknie mieści się 1,75 s, czyli 2,625 L, a poza nim 0,25 s, czyli 0,375 L. Suma nadal wynosi 3 L. Mniejszy odczyt pokazuje tu obcięcie okna, nie osłabienie sygnału. To uproszczona symulacja, nie instrukcja oceny badania oddechowego.
