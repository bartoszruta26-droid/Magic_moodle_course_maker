# Moduł 69. Istotny wynik w jednej podgrupie to nie różnica między podgrupami

**Cel:** odróżnisz dwa porównania z zerem od bezpośredniego porównania efektów w podgrupach.

## Teoria

Przedział ufności efektu w podgrupie A mówi, jak precyzyjnie oszacowano efekt w A. Przedział dla B dotyczy efektu w B. Jeżeli tylko jeden z nich wyklucza zero, nie oznacza to jeszcze, że efekty się różnią. Do porównania potrzebna jest różnica efektów z własną niepewnością, na przykład test interakcji. W tym ćwiczeniu estymaty pochodzą z niezależnych grup i przyjmujemy przybliżenie normalne. Błąd standardowy ich różnicy to pierwiastek z sumy kwadratów dwóch błędów standardowych. Reguła nie przenosi się wprost na zależne estymaty.

## Przykład rozwiązany

Fikcyjna ocena ćwiczenia skupienia podaje efekt +2 punkty dla obu podgrup. W A błąd standardowy to 0,8, a w B 2. Przybliżone przedziały 95% to odpowiednio **0,43 do 3,57** i **−1,92 do 5,92**. Tylko pierwszy wyklucza zero, choć oszacowanie efektu jest identyczne. Bezpośrednie porównanie wynosi 0, z przedziałem około **−4,22 do 4,22**. Dane nie wykazały różnicy, ale nie dowodzą, że rzeczywiste efekty są równe.

## Ćwiczenie samodzielne

Zmień efekty na +3 w A i +1 w B, a oba błędy standardowe na 1. Oblicz przedziały dla grup i dla różnicy A minus B, używając mnożnika 1,96. Oceń zdanie: „Ćwiczenie działa mocniej w A, bo tylko tam przedział nie obejmuje zera”.

## Odpowiedź i uzasadnienie

A: **1,04 do 4,96**; B: **−0,96 do 2,96**. Różnica oszacowań to **+2**, jej błąd standardowy to około **1,41**, a przedział około **−0,77 do 4,77**. Różnica jest niepewna. To, że tylko jeden osobny przedział wyklucza zero, nie rozstrzyga porównania podgrup. W realnej analizie trzeba dodatkowo uwzględnić, czy podgrupy zaplanowano i ile porównań przeprowadzono. Materiał nie ocenia skuteczności ćwiczeń zdrowotnych.

Źródło: [Cochrane Handbook, rozdział 10, porównania podgrup](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10#section-10-11).
