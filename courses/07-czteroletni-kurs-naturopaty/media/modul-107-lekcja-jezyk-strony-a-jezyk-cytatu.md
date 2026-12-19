# Moduł 107. Język strony a język przytoczonego zdania

**Cel:** oznaczysz zmianę języka w polskim materiale szkoleniowym bez zmiany języka całej lekcji.

## Teoria

Technologia asystująca nie musi trafnie rozpoznać języka z samego tekstu. W HTML atrybut `lang` na elemencie `html` określa język strony, a atrybut na krótszym fragmencie określa język właśnie tego fragmentu. Jeżeli polska lekcja zawiera pełne angielskie zdanie, oznaczenie pomaga czytnikowi dobrać reguły wymowy, o ile odpowiednia obsługa jest dostępna. Kursywa zmienia wygląd, ale sama nie przekazuje informacji o języku. W3C wskazuje wyjątki między innymi dla nazw własnych i terminów technicznych.

## Rozwiązany przykład

W polskim poradniku wyświetlamy angielską instrukcję jako przykład, a zaraz po niej polskie objaśnienie:

```html
<html lang="pl">
<body>
  <p>Przykład komunikatu: <span lang="en">Check the date on the form.</span>
  Sprawdź datę na formularzu.</p>
</body>
</html>
```

Tylko cytowane zdanie ma język angielski. Etykieta i polskie objaśnienie nadal dziedziczą język polski. W edytorze treści nie wklejaj elementów `html` i `body`: przykład pokazuje kontekst całej strony, a w treści lekcji potrzebne jest tylko oznaczenie fragmentu.

## Ćwiczenie samodzielne

Popraw fragment polskiej lekcji: „Przykład z Moodle: *Save your work before you close the page.* Zapisz pracę przed zamknięciem strony”.

1. Wskaż dokładny zakres oznaczenia języka angielskiego i zapisz poprawiony akapit w HTML.
2. Czy trzeba oznaczyć samą nazwę „Moodle” jako angielskie zdanie?
3. Po wklejeniu zapisz treść. Jak sprawdzisz osobno, czy oznaczenie zostało zachowane i czy działa w używanej technologii asystującej?

## Odpowiedź i uzasadnienie

```html
<p>Przykład z Moodle: <span lang="en">Save your work before you close the page.</span>
Zapisz pracę przed zamknięciem strony.</p>
```

1. Oznaczenie obejmuje tylko przytoczone zdanie. Nie zmieniamy języka strony i nie obejmujemy nim tłumaczenia.
2. Nie trzeba; to nazwa własna użyta w polskim zdaniu, nie osobny angielski fragment.
3. Po ponownym otwarciu sprawdź wyrenderowany HTML: atrybut powinien pozostać przy cytacie, a reszta strony nadal mieć język polski. Odsłuch z czytnikiem obsługującym oba języki jest drugim testem. Sam odsłuch albo sam poprawny zapis nie potwierdza działania u wszystkich odbiorców.

Źródło: [W3C WAI, Understanding WCAG 3.1.2: Language of Parts](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html).
