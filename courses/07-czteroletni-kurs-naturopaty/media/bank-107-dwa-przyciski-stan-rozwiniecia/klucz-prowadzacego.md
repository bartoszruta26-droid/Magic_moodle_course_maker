# Klucz prowadzącego · Stan rozwinięcia właściwego panelu (8 pkt)

- 1 pkt: krok 1: A `true`, B `false`.
- 1 pkt: krok 2: A `true`, B `true`.
- 1 pkt: krok 3: A `false`, B `true`.
- 1 pkt: w kroku 1 myli się B: ogłasza rozwinięcie mimo ukrycia.
- 1 pkt: w kroku 3 myli się B: ogłasza zwinięcie mimo widoczności.
- 1 pkt: rozwiązanie przechowuje lub ustala stan osobno dla każdego panelu i sprzęga atrybut z faktyczną widocznością tego panelu.
- 1 pkt: próba aktywuje oba przyciski klawiaturą i obejmuje ponowne zamknięcie A przy otwartym B.
- 1 pkt: w każdym kroku porównuje faktyczną widoczność obu paneli z programowym stanem obu przycisków; sama ikona i ostatni zrzut nie wystarczą.

Poprawny krok 2 może być zbiegiem okoliczności, ponieważ dwie wartości rzeczywiście są wtedy identyczne. Nie przypisuj zgodności całemu kursowi na podstawie tej cechy. [W3C WCAG 2.2, 4.1.2](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html).
