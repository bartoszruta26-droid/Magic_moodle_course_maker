# Moduł 69. Mediany grup nie wystarczą do obliczenia mediany łącznej

**Cel:** Z danych pojedynczych osób policzysz medianę łączną i wyjaśnisz, dlaczego ważenie median grup nie musi jej odtworzyć.

## Teoria

Mediana znajduje się w środku uporządkowanych wyników. Gdy wyników jest parzyście, w tym ćwiczeniu przyjmujemy średnią dwóch środkowych wartości. Po połączeniu grup na nowo ustalamy pozycje wszystkich obserwacji. Mediany i liczebności grup nie pokazują, gdzie leżą pozostałe wartości, więc nie mówią, które obserwacje trafią w środek połączonej listy. Średnią arytmetyczną grup można połączyć, ważąc liczebnością każdej grupy; mediana nie działa według tej reguły.

## Rozwiązany przykład

W dwóch fikcyjnych grupach warsztatowych odnotowano liczby ukończonych zadań. W A wyniki to 0, 0, 9 (mediana 0), a w B 4, 5, 6 (mediana 5). Średnia median to 2,5. Po połączeniu dostajemy **0, 0, 4, 5, 6, 9**; dwie środkowe wartości to 4 i 5. Mediana łączna wynosi **4,5**, a nie 2,5.

## Zadanie samodzielne

Porównaj dwa fikcyjne zestawy:

| Zestaw | Grupa A | Grupa B |
|---|---|---|
| X | 0, 2, 2 | 3, 4, 4, 5, 6 |
| Y | 0, 2, 9 | 0, 1, 4, 5, 6 |

Oblicz mediany grup i mediany połączone dla X i Y. Czy ktoś, kto zna tylko liczebności 3 i 5 oraz mediany 2 i 4, odtworzy z nich na pewno medianę łączną?

### Odpowiedź i uzasadnienie

W obu zestawach mediany grup to **2 i 4**. W X środkowa para po połączeniu to **3 i 4**, więc mediana wynosi **3,5**. W Y uporządkowane wyniki to 0, 0, 1, 2, 4, 5, 6, 9. Środkowa para to **2 i 4**, więc mediana wynosi **3**. Ważona średnia median to w obu przypadkach 3,25, więc nie rozróżnia X od Y. Jeśli raport podaje tylko mediany i liczebności, odnotuj brak potrzebnych danych zamiast wyliczać medianę zastępczą.

Dane dotyczą fikcyjnych warsztatów, nie skuteczności leczenia.
