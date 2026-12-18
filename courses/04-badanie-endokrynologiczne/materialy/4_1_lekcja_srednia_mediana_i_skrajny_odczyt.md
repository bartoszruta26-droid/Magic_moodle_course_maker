# 4.1. Średnia i mediana przy jednym skrajnym odczycie

**Cel:** obliczyć dwie miary środka i odróżnić wpływ skrajnej liczby na opis serii od decyzji o jej odrzuceniu. Uzupełnienie [wprowadzenia do diagnostyki laboratoryjnej](../4_1_wprowadzenie_do_diagnostyki_laboratoryjnej.md). Wszystkie wartości pochodzą z fikcyjnego wskaźnika.

## Teoria

Średnia uwzględnia wielkość każdego odczytu. Mediana w nieparzystej serii to liczba stojąca pośrodku po uporządkowaniu. Duży odczyt na końcu listy może zmienić średnią bez zmiany mediany. Mediana pomaga opisać typowy środek takiej serii, ale jej stabilność nie dowodzi, że skrajny odczyt jest poprawny ani że jest błędem. Zachowujemy oryginalny zapis i oddzielamy opis od ustalenia przyczyny.

## Rozwiązany przykład

W serii 9, 10, 10, 11, 40 średnia wynosi **16**, a mediana **10**. Gdyby piąty odczyt wynosił 10 zamiast 40, średnia wyniosłaby **10**, a mediana nadal **10**. To porównanie pokazuje wrażliwość średniej; nie daje podstaw do podmiany 40 w rzeczywiście zanotowanej serii.

## Ćwiczenie samodzielne

- A: 19, 20, 20, 21, 20.
- B: 19, 20, 20, 21, 50.

1. Uporządkuj serie i policz ich średnie oraz mediany.
2. Zapisz jedno zdanie, które wskazuje, co zmieniło się po zamianie ostatniego odczytu z 20 na 50.
3. Oceń zdanie: „Mediana jest taka sama, więc 50 należy odrzucić”. Zaproponuj neutralny zapis do arkusza kontroli.

## Odpowiedź i uzasadnienie

1. A: 19, 20, 20, 20, 21; suma 100, średnia **20**, mediana **20**. B: 19, 20, 20, 21, 50; suma 130, średnia **26**, mediana **20**.
2. Średnia wzrosła o 6 jednostek, a środkowa liczba uporządkowanej listy się nie zmieniła.
3. Nie. Przykład zapisu: „50 różni się od pozostałych odczytów i wpływa na średnią. Zachowano oryginał; przyczyny różnicy nie ustalono”. Ewentualna weryfikacja przebiega według ustalonych reguł jakości, nie przez usunięcie liczby na podstawie mediany.

**Źródło:** [NIST/SEMATECH e-Handbook: Measures of Location](https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm). Materiał ćwiczy opis serii, nie interpretację wyniku konkretnej osoby.
