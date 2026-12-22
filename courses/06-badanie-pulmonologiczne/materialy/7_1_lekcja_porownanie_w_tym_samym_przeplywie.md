# 7.1. Większy spadek ciśnienia przy innym przepływie nie przesądza o zmianie krzywej

**Cel:** rozdziel zmianę punktu pomiaru od zmiany zależności ciśnienie–przepływ w fikcyjnym modelu.

## Teoria

Jeżeli wartość spadku ciśnienia rośnie z przepływem, dwa odczyty przy różnych przepływach mogą się różnić nawet wtedy, gdy zależność między nimi jest niezmieniona. Aby porównać dwie krzywe, porównuj punkty przy **takim samym przepływie** i w porównywalnych warunkach. Zgodność przy jednym przepływie nie wystarcza do uznania za zgodne całych krzywych. Modele poniżej opisują tylko oporowy spadek ciśnienia; nie są pomiarami pacjentów.

## Rozwiązany przykład

W jednostkach umownych symulator A ma `ΔP = 4Q + 2Q²`, a symulator B ma `ΔP = 3Q + Q²`. Pierwszy zapis z A wykonano przy `Q=1`: spadek wyniósł 6. Zapis z B wykonano przy `Q=2`: spadek wyniósł 10. Porównanie 10 z 6 mówi o dwóch różnych punktach. Przy wspólnym `Q=2` symulator A daje 16, a B daje 10. Kierunek porównania jest odwrotny niż przy zestawieniu odczytów z różnych przepływów.

## Samodzielna praktyka

| Plansza | Spadek przy Q=1 | Spadek przy Q=2 |
|---|---:|---:|
| C, pomiar początkowy | 6 | 14 |
| C, ponowny zapis | 6 | 14 |
| D, drugi model | 8 | 20 |

1. Porównano wiersz początkowy C przy Q=2 z ponownym zapisem C przy Q=1. Czy zmiana z 14 na 6 wykazuje zmianę krzywej?
2. Porównano C przy Q=2 z D przy Q=1. Jak zmienia się wniosek po dopasowaniu obu przepływów do Q=2?
3. Czy zgodność dwóch punktów dowodzi zgodności poza sprawdzonymi wartościami Q?

### Odpowiedź i uzasadnienie

1. Nie. Spadek zmniejszył się w innym punkcie przepływu. Przy obu wspólnych wartościach Q zapisy C są zgodne.
2. Bez dopasowania D daje 8 wobec 14, pozornie mniej. Przy Q=2 D daje 20 wobec 14, czyli o 6 więcej w tym punkcie.
3. Nie. Można stwierdzić zgodność badanych punktów w granicach modelu, nie całej krzywej ani przyczyny zmiany.

Źródło postaci modelu: [pierwotne badanie zależności spadku ciśnienia od przepływu, Intensive Care Medicine Experimental](https://link.springer.com/article/10.1186/s40635-025-00846-5#Sec8). Liczby są fikcyjne, bez rozpoznań, ustawień skanera lub urządzenia oddechowego.
