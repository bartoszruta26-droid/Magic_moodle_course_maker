# Moduł 34. Identyfikator próbki nie zawsze wystarcza do połączenia odczytów

**Cel:** rozpoznać, kiedy powtórzenia tej samej próbki wymagają klucza z dwóch pól, zanim zacznie się liczyć zależność między odczytami.

## Teoria

Żeby porównać X i Y z tej samej powtórki, trzeba wiedzieć, które dwa odczyty do niej należą. Gdy numer próbki powtarza się w obu tabelach, łączenie tylko po numerze próbki dopasuje każdy wiersz X do każdego pasującego wiersza Y. Dwa odczyty po każdej stronie dają wówczas cztery pary, a nie dwie. Jeśli oba dzienniki używają tego samego, potwierdzonego numeru powtórki, kluczem może być para „próbka, numer powtórki”.

## Rozwiązany przykład

W próbce A odczyty X z powtórek 1 i 2 to 1 i 3, a Y odpowiednio 2 i 6. Poprawne pary to (1, 2) i (3, 6). Łączenie tylko po A dodaje (1, 6) i (3, 2). Obie dodane pary składają się z istniejących liczb, ale nie są pomiarami z tej samej powtórki. Liczba wierszy w połączonej tabeli nie świadczy o liczbie wykonanych prób.

## Ćwiczenie samodzielne

| Próbka | Powtórka | X | Y w drugim dzienniku |
|---|---:|---:|---:|
| A | 1 | 2 | 6 |
| A | 2 | 6 | 18 |
| B | 1 | 3 | 9 |
| B | 2 | 5 | 15 |

Policz liczbę par przy łączeniu po samej próbce i przy łączeniu po próbce i powtórce. Podaj jedną parę pozorną. Następnie usuń z dziennika Y odczyt B/2. Ile pozostaje par potwierdzonych i co należy zrobić z X dla B/2?

## Odpowiedź i uzasadnienie

Po samej próbce powstaje 2×2 + 2×2 = 8 par. Po złożonym kluczu są cztery: (2, 6), (6, 18), (3, 9), (5, 15). Pozorna para (2, 18) łączy różne powtórki A. Po usunięciu Y dla B/2 pozostają trzy potwierdzone pary. Zaznacz brak Y dla B/2 i podaj liczebność trzech pełnych par; nie podstawiaj Y z B/1 ani zera. Jeżeli oba dzienniki niezależnie numerowały powtórki, przed łączeniem potrzebny jest wspólny wiarygodny klucz.

Źródło zasady łączenia wierszy: [Dokumentacja PostgreSQL, Joined Tables](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-JOIN). Dane są fikcyjne, bez zastosowania klinicznego.
