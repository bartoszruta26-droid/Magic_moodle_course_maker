# 7.1. Wspólna skala i wspólne przesunięcie to nie to samo

**Cel:** Z dwóch fikcyjnych odczytów określ, kiedy przeliczenie zachowuje wartość różnicy, a kiedy tylko jej znak.

## Teoria
Na stanowisku szkolnym rozważamy przeliczenie `wynik = k × odczyt + d`. Dla pary policz A minus B. Identyczne dodane `d` znosi się w różnicy. Identyczne dodatnie `k` mnoży różnicę przez `k`, więc zachowuje jej znak, lecz niekoniecznie wartość. Jeżeli użyto różnych skal, nie można skrócić obliczenia do jednego mnożnika przed nawiasem.

## Przykład rozwiązany
Fikcyjne odczyty A = 8, B = 5. Różnica surowa to +3. Po dodaniu 2 do obu nadal wynosi +3. Po przeliczeniu obu przez `1,5 × odczyt + 2` dostajemy 14 oraz 9,5, czyli +4,5. Zachowana jest kolejność, nie wielkość różnicy.

## Ćwiczenie samodzielne
Druga fikcyjna tabela ma A = 9 i B = 11. Oblicz A − B:
1. Przed przeliczeniem.
2. Jeśli oba kanały mają regułę `0,5 × odczyt + 4`.
3. Jeśli tylko A ma regułę `1,5 × odczyt + 4`, a B zachowuje `0,5 × odczyt + 4`.

Wskaż, kiedy zmienia się kolejność. Przyjmij, że podane reguły odnoszą oba wyniki do tej samej jednostki ćwiczeniowej.

## Odpowiedź i uzasadnienie
1. −2.
2. 8,5 − 9,5 = −1; wspólne +4 znika, a wspólna skala zmniejsza wielkość różnicy o połowę.
3. 17,5 − 9,5 = +8; +4 nadal znika, ale współczynniki są różne, więc surowa kolejność nie wyznacza kolejności po przeliczeniu.

W notatce zapisz, które przeliczenie przypisano każdemu kanałowi. Zadanie nie mierzy niepewności współczynników i nie ustala żadnych progów klinicznych.

Tło: [NIST, Models for instrument calibration](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc361.htm). Wartości są wyłącznie dydaktyczne.
