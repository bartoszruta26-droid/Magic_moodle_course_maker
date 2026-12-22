# 7.1. Dwie krzywe ciśnienie–przepływ mogą zmienić kolejność

**Cel:** Na dwóch fikcyjnych krzywych wykażesz, że tor wymagający większego spadku ciśnienia przy jednym przepływie nie musi wymagać go przy każdym przepływie.

## Teoria

Porównując dwa tory przepływu, zestawiamy ich spadki ciśnienia przy tej samej wartości przepływu. W modelu Rohrera dla dodatniego przepływu Q zapisujemy spadek jako ΔP = aQ + bQ². Składnik liniowy i kwadratowy rosną w różnym tempie. Jeżeli jeden tor ma większe a, a drugi większe b, jeden może mieć większy spadek przy małym Q, a drugi przy większym Q. Wykresy mogą się przeciąć, choć każda krzywa rośnie.

W tej lekcji porównujemy wyłącznie fikcyjne tory i wartości w umownych jednostkach. Krzywe nie są kryteriami rozpoznania ani wskazaniem do ustawienia urządzenia.

## Rozwiązany przykład

Tor A ma ΔP = 4Q + Q², a tor B ma ΔP = Q + 3Q².

| Wspólny przepływ Q | Spadek A | Spadek B | Większy spadek |
| ---: | ---: | ---: | --- |
| 1 | 5 | 4 | A |
| 2 | 12 | 14 | B |

Obie krzywe rosną, ale kolejność się odwraca. Przy Q większym od zera z równania 4Q + Q² = Q + 3Q² otrzymujemy 3 = 2Q. W modelu krzywe przecinają się przy Q = 1,5. Równość w tym punkcie nie oznacza równości przy pozostałych przepływach.

## Zadanie do samodzielnego wykonania

Dla toru C przyjmij ΔP = 5Q + Q², a dla D: ΔP = 2Q + 2Q².

1. Porównaj spadki przy Q = 2 i przy Q = 4.
2. Oblicz przepływ dodatni, przy którym oba tory mają równy spadek. Czy jeden tor daje większy spadek w całym badanym zakresie od 2 do 4?

### Odpowiedź i uzasadnienie

Przy Q = 2 wyniki to 14 dla C i 12 dla D; przy Q = 4 to 36 dla C i 40 dla D. Odejmując wzory, otrzymujemy ΔP(C) − ΔP(D) = 3Q − Q² = Q(3 − Q). Dodatnie rozwiązanie równania równości to Q = 3, wtedy oba spadki wynoszą 24. C jest wyżej poniżej 3 w badanym zakresie, D powyżej 3. Jeżeli w praktycznej analizie masz wyłącznie dwa punkty, odwrócenie kolejności przy założeniu ciągłości uzasadnia przecięcie gdzieś między nimi, ale nie ustala dokładnego miejsca bez modelu lub kolejnych pomiarów.

**Źródło metody:** [badanie laboratoryjne zależności ciśnienie–przepływ, Intensive Care Medicine Experimental, DOI 10.1186/s40635-025-00846-5](https://link.springer.com/article/10.1186/s40635-025-00846-5). Współczynniki i tabele ćwiczenia są wymyślone.
