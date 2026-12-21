# Moduł 107. Nie każ wpisywać tego samego drugi raz

**Cel:** rozpoznasz zbędne powtórzenie pola w wieloetapowym formularzu i zaproponujesz sposób ponownego użycia danych.

## Teoria

WCAG 2.2, kryterium 3.3.7 (A), dotyczy informacji już podanych przez uczestnika lub pokazanych mu w tym samym procesie. Jeżeli są potrzebne ponownie, formularz może je uzupełnić lub udostępnić do wyboru. Nie trzeba zmuszać do ponownego przepisywania. Są wyjątki, np. gdy wcześniejsza informacja utraciła ważność, ponowne wpisanie jest konieczne lub służy bezpieczeństwu. To nie jest nakaz przechowywania danych po zakończeniu procesu lub pomiędzy sesjami.

## Rozwiązany przykład

W wieloetapowym przesłaniu fikcyjnego projektu uczestnik podaje nazwę ćwiczenia. Przed wysłaniem widzi tę samą nazwę w podsumowaniu i może ją poprawić. Nie musi ponownie przepisywać nazwy w drugim polu, aby przejść dalej. Wskazanie w podsumowaniu „Użyj nazwy z pierwszego kroku” byłoby też rozwiązaniem, jeśli da się ją wybrać bez przepisywania.

## Zadanie

Krok 1 formularza zapisuje roboczą nazwę projektu i aktualny tryb ćwiczenia „indywidualny” lub „grupowy”. Krok 3 wymaga wpisania nazwy drugi raz oraz osobnego wyboru trybu. Pomiędzy krokami pojawia się możliwość zmiany trybu w ustawieniach formularza. Zmień projekt kroku 3 tak, aby nie powtarzać poprawnych danych. Jak zachowasz się, jeśli wcześniej wskazany tryb nie jest już dostępny?

## Odpowiedź i uzasadnienie

Pokaż aktualną nazwę i aktualny tryb z poprzednich kroków, z możliwością ich zmiany. Jeśli wcześniejszy tryb stał się niedostępny, opisz powód i pozwól wybrać aktualny tryb, zachowując poprawną nazwę. Nie resetuj poprawnej informacji przy błędzie innego pola. Próbę odbioru przeprowadź na fikcyjnych danych: sprawdź zachowanie niezmienionych wartości, a potem zmianę i utratę ważności trybu.

Źródło: [W3C, WCAG 2.2: 3.3.7 Redundant Entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html).
