# 12.7. Godzina lokalna a kolejność zapisów

**Cel:** uporządkować fikcyjne zdarzenia z dziennika zdalnego monitorowania, nie myląc godziny lokalnej z chwilą zdarzenia ani chwili pomiaru z chwilą odbioru. [Moduł 12.7 w programie](../course.md) · [Lekcja o starym odczycie i aktualnej relacji](12_7_lekcja_stary_odczyt_i_aktualna_relacja.md). Nie interpretujemy wartości klinicznych.

## Teoria

Urządzenie i serwer mogą zapisać tę samą chwilę różnymi godzinami. Na końcu pełnego znacznika czasu `+01:00` oznacza, że lokalny zegar jest o godzinę przed UTC, a `Z` oznacza UTC. Aby przeliczyć na UTC, odejmij przesunięcie od godziny lokalnej i w razie potrzeby zmień datę. Jeżeli przesunięcia i wiarygodnej strefy brak, zachowaj oryginalny wpis; nie przyjmuj, że podana godzina to UTC. Osobno notuj, czy znacznik opisuje pomiar, odbiór czy inny etap. [IETF, RFC 3339 §4.2](https://datatracker.ietf.org/doc/html/rfc3339#section-4.2).

## Rozwiązany przykład

Karta K opisuje pomiar zapisany jako `2026-03-05T00:10:00+01:00`. Serwer odnotował odbiór o `2026-03-04T23:12:00Z`. Pomiar po przeliczeniu to **4 marca, 23:10 UTC**, a odbiór nastąpił **2 minuty później** według tych zapisów. Odwrócenie porządku na podstawie samych dat lokalnych dałoby błędny wniosek.

## Zadanie samodzielne

Przyjmij, że zegary kart A i B są zsynchronizowane. Dla C żaden zapis nie ustala strefy.

| Karta | Czego dotyczy | Znacznik |
|---|---|---|
| A | pomiar | `2026-03-05T08:05:00+02:00` |
| B | odbiór zapisu A | `2026-03-05T07:10:00+01:00` |
| C | inny pomiar | „5 marca 08:02”, bez strefy |

1. Przelicz A i B na UTC, podaj kolejność i różnicę w minutach.
2. Czy można wstawić C między A i B? Wyjaśnij.
3. Napisz zwięzłą notatkę do przekazania dalej: oddziel potwierdzone godziny od nieustalonego czasu C.

## Odpowiedź i uzasadnienie

1. **A: 06:05 UTC; B: 06:10 UTC, oba 5 marca.** Odbiór jest o 5 minut późniejszy, choć zapis lokalny B wygląda na wcześniejszy.
2. **Nie ma podstaw.** Sam zapis 08:02 bez strefy nie określa chwili UTC. Nie uzupełniamy jej przez porównanie godzin z innych urządzeń.
3. „5 marca, pomiar A o 06:05 UTC, odbiór B o 06:10 UTC. Dla C odnotowano 08:02 bez strefy; kolejność nieustalona”. Różnica pomiar–odbiór nie mierzy czasu reakcji osoby sprawującej opiekę.
