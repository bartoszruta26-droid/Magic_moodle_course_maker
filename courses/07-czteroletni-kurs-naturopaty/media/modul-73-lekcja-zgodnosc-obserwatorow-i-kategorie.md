# Moduł 73. Czy 80% zgodności zawsze mówi to samo?

**Cel:** Obliczysz zgodność dwójki obserwatorów i sprawdzisz, jak na jej interpretację wpływa częstość używania kategorii.

## Teoria

Dwóch obserwatorów może niezależnie oznaczać na tych samych rysunkach widoczną cechę, np. „otwarty obrys: tak / nie”. Obserwowana zgodność to liczba prac, które oboje zaklasyfikowali tak samo, podzielona przez liczbę wspólnie opisanych prac. Nie rozstrzyga ona, czy etykiety są poprawne ani co autor miał na myśli.

Jeśli oboje prawie zawsze wybierają „tak”, sporo zgodnych etykiet jest możliwych już przy tych samych częstościach wyborów, nawet gdyby nie dopasowywali ich do tych samych prac. W modelu niezależnych wyborów liczymy zgodność oczekiwaną jako: (odsetek „tak” u A × odsetek „tak” u B) + (odsetek „nie” u A × odsetek „nie” u B). Kappa Cohena porównuje zgodność obserwowaną z tym punktem odniesienia: **κ = (obserwowana − oczekiwana) / (1 − oczekiwana)**, gdy oczekiwana < 1.

## Rozwiązany przykład

Wśród 10 rysunków w zestawie X oboje dali „tak” 8 razy, „nie” 0 razy, a rozbieżności były po 1 w każdą stronę.

- Zgodność obserwowana: (8 + 0)/10 = 0,80.
- Każde dało 9 odpowiedzi „tak” i 1 „nie”, więc zgodność oczekiwana to 0,9 × 0,9 + 0,1 × 0,1 = 0,82.
- κ = (0,80 − 0,82)/(1 − 0,82) ≈ **−0,11**. W tej małej tabeli 80% jest nieco poniżej odniesienia dla tych częstości. Nie jest to dowód, że obserwatorzy celowo sobie przeczyli.

## Ćwiczenie samodzielne

Zestaw Y też liczy 10 fikcyjnych rysunków: oboje dali „tak” 4 razy, oboje „nie” 4 razy, a pozostałe dwa rysunki to po jednej rozbieżności w każdą stronę. Oblicz oba odsetki „tak”, zgodność obserwowaną i oczekiwaną oraz κ. Czy te dwa zestawy dowodzą, że któraś osoba poprawnie odgadła intencję autora?

## Klucz z uzasadnieniem

W Y każdy użył „tak” 5 razy, czyli 50%. Zgodność obserwowana to (4 + 4)/10 = **0,80**, a oczekiwana 0,5 × 0,5 + 0,5 × 0,5 = **0,50**. Wynik κ = (0,80 − 0,50)/(1 − 0,50) = **0,60**. Surowa zgodność nie zmieniła się, ale punkt odniesienia jest inny. Żaden wynik nie mówi nic o zgodności z intencją autora ani o skuteczności arteterapii. To małe, sztucznie skonstruowane zbiory, a nie oszacowania jakości pracy tych samych obserwatorów.

**Powrót:** [Spis treści kursu, moduł 73](../course.md#rok-iii--semestr-vi).

**Źródło metody:** [Jacob Cohen, A Coefficient of Agreement for Nominal Scales](https://doi.org/10.1177/001316446002000104).
