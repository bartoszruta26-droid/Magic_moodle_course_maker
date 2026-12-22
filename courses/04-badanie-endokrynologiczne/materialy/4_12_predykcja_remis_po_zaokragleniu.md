# 4.12. „Poniżej” i „nie wyżej niż” po zaokrągleniu

**Cel:** Rozpoznasz, który odczyt staje się remisem po zaokrągleniu, i oddzielisz pokrycie reguły ścisłej od pokrycia reguły dopuszczającej remis.

## Teoria

Niech próg będzie maksimum n wcześniejszych wyników. Gdy wszystkie niezaokrąglone odczyty są wymienne i nie ma remisów, dla jednego nowego odczytu pokrycie reguły „poniżej maksimum” wynosi n/(n+1). Nowy wynik jest wtedy największy tylko w jednym z n+1 równorzędnych położeń jego etykiety.

Po zastosowaniu do wszystkich wyników tego samego monotonicznego zaokrąglenia część odczytów, które przed zaokrągleniem były różne, może przyjąć tę samą liczbę. Reguła **<** po zaokrągleniu nie zalicza remisów. Reguła **≤** je zalicza. Na przykład zaokrąglony wynik mniejszy od zaokrąglonego maksimum musiał być mniejszy także przed zaokrągleniem. Z kolei wynik mniejszy przed zaokrągleniem może być po nim równy maksimum. Stąd reguła ścisła po zaokrągleniu ma pokrycie nie większe niż reguła ścisła przed nim, a reguła z równością po zaokrągleniu ma pokrycie nie mniejsze. Nie wynika z tego, ile dokładnie będzie remisów w przyszłych danych.

## Rozwiązany przykład

W karcianym modelu z czterech wartości **4,1; 4,2; 4,6; 4,8** losujemy jedną jako „nową”, a pozostałe trzy stanowią wcześniejszą próbkę. Po zaokrągleniu do jednostek mamy **4; 4; 5; 5**.

- Przed zaokrągleniem warunek < spełniają 3 z 4 możliwych losowań.
- Po zaokrągleniu warunek < spełniają 2 z 4: oba wyniki zapisane jako 4.
- Po zaokrągleniu warunek ≤ spełniają 4 z 4: oba wyniki zapisane jako 5 remisują z maksimum pozostałych.

To wyliczenie dla tych konkretnych kart i ich losowego oznaczania, nie gwarancja dla każdego stanowiska.

## Zadanie do samodzielnego wykonania

Powtórz ćwiczenie z pięcioma kartami **7,1; 7,3; 7,6; 8,2; 8,4**. Jedna losowo staje się „nowa”, pozostałe cztery są wcześniejsze. Zaokrąglij do pełnych jednostek. Ile losowań spełnia < przed i po zaokrągleniu, a ile spełnia ≤ po zaokrągleniu? Czy możesz podać 80% jako dokładne pokrycie reguły na zapisanych zaokrąglonych danych?

### Odpowiedź i uzasadnienie

Po zaokrągleniu karty to **7; 7; 8; 8; 8**. Przed zaokrągleniem warunek < spełniają **4/5**. Po zaokrągleniu < spełnia **2/5**, a ≤ **5/5**. W tym konkretnym losowaniu etykiety z pięciu kart 80% dotyczy porównania przed zaokrągleniem, nie jednej z dwóch reguł na zapisanych liczbach. W innym zestawie liczba remisów może być inna. Jeżeli wcześniej i później stosowano różne reguły zaokrąglenia, powyższy argument o zachowaniu kolejności wymaga osobnego sprawdzenia.

**Źródło tła:** [Shorter nonparametric prediction intervals for an order statistic from a future sample](https://www.sciencedirect.com/science/article/abs/pii/S0167715214001424). Przykłady z kart są własnym wyprowadzeniem z rang i nie dotyczą progów klinicznych.
