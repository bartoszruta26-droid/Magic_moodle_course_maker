# Moduł 5.1 — Zaokrąglenie odczytu i błąd zegara to osobne warunki

**Fikcyjna karta dokumentacji.** Dziennik A na poprawnym zegarze pokazuje **08:11 UTC** po zaokrągleniu do minuty. Dziennik B pokazuje **08:10:00 UTC**, ale na własnym zegarze i po zaokrągleniu do najbliższych 30 s. Oba zaokrąglenia stosują połowę w górę, a odczyty źródłowe są w całych sekundach. Sprawdzamy, czy zapisy mogą dotyczyć tego samego technicznego wpisu.

## Zadanie

Najpierw odtwórz przedziały odczytów, potem przenieś przedział B na skalę A. Rozpatrz osobno trzy ustalenia o zegarze B.

## Klucz

Na A etykieta dopuszcza **08:10:30–08:11:29**. Na własnym zegarze B etykieta dopuszcza **08:09:45–08:10:14**.

| Ustalenie o zegarze B | Przedział B na skali A | Część wspólna |
|---|---|---|
| Zegar poprawny | 08:09:45–08:10:14 | Brak. |
| Zegar opóźnia się o 15–25 s | 08:10:00–08:10:39 | 08:10:30–08:10:39. |
| Zegar wyprzedza o 15–25 s | 08:09:20–08:09:59 | Brak. |

**Pytanie kontrolne:** Czy drugi wiersz ustala poprawkę dokładnie na 25 s? **Nie.** Przykład zgodności z inną wartością: B rzeczywiście wskazał 08:10:13, a doliczenie 17 s daje 08:10:30. Zgodność zakresów nie potwierdza, że czasy dotyczą tego samego wpisu; wykazuje tylko, że założenia go nie wykluczają.

Zobacz też: [Dwa zaokrąglone rejestry i jeden możliwy czas](5_1_dwa_zaokraglone_rejestry_a_wspolny_czas.md).
