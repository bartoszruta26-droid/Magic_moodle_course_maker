# Moduł 107. Czy „Otwórz ćwiczenie” to także nazwa przycisku?

**Cel:** sprawdzić, czy nazwa dostępna przycisku zawiera napis, który widzi uczestnik, i poprawić prosty przykład projektu kursu. Do zadania wystarczą szkic i tabela, bez instalowania oprogramowania.

## Teoria

Osoba używająca sterowania głosem często odczytuje napis z ekranu, by wskazać przycisk. Program może rozpoznawać kontrolkę za pomocą jej nazwy dostępnej. Jeśli przycisk ma widoczny tekst, według WCAG 2.2 nazwa powinna zawierać ten tekst. Dobrze, gdy od niego się zaczyna. Sam synonim może być równie trafny znaczeniowo, ale nie jest tym samym ciągiem słów.

## Rozwiązany przykład

Na ekranie widnieje **„Otwórz ćwiczenie”**, a w drzewie dostępności przycisk ma nazwę **„Przejdź do zadania”**. To rozbieżność: treść jest podobna, lecz nazwa nie zawiera widocznej etykiety. Zmień ją na **„Otwórz ćwiczenie”**. Jeśli trzeba odróżnić kilka przycisków, w tym modelu można użyć nazwy **„Otwórz ćwiczenie – rozdział 2”**: uczestnik nadal widzi i może odczytać początek nazwy.

## Ćwiczenie samodzielne

| Przycisk | Tekst widoczny | Nazwa dostępna w szkicu |
|---|---|---|
| A | Pokaż odpowiedź | Rozwiązanie |
| B | Pobierz kartę | Pobierz kartę PDF |
| C | Zakończ próbę | Zakończ |
| D | Powtórz zadanie | Rozdział 2: Powtórz zadanie |

1. Sprawdź każdy wiersz pod kątem tego, czy nazwa zawiera całą etykietę.
2. Popraw A i C. Dla D zaproponuj zmianę ułatwiającą znalezienie kontrolki, choć cały napis już w niej występuje.
3. Napisz, co porównasz w gotowym kursie i czego nie dowiesz się z samego szkicu.

## Odpowiedź i uzasadnienie

1. A i C nie zawierają pełnego napisu. B i D go zawierają.
2. A: „Pokaż odpowiedź”; C: „Zakończ próbę”. D: „Powtórz zadanie – rozdział 2”, aby zacząć od widocznych słów. To zalecana praktyka, a nie dodatkowy warunek w zadaniu.
3. Zestaw widoczny napis z nazwą obliczoną w drzewie dostępności przeglądarki. Oddzielnie, w bezpiecznym przykładzie, sprawdź polecenie głosowe odpowiadające etykiecie. Szkic nie potwierdza rzeczywistej nazwy po wdrożeniu, działania konkretnego narzędzia głosowego ani zgodności całego kursu.

**Źródło:** [W3C WAI, WCAG 2.2, objaśnienie 2.5.3 „Label in Name”](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html).
