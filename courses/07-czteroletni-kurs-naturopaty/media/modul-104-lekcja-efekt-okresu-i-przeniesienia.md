# Moduł 104. Badanie naprzemienne: efekt okresu a efekt przeniesienia

Rok IV · semestr VIII · Metodologia badań naukowych i medycyna oparta na dowodach  
[Wróć do programu kursu](../course.md) · Czas: około 15 minut.

## Cel
W dwóch fikcyjnych porównaniach wskażesz, czy na wynik mogło wpłynąć to, **kiedy** wykonano zadanie, czy to, **co wykonano wcześniej**.

## Teoria
W projekcie naprzemiennym (ang. crossover) ta sama osoba przechodzi przez oba warunki. Jedna grupa zaczyna od A, druga od B. To pozwala porównać warunki w obrębie osób, ale nie gwarantuje niezależności kolejnych prób.

- **Efekt okresu:** drugi pomiar różni się dlatego, że jest drugi, niezależnie od poprzedniego warunku. Przykład: wszyscy poznali już sposób punktowania.
- **Efekt przeniesienia:** pierwszy warunek pozostawia coś, co wpływa na kolejny wynik. Przykład: w warunku A pojawia się wskazówka przydatna później także w B.

Równy podział na kolejności może ograniczyć wpływ wspólnego efektu okresu, ale nie gwarantuje usunięcia efektu przeniesienia.

## Przykład rozwiązany
W symulacji A i B to dwa układy instrukcji do rozpoznawania symboli. W obu kolejnościach uczestnicy uzyskali 6 punktów w pierwszej rundzie i 8 w drugiej. Jeśli porównasz tylko grupę A→B, przypiszesz 2 punkty przewagi B; w grupie B→A tak samo „wygra” A. Wzorzec jest zgodny z efektem okresu. Sam nie dowodzi jego mechanizmu ani równoważności instrukcji.

## Praktyka samodzielna
W nowej partii fikcyjnych danych warunek A pokazuje dodatkową wskazówkę. Warunek B jej nie pokazuje. Wskaźnik to liczba poprawnie odczytanych symboli.

| Kolejność | Runda 1 | Runda 2 |
| --- | --- | --- |
| A→B | A: 7 | B: 9 |
| B→A | B: 6 | A: 7 |

1. Co w tych wynikach jest zgodne z przeniesieniem wskazówki do późniejszego B?
2. Czy tabela dowodzi, że dwa opisy były równoważne albo że B jest ogólnie lepsze?
3. Jak przeprojektujesz fikcyjną demonstrację, jeżeli raz poznanej wskazówki nie da się wiarygodnie „oduczyć”?

## Odpowiedzi z uzasadnieniem

1. **B po A ma 9 punktów, B bez wcześniejszego A ma 6.** A uzyskało po 7 w obu kolejnościach. Zależność od wcześniejszego zadania pasuje do przeniesienia, ale w tak małej tabeli go nie dowodzi.
2. **Nie.** Różnice opisują konkretne kolejności i nie oddzielają wiarygodnie wpływu układu instrukcji od wpływu wcześniejszej ekspozycji.
3. **Użyj dwóch niezależnych grup i przydziel je losowo do A lub B przed rozpoczęciem zadania.** Każda osoba wykona tylko jeden wariant. Przed porównaniem ustal ten sam sposób punktowania i czas pracy. W notatce zapisz, dlaczego zrezygnowano z kolejnych prób u tej samej osoby.

To zadanie z metodologii, nie plan badania klinicznego ani wniosek o skuteczności terapii. Źródła: [Cochrane Handbook, rozdział 23.2.3](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23) i [rozszerzenie CONSORT dla badań naprzemiennych](https://www.bmj.com/content/366/bmj.l4378).
