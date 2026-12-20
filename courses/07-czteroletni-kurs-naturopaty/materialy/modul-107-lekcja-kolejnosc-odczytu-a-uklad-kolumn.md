# Moduł 107. Dwie kolumny mogą wyglądać dobrze i czytać się źle

**Cel:** sprawdzić, czy kolejność tekstu dostępna w kodzie zachowuje sens instrukcji niezależnie od widocznego układu kolumn.

## Teoria

WCAG 2.2, kryterium 1.3.2 (poziom A), wymaga, aby dało się programowo ustalić poprawną kolejność czytania, gdy jej zmiana wpływa na sens. Nie zawsze istnieje tylko jedna dopuszczalna kolejność: dwa niezależne artykuły można przeczytać w dowolnej kolejności, pod warunkiem że nie przeplata się ich zdań w sposób zmieniający znaczenie. Z kolei dwa kroki zależne od siebie trzeba przedstawić we właściwej kolejności.

Sprawdzenie samego klawisza Tab nie wystarczy. Tab zwykle porusza się po elementach interaktywnych, a nagłówki i akapity mogą nie otrzymywać fokusu. Tu interesuje nas odczyt całej treści, nie tylko kolejność przycisków.

## Rozwiązany przykład

W projekcie końcowym lewa kolumna ma nagłówek „Wersja papierowa” i dwa kroki: „Zapisz datę”, „Dodaj numer strony”. Prawa kolumna ma nagłówek „Wersja elektroniczna” oraz „Utwórz plik”, „Dodaj nazwę projektu”. W kolejności dostępnej poza układem graficznym wychodzi: „Wersja papierowa, Wersja elektroniczna, Zapisz datę, Utwórz plik, Dodaj numer strony, Dodaj nazwę projektu”. Słuchacz nie otrzymuje jednoznacznego przypisania kroków do nagłówków. Poprawka: w strukturze materiału umieść kompletną sekcję papierową i kompletną sekcję elektroniczną, a dopiero później wyświetl je w dwóch kolumnach. Odwrotna kolejność całych niezależnych sekcji też może zachować sens.

## Zadanie

Porównaj trzy opisy odczytu fikcyjnego materiału.

1. **A:** najpierw cała sekcja „Słownik”, potem cała sekcja „Literatura”. Na ekranie literatura jest po lewej. Obie sekcje są niezależne.
2. **B:** dla procedury zapisania wersji kod podaje najpierw „Wyślij kopię z nadanym numerem”, potem „Nadaj kopii numer”. Układ graficzny pokazuje kroki w odwrotnej, poprawnej kolejności.
3. **C:** jedyny przycisk „Wróć” otrzymuje fokus w prawidłowym miejscu. Pod nim dwa nagłówki i ich instrukcje są jednak odczytywane naprzemiennie, a z kontekstu zdań nie można rozpoznać, do której procedury należą.

Wskaż, które opisy wskazują problem z 1.3.2. Dla B zaproponuj właściwą kolejność i wskaż, dlaczego Tab nie rozstrzyga C.

## Odpowiedź i uzasadnienie

A nie wskazuje problemu: obie całe, niezależne sekcje zachowują sens. B wskazuje problem: najpierw nadaj numer, potem wyślij kopię z tym numerem; poprawna kolejność musi wynikać ze struktury, nie wyłącznie z wyglądu. C też wskazuje problem: poprawny fokus przycisku nie rozwiązuje przeplatania tekstu, który nie musi otrzymywać fokusu. Przy przeglądzie projektu przeczytaj linearne przedstawienie treści i osobno sprawdź nawigację klawiaturą.

Źródło: [W3C: WCAG 2.2, 1.3.2 Meaningful Sequence](https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html). Ćwiczenie ocenia trzy fikcyjne opisy, nie zgodność całego serwisu.
