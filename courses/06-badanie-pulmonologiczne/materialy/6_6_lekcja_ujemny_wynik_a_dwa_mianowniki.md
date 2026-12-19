# Lekcja 6.6. Ujemny wynik: dwa pytania o tę samą liczbę

**Cel:** Na podstawie fikcyjnej tabeli oddzielisz odsetek wyników ujemnych wśród przypadków stanu od odsetka tego stanu wśród wyników ujemnych.

## Teoria

W tabeli oceny testu liczba fałszywie ujemnych wyników może być licznikiem dwóch różnych ułamków. Pytanie „Jaki odsetek osób z potwierdzonym stanem miał wynik ujemny?” wymaga podzielenia przez **wszystkich z potwierdzonym stanem**. To uzupełnienie czułości do 100% przy kompletnych danych. Pytanie „Jaki odsetek osób z wynikiem ujemnym jednak miał potwierdzony stan?” wymaga podzielenia przez **wszystkich z ujemnym wynikiem**. To inne pytanie, zależne również od składu badanej grupy. Żaden odsetek z fikcyjnego zbioru nie rozstrzyga o konkretnej osobie.

## Przykład rozwiązany

Spośród 20 kartek oznaczonych niezależnie jako „stan obecny” test był ujemny na 2. W zbiorze było łącznie 50 ujemnych kartek, a ich stan sprawdzono niezależnie. Pierwsze pytanie daje **2/20 = 10%**. Drugie **2/50 = 4%**. Oba wyniki wykorzystują te same dwie kartki, ale odpowiadają o różnych grupach.

## Ćwiczenie samodzielne

W każdym zestawie stan sprawdzono niezależnie na wszystkich kartach. To abstrakcyjne liczby, nie wyniki osoby ani jednego rzeczywistego testu.

| Zestaw | Stan obecny, test dodatni | Stan obecny, test ujemny | Stan nieobecny, test dodatni | Stan nieobecny, test ujemny |
|---|---:|---:|---:|---:|
| A | 16 | 4 | 12 | 68 |
| B | 8 | 2 | 14 | 76 |

1. Dla A i B oblicz odsetek ujemnych wyników wśród kartek z potwierdzonym stanem.
2. Dla A i B oblicz odsetek stanu obecnego wśród kartek z wynikiem ujemnym. Zaokrąglij do jednego miejsca po przecinku.
3. Na osobnej karcie zapisano tylko „test ujemny”; brak niezależnej oceny odniesienia. Czy wolno uznać ją za wynik prawdziwie ujemny albo fałszywie ujemny?

## Odpowiedź i uzasadnienie

1. A: **4/20 = 20%**; B: **2/10 = 20%**. Mianowniki obejmują tylko kartki z potwierdzonym stanem.
2. A: **4/72 ≈ 5,6%**; B: **2/78 ≈ 2,6%**. Tym razem sumujemy obie części kolumny ujemnych, nie tylko osoby z potwierdzonym stanem.
3. Nie. Można zapisać „ujemny wynik testu, brak wyniku odniesienia”. Nie mamy informacji potrzebnej do zaklasyfikowania kartki do jednej z dwóch kategorii. To ćwiczenie o mianownikach, nie instrukcja wykluczania zatorowości.

[Program kursu](../course.md) · [FDA: raportowanie wyników oceny testów diagnostycznych, §7.1](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda).
