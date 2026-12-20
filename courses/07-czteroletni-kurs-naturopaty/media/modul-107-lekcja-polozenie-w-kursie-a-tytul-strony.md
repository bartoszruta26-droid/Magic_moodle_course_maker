# Moduł 107. Tytuł strony to nie zawsze informacja, gdzie jesteś w kursie

**Cel:** Na podstawie trzech makiet odróżnisz nazwę bieżącej strony od informacji o jej miejscu w strukturze kursu i zaproponujesz poprawkę.

Uzupełnienie [modułu 107](../course.md). To ćwiczenie projektowe na fikcyjnych materiałach, bez zmian w Moodle.

## Teoria

Osoba może wejść prosto do lekcji z zakładki, wiadomości albo wyszukiwarki. Nagłówek „Arkusz ćwiczeń” nazywa stronę, ale sam nie mówi, do jakiej części kursu należy. Kryterium **WCAG 2.2, 2.4.8 Położenie (poziom AAA)** dotyczy informacji o miejscu użytkownika w zestawie stron. Jednym ze sposobów jest ścieżka nawigacyjna: od kursu przez moduł do bieżącej strony. Nie jest to jedyny sposób. Tę samą funkcję może spełnić nawigacja pokazująca, która pozycja jest bieżąca, jeśli daje wystarczający kontekst.

Jeśli bieżącą pozycję wskazujesz w interfejsie, nie opieraj oznaczenia wyłącznie na kolorze. Tekst „bieżąca strona” lub semantyczne oznaczenie bieżącej pozycji może przekazać tę informację również bez widzenia koloru.

## Przykład rozwiązany

Po wejściu z zakładki widzisz jedynie „Arkusz ćwiczeń” i przyciski „Wstecz” oraz „Dalej”. Możesz przejść na sąsiednią stronę, ale nadal nie wiesz, do której części kursu należy arkusz. Na poprawionej makiecie nad nagłówkiem widnieje: **Kurs → Moduł 107: Materiały edukacyjne → Arkusz ćwiczeń (bieżąca strona)**. Po wejściu z zakładki wiadomo, gdzie jesteś, bez klikania wstecz.

## Zrób samodzielnie

Przyjmij, że wszystkie makiety mają nagłówek „Przykład 2”:

| Makieta | Co jest widoczne po otwarciu linku |
| --- | --- |
| A | Tylko nagłówek i przyciski „Wstecz” oraz „Dalej”. |
| B | Nawigacja kursu z nazwą „Moduł 107”, pod którą pozycja „Przykład 2” ma etykietę „bieżąca strona”. |
| C | Menu „Moduł 106 / Moduł 107”; tylko kolor wskazuje bieżący moduł. |

1. Która makieta od razu daje kontekst także osobie, która nie odróżnia koloru zaznaczenia?
2. Dopisz po jednym elemencie dla A i C. Sprawdź propozycję, czytając sam tekst bez odniesień do kolorów.
3. Czy pozytywny wynik tego ćwiczenia wystarcza do ogłoszenia zgodności całego kursu z WCAG?

## Odpowiedź i uzasadnienie

1. **B.** Wskazuje moduł i bieżącą lekcję tekstem, więc nie wymaga wcześniejszego przechodzenia przez kurs ani rozpoznania koloru.
2. **A:** dodaj ścieżkę „Kurs → Moduł 107 → Przykład 2 (bieżąca strona)”. **C:** nazwij tekstem aktywny moduł, np. „Moduł 107 (bieżący moduł)”, i zachowaj nagłówek „Przykład 2”. W obu przypadkach da się ustalić miejsce bez wykonania dodatkowego kroku.
3. **Nie.** Przećwiczono jedno kryterium na prostych makietach, bez pomiaru rzeczywistej strony ani badania pozostałych kryteriów.

Źródło: [W3C WAI, objaśnienie WCAG 2.2, 2.4.8 Location](https://www.w3.org/WAI/WCAG22/Understanding/location.html).
