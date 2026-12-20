# Moduł 10. Transformator: wyższe napięcie nie musi oznaczać większego prądu

## Cel
Po lekcji potrafisz obliczyć napięcie i prąd po obu stronach idealnego transformatora z opornikiem po stronie wtórnej. Pracujemy na papierze, bez podłączania urządzeń.

## Teoria
Zmienne pole magnetyczne łączy dwa uzwojenia. Jeżeli pierwsze ma N₁ zwojów, a drugie N₂, to dla idealnego transformatora stosunek skutecznych napięć U₂/U₁ wynosi N₂/N₁. Po stronie wtórnej z opornikiem prąd I₂ wynosi U₂/R. W tym modelu wejście i wyjście przekazują tę samą moc: U₁I₁ = U₂I₂. Zatem prąd po stronie o wyższym napięciu jest niższy niż po drugiej stronie **tego samego obciążonego transformatora**. Nie oznacza to, że prąd wyjściowy jest niezależny od opornika.

## Rozwiązany przykład
W symulacji na wejściu jest 4 V, a liczby zwojów wynoszą 100 i 200. Wyjście daje 8 V. Opornik 16 Ω pobiera 0,5 A, więc jego moc wynosi 4 W. Po stronie wejściowej przepływa 1 A: przy napięciu dwa razy niższym prąd jest dwa razy większy. Wszystkie napięcia i prądy są wartościami skutecznymi.

## Ćwiczenie samodzielne
Drugi model ma 150 zwojów po stronie wejściowej i 50 po wtórnej. Podano napięcie wejściowe 9 V. Po stronie wtórnej jest opornik 6 Ω. Oblicz napięcie wyjściowe, oba prądy i moc przekazaną opornikowi. Co stanie się z prądami, jeśli w tym samym idealnym modelu podwoisz opór, utrzymując napięcie wejściowe?

## Odpowiedź i uzasadnienie
Przekładnia napięcia wynosi 1/3, więc na wyjściu jest **3 V**. Prąd wyjściowy to **0,5 A**, moc to **1,5 W**, a prąd wejściowy to **1/6 A** (około 0,167 A). Po zmianie oporu na 12 Ω wyjście nadal ma 3 V, ale prąd wyjściowy maleje do 0,25 A. Prąd wejściowy też maleje o połowę, do 1/12 A, bo przy tym samym napięciu wejściowym model pobiera połowę wcześniejszej mocy.

Źródło: [OpenStax, University Physics, §15.6 Transformers](https://openstax.org/books/university-physics-volume-2/pages/15-6-transformers). Model pomija straty i dotyczy obliczeń dydaktycznych, nie doboru ani używania sprzętu.
