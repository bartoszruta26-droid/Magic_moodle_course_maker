# Moduł 107. Dwie drogi do strony a krok procesu

**Cel:** sprawdzisz, czy uczestnik może znaleźć zwykłą stronę kursu na dwa sposoby i odróżnisz ją od kroku w procesie. Pracujemy na fikcyjnym kursie, bez testowania prawdziwej platformy.

## Teoria

WCAG 2.2, kryterium 2.4.5 (AA), wymaga więcej niż jednego sposobu odnalezienia strony w zbiorze stron. Wyjątkiem jest strona będąca wynikiem procesu lub jednym z jego kroków. Przykładowe różne sposoby to nawigacja po spisie treści i wyszukiwanie po tytule. Powtórzenie przycisku w tym samym menu nie wykazuje drugiej metody znajdowania treści.

Wyjątek nie obejmuje każdej strony nazwanej „krok”. Pytamy, czy strona istnieje samodzielnie w zestawie, czy jest etapem rzeczywistej czynności lub wynikiem wcześniejszych działań. Wyjątek od 2.4.5 nie znosi innych wymagań dostępności.

## Rozwiązany przykład

„Jak czytać tabelę?” to stała lekcja. Uczestnik znajduje ją w spisie i po wpisaniu tytułu w wyszukiwarkę. Obie drogi prowadzą do tej samej strony. „Potwierdzenie oddania pracy” pojawia się po wysłaniu pracy i jest wynikiem procesu. Kryterium 2.4.5 nie wymaga osobnego sposobu wyszukania tej strony. Sama wysyłka ani potwierdzenie nie zostały przez to ocenione pod kątem innych kryteriów.

## Zadanie

W fikcyjnym kursie znajdziesz trzy widoki:

1. „Krok 3: Jak opisać źródło” jest publiczną lekcją dostępną niezależnie od poprzednich. Spis prowadzi do lekcji, ale wyszukiwarka znajduje tylko tytuł całego modułu.
2. „Sprawdź dane przed oddaniem” pojawia się po uzupełnieniu zgłoszenia i jest częścią jego przesyłania.
3. „Słownik” jest zwykłą stroną, do której prowadzą linki z nawigacji głównej i z pełnego indeksu pojęć. Obie próby kończą się na tym samym adresie.

Dla każdego widoku podaj, czy przedstawione informacje wykazują dwie metody odnalezienia strony, jedną metodę, czy wyjątek. Dla pierwszego widoku zaproponuj poprawkę i sposób jej sprawdzenia.

## Odpowiedź i uzasadnienie

1. **Wykazano jedną metodę.** Sama nazwa „Krok 3” nie czyni z lekcji etapu procesu. Można włączyć konkretną lekcję do wyników wyszukiwania. W próbie wpisz jej tytuł, otwórz wynik i porównaj stronę z tą, którą otwierasz ze spisu. Sam wynik dotyczący modułu nie potwierdza drugiej drogi do lekcji, jeśli jedyny dalszy odsyłacz to ten sam spis.
2. **Wyjątek.** Widok jest jednym z etapów przesłania zgłoszenia.
3. **Dwie metody.** Nawigacja główna i indeks pozwalają odnaleźć tę samą stronę. To nie jest pełny audyt dostępności kursu.

Źródło: [W3C WAI, WCAG 2.2: Understanding Success Criterion 2.4.5 Multiple Ways](https://www.w3.org/WAI/WCAG22/Understanding/multiple-ways.html).
