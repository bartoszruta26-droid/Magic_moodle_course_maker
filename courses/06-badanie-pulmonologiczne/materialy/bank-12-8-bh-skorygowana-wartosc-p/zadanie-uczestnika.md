# 12.8. Zadanie oceniane: skorygowane wartości p w metodzie Benjamini–Hochberga

**Cel:** obliczyć skorygowane wartości p dla rodziny fikcyjnych porównań i odnieść je do jednego progu FDR.

## Teoria i przykład

Posortuj wartości p rosnąco. Dla rangi i i m porównań oblicz wartość pomocniczą m × p(i)/i. Skorygowana wartość dla rangi i jest najmniejszą spośród wartości pomocniczych od rangi i do końca listy (maksymalnie 1). Dlatego najłatwiej liczyć od końca i pamiętać najmniejszą dotychczasową wartość. Wynik przypisz z powrotem do nazwy porównania.

**Przykład rozwiązany:** dla p = 0,020; 0,031; 0,200 wartości pomocnicze to 0,060; 0,0465; 0,200. Po przejściu od końca dostajemy 0,0465; 0,0465; 0,200. Przy progu 0,05 pierwsze dwa porównania przechodzą mimo początkowej wartości pomocniczej 0,060 dla pierwszego.

## Zadanie (8 pkt)

W fikcyjnej ocenie czterech elementów kursu uzyskano: **A: 0,270; B: 0,024; C: 0,100; D: 0,018**. To jedna rodzina porównań; wybierz próg **0,05** dla metody BH.

1. Ułóż porównania według wartości p i nadaj rangi (2 pkt).
2. Oblicz cztery pomocnicze wartości m × p(i)/i (2 pkt).
3. Oblicz cztery wartości skorygowane. Podaj je w kolejności A, B, C, D (2 pkt).
4. Wskaż, które porównania przechodzą próg 0,05, i wyjaśnij, dlaczego 0,048 nie jest prawdopodobieństwem, że pojedyncza hipoteza jest prawdziwa (2 pkt).

[Benjamini i Hochberg: artykuł metodyczny](https://academic.oup.com/jrsssb/article/57/1/289/7035855), [dokumentacja R: metoda BH](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html).
