# 12.8. Przedział różnicy ryzyka przechodzi przez zero: co dzieje się z NNT?

**Cel:** przeliczyć granice przedziału na skalę liczby osób potrzebnych do uzyskania jednego dodatkowego efektu i prawidłowo zachować kierunek efektu.

## Teoria i rozwiązany przykład

W tym ćwiczeniu definiujemy **Δ = ryzyko niepożądanego zdarzenia w porównaniu − ryzyko w grupie badanej**. Dodatnia Δ wskazuje korzystną różnicę w tym kierunku, ujemna mniej korzystną. Dla dodatniej Δ odwrotność **1/Δ** daje liczbę potrzebną dla jednej dodatkowej korzyści (NNTB), a dla ujemnej używamy **1/|Δ|** i opisujemy kierunek jako szkodę (NNTH). Zera nie dzielimy: gdy różnica zbliża się do zera, liczba rośnie bez ograniczenia.

**Przykład:** Δ = +0,05, a 95% przedział dla Δ to od −0,02 do +0,10. Oszacowanie punktowe NNTB wynosi **20**. Granica po stronie korzyści to NNTB **10**, po stronie szkody NNTH **50**; po obu stronach przedział sięga dowolnie dużych liczb. Zapis „od 10 do 50” byłby błędny, bo zgubiłby zmianę kierunku i zero różnicy.

## Zadanie (8 pkt)

W dwóch fikcyjnych porównaniach zdarzenia oceniano w tym samym czasie:

| Porównanie | Punktowa Δ | 95% przedział dla Δ |
|---|---:|---|
| A | +0,10 | od +0,04 do +0,20 |
| B | +0,04 | od −0,04 do +0,20 |

1. Oblicz oszacowania punktowe dla A i B i wskaż ich kierunek.
2. Przekształć przedział A: podaj obie granice w prawidłowej kolejności.
3. Dla B podaj dolną skończoną granicę liczby po stronie korzyści i po stronie szkody. Wyjaśnij, co dzieje się w pobliżu zera.
4. Czy dodatni punktowy wynik B wyklucza szkodliwy kierunek różnicy? Czy odpowiedź stanowi zalecenie dla konkretnej osoby?

Liczby są syntetyczne. Uzasadnij każdy krok.
