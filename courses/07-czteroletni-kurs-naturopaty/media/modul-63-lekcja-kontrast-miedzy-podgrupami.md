# Moduł 63. Dwa wyniki w podgrupach to jeszcze nie dowód różnicy między nimi

**Cel:** rozróżnić test efektu w jednej podgrupie od testu różnicy efektów między podgrupami. [Program kursu](../course.md). To lekcja z rozwiązaniem przed samodzielną [kartą odczytu podgrup](1_7_karta_odczytu_podgrup.csv); żadna liczba nie dotyczy prawdziwego preparatu.

## Teoria

Pierwsze pytanie brzmi: „Czy oszacowanie w podgrupie A daje podstawę do odróżnienia efektu od zera?”. Drugie: „Czy efekt w A różni się od efektu w B?”. Na drugie odpowiada bezpośredni **kontrast** między efektami (np. A minus B) z miarą jego niepewności. Jeden wynik może mieć węższy przedział tylko dlatego, że grupa jest liczniejsza lub odczyty są mniej zmienne. Nie porównuj samych etykiet „istotny/nieistotny” ani nie wyliczaj przedziału kontrastu przez odejmowanie końców dwóch przedziałów. [Cochrane Handbook, §10.11.3.1](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10#section-10-11-3-1).

## Rozwiązany przykład

W fikcyjnym raporcie wpływ badanego wariantu na skalę punktową oszacowano na **+4 pkt** w A (przedział 95%: +2 do +6) i **+4 pkt** w B (−3 do +11). Pierwszy przedział nie obejmuje zera, drugi obejmuje. Oszacowania efektu są jednak identyczne. Raport nie podaje przedziału różnicy A minus B, więc nie możemy stwierdzić ani wiarygodnej różnicy, ani równoważności. Widzimy po prostu inną precyzję dwóch oszacowań.

## Ćwiczenie samodzielne

Dwa warianty tej samej fikcyjnej tabeli podają oszacowania **A = +6 pkt, B = +2 pkt**. W pierwszym raporcie nie ma przedziału kontrastu, tylko uwaga „A istotny, B nieistotny”. W drugim jest też przedział 95% dla kontrastu A minus B: **−1 do +9 pkt**.

1. Oblicz oszacowanie kontrastu.
2. Dla każdego raportu oddziel to, co wiemy z liczb, od tego, czego nie wykazano.
3. Zapisz jedno zdanie, które nie zamienia braku dowodu różnicy w dowód takiego samego wyniku.

## Odpowiedź i uzasadnienie

1. **+4 pkt** (6 − 2), czyli kierunek oszacowania wskazuje na większy efekt w A.
2. W pierwszym raporcie dwie etykiety nie testują różnicy; brakuje miary jej niepewności. W drugim przedział kontrastu obejmuje zero, a także wartości ujemne i dodatnie. Dane nie rozstrzygają różnicy; nie pokazują też, że efekty są równe.
3. Na przykład: „Oszacowana różnica to +4 pkt na korzyść A, ale przedział −1 do +9 pkt nie pozwala potwierdzić różnicy między podgrupami”. W praktyce dodatkowo sprawdź, czy podgrupy i kontrast zaplanowano przed analizą.
