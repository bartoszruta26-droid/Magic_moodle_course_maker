# Moduł 49. Promień krytyczny: czy grubsza otulina zawsze zmniejsza straty?

**Cel:** przewiduj kierunek zmiany strat ciepła po zwiększeniu promienia otuliny w fikcyjnym modelu cylindrycznym.

## Teoria

Ciepło przechodzi przez otulinę na zewnątrz rury, a potem jest oddawane do powietrza. Grubsza otulina wydłuża drogę przewodzenia, ale zwiększa też zewnętrzną powierzchnię oddającą ciepło. W ustalonym modelu z niezmienną temperaturą na wewnętrznej powierzchni i temperaturą powietrza, stałą przewodnością otuliny k i stałym współczynnikiem konwekcji h, te dwa efekty dają **promień krytyczny rₖ = k/h**.

Poniżej rₖ niewielkie zwiększenie promienia zewnętrznego zwiększa moc strat. Powyżej rₖ dalsze zwiększenie promienia zmniejsza moc strat. Przy rₖ moc jest największa. Gdy porównywane promienie leżą po przeciwnych stronach tej wartości, sam próg nie wystarczy do ustalenia, który z dwóch przypadków ma większe straty.

## Rozwiązany przykład

W modelu rury o promieniu wewnętrznym otuliny 4 mm przyjmij k = 0,040 W/(m·K) i h = 4 W/(m²·K).

rₖ = 0,040/4 m = **0,010 m = 10 mm**.

- Zmiana promienia zewnętrznego 5 → 8 mm: oba są poniżej 10 mm, więc moc strat **rośnie**.
- Zmiana 12 → 16 mm: oba są powyżej 10 mm, więc moc strat **maleje**.

To porównania parami w tym samym modelu, nie porównanie obu otulin z gołą rurą.

## Zadanie samodzielne

Zmień h na 8 W/(m²·K); k się nie zmienia. Oblicz nowy promień krytyczny. W którą stronę zmieniają się straty po zwiększeniu promienia zewnętrznego z 6 do 8 mm przy nowym h? Czy odpowiedź rozstrzyga też porównanie strat pomiędzy starym a nowym h?

## Odpowiedź i uzasadnienie

Nowy rₖ = 0,040/8 m = **5 mm**. Przy nowym h oba promienie, 6 i 8 mm, są powyżej progu, więc straty **maleją** przy zwiększeniu promienia. Reguła porównuje promienie dla tych samych warunków zewnętrznych. Porównanie przypadków o różnych h wymaga policzenia całkowitego oporu dla każdego z nich.

## Źródło i zakres

[MIT Unified Engineering, §17.2: łączne przewodzenie i konwekcja](https://web.mit.edu/16.unified/OldFiles/www/FALL/thermodynamics/notes/node123.html), równania 17.27–17.28. Wartości są fikcyjne. Pominięto m.in. promieniowanie i brzegi rury; model nie służy do ustalania temperatury, izolacji ani czasu zabiegów na człowieku.
