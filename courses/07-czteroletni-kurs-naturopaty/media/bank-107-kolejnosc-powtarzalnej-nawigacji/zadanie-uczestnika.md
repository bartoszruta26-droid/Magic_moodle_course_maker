# Moduł 107. Czy menu zachowuje względną kolejność?

**Cel:** sprawdzić, czy powtarzalna nawigacja kursu zachowuje kolejność na różnych stronach, i zaproponować poprawkę bez usuwania odsyłaczy lokalnych.

## Teoria

WCAG 2.2, kryterium 3.2.3, wymaga, by mechanizmy nawigacyjne powtarzające się na stronach tego samego zestawu występowały w tej samej kolejności względem siebie, chyba że zmianę zainicjował użytkownik. Dodanie odsyłacza lokalnego nie musi zaburzać kolejności wspólnych pozycji.

## Przykład rozwiązany

W całym kursie powtarza się kolejność **Spis → Słownik → Pomoc**. Na stronie ćwiczenia pojawia się **Spis → Materiał ćwiczenia → Słownik → Pomoc**. Po usunięciu z porównania jednej lokalnej pozycji wspólne mechanizmy nadal mają tę samą kolejność. Gdyby kurs sam zamienił miejscami Słownik i Pomoc, kolejność wspólnych pozycji byłaby inna.

## Zadanie (8 punktów)

Punktem odniesienia jest strona startowa z nawigacją **Wprowadzenie → Zadania → Kontakt**. Na pozostałych stronach:

| Wariant | Kolejność | Skąd zmiana? |
|---|---|---|
| A | Wprowadzenie → Arkusz tej lekcji → Zadania → Kontakt | Lokalny poddział, dodany przez autora |
| B | Zadania → Wprowadzenie → Kontakt | Kurs sam przestawia wspólne pozycje |
| C | Kontakt → Wprowadzenie → Zadania | Uczestnik sam wybrał kolejność w ustawieniach |

1. Oceń każdy przypadek pod kątem jednego kryterium: czy jest zgodny z regułą względnej kolejności lub jej wyjątkiem? **(3 pkt)**
2. Zapisz poprawioną kolejność dla B i wyjaśnij, dlaczego w A nie trzeba usuwać odsyłacza „Arkusz tej lekcji”. **(3 pkt)**
3. Wyjaśnij różnicę między B i C: dlaczego zmiana w jednym przypadku nie jest równoważna zmianie w drugim? **(2 pkt)**

Źródło: W3C WAI, [WCAG 2.2, 3.2.3: spójna nawigacja](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation.html).
