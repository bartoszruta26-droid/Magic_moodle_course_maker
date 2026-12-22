# Semestry V–VI · Moduł 69: mediana grup to nie mediana wspólna

**Cel:** sprawdzisz, czy z median i liczebności kilku małych grup można odtworzyć medianę wszystkich pomiarów. Liczby opisują czas wykonywania fikcyjnego zadania organizacyjnego, nie działanie terapii.

## Teoria

Mediana to środkowa wartość po uporządkowaniu danych (dla parzystej liczby wyników bierze się średnią dwóch środkowych). Jeśli uporządkujesz mediany grup, każda grupa dostarczy jedną liczbę. Jeśli uporządkujesz wszystkie osobne wyniki, każda obserwacja dostarczy jedną liczbę. To dwa różne zestawy. Nawet przy równych liczebnościach same mediany grup mogą nie wystarczyć do odtworzenia mediany wspólnej.

## Przykład rozwiązany

A: 0, 1, 100; B: 2, 3, 101; C: 4, 5, 102. Mediany grup to 1, 3 i 5, więc mediana tych trzech liczb to 3. Wszystkie dziewięć wyników to 0, 1, 2, 3, **4**, 5, 100, 101, 102. Mediana wspólna to piąty wynik, czyli 4. Uśrednienie median grup również dałoby tu 3, ale nie odtworzyłoby mediany wspólnej.

## Ćwiczenie samodzielne

Zmień A na 0, 1, 1, nie zmieniając B ani C. Zapisz liczebność i medianę każdej grupy, a potem nową medianę wszystkich wyników. Czy dwa raporty pokazujące tylko mediany grup i ich liczebności pozwoliłyby wykryć tę zmianę mediany wspólnej?

## Odpowiedź i uzasadnienie

Każda grupa nadal ma po trzy wyniki, a mediany pozostają 1, 3 i 5. Dane po połączeniu to 0, 1, 1, 2, **3**, 4, 5, 101, 102, więc piąty wynik to teraz 3. Oba zestawy podsumowań grupowych wyglądałyby identycznie, choć mediana wspólna zmieniła się z 4 na 3. Jeśli raport nie daje danych ani zgodnego podsumowania rozkładu pozwalającego na takie odtworzenie, nie podawaj mediany wspólnej jako ustalonej. Mediana median może być osobną miarą, jeśli jasno ją tak nazwiesz.

Źródło definicji mediany: [NIST/SEMATECH, Measures of Location](https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm).
