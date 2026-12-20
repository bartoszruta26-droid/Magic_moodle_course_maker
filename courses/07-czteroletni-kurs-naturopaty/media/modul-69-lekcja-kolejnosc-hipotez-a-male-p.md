# Moduł 69. Małe p nie omija wcześniej ustalonej kolejności hipotez

**Cel:** Zastosujesz procedurę testowania w stałej kolejności i odróżnisz wynik potwierdzający od dodatkowej obserwacji.

Uzupełnienie [modułu 69](../course.md) i [lekcji o dwóch kryteriach sukcesu](modul-69-lekcja-obydwa-a-dowolny-wynik.md). Dane dotyczą fikcyjnych warsztatów, nie oceny skuteczności terapii.

## Teoria

Przy wielu wynikach przyjęcie każdego małego p jako sukcesu zwiększa ryzyko fałszywego wniosku. Jedną z zaplanowanych metod jest **stała kolejność**: przed poznaniem wyników ustala się listę hipotez, np. A → B → C, i próg, np. 0,05. Do następnej hipotezy przechodzi się w analizie potwierdzającej tylko wtedy, gdy poprzednia spełniła warunek p ≤ 0,05. Po pierwszym niespełnieniu warunku procedura się kończy. Późniejsze liczby można pokazać uczciwie jako dodatkowe, nie jako potwierdzenie zgodne z tym planem. Nie układamy kolejności po zobaczeniu p.

## Przykład rozwiązany

Plan A → B → C. A dotyczy wykonania zadania, B powtórzenia go po tygodniu, C użycia go na nowej karcie. Fikcyjne wartości p to odpowiednio **0,03; 0,08; 0,001**. A przechodzi, B nie przechodzi, a **C nie jest potwierdzone tą procedurą**, choć ma najmniejsze p. To nie jest twierdzenie, że C nie może mieć efektu.

## Zrób samodzielnie

Plan w obu kartach jest ten sam: A → B → C, próg 0,05.

| Karta | p dla A | p dla B | p dla C |
| --- | ---: | ---: | ---: |
| X | 0,07 | 0,01 | 0,004 |
| Y | 0,04 | 0,02 | 0,11 |

1. Wskaż, które wyniki są potwierdzone zgodnie z planem i gdzie procedura się zatrzymuje.
2. Czy przestawienie kolejności na C → B → A po odczytaniu karty X uratuje wniosek potwierdzający?
3. Napisz jedno zdanie, które uczciwie przedstawia wartość p dla C z karty X.

## Odpowiedź i uzasadnienie

1. **X:** żaden, stop na A. **Y:** A i B, stop na C.
2. **Nie.** Taka zamiana korzysta już z widocznych wartości i nie jest wcześniej ustaloną procedurą.
3. „Dla C odnotowano p = 0,004, lecz nie jest to wynik potwierdzający, bo procedura zatrzymała się na A”. Nie wnioskujemy z samej liczby o wielkości efektu ani o jego znaczeniu praktycznym.

Źródło: [FDA, Multiple Endpoints in Clinical Trials, opis metody stałej kolejności](https://www.fda.gov/media/162416/download#page=23).
