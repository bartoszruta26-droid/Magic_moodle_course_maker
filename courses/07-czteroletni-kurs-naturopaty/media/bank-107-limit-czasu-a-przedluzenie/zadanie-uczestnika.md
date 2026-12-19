# Zadanie oceniane: Kiedy można wydłużyć czas na kartę?

Moduł 107 · Pedagogika medyczna i edukacja zdrowotna · 8 pkt · ok. 15 minut  
[Wróć do programu](../../course.md)

## Cel i teoria

Z projektu próbnej karty rozpoznasz, czy uczestnik może wyłączyć, zwiększyć lub przedłużyć ustawiony przez stronę limit. To zadanie mierzy zrozumienie tekstu, nie szybkość; żaden wyjątek od WCAG 2.2, kryterium 2.2.1, nie ma tutaj zastosowania. Wszystkie opisane elementy sterujące działają klawiaturą.

W tym zadaniu wystarczy jedna z trzech dróg: wyłączenie limitu **przed** jego rozpoczęciem; ustawienie przed rozpoczęciem czasu w zakresie sięgającym przynajmniej **10-krotności** domyślnego limitu; albo ostrzeżenie z przynajmniej **20 sekundami** na prostą czynność przedłużenia i możliwość powtórzenia tej czynności **co najmniej 10 razy**. Nie myl czasu na podjęcie działania z liczbą sekund dodanych po kliknięciu.

## Przykład rozwiązany

Limit domyślny wynosi 90 s. Przed startem można wybrać od 90 s do 15 min. 15 min to 900 s, czyli dokładnie 10 × 90 s: ta droga spełnia opisany próg. Ostrzeżenie nie jest tu potrzebne do zaliczenia tej konkretnej drogi. Sam napis „zostało mało czasu” bez zmiany czasu niczego nie spełnia.

## Wykonaj samodzielnie

Wszystkie projekty mają limit domyślny 2 min i wyłącznie funkcje wymienione poniżej.

| Wersja | Zachowanie |
|---|---|
| A | Przed startem użytkownik może wyłączyć limit. |
| B | Przed startem można ustawić od 2 do 19 min. |
| C | Ostrzeżenie jest 20 s przed końcem; jedno kliknięcie dodaje minutę, ale tylko dziewięć razy. |
| D | Ostrzeżenie jest 19 s przed końcem; jedno kliknięcie dodaje dwie minuty i jest dostępne co najmniej dziesięć razy. |

1. Dla każdej wersji wskaż, czy daje udokumentowaną drogę spełnienia kryterium w tej sytuacji. Podaj powód. **4 pkt**
2. Popraw B bez usuwania licznika. Podaj najmniejszą wystarczającą wartość maksymalną i rachunek. **2 pkt**
3. Popraw osobno C i D, zmieniając tylko jeden parametr w każdej wersji. Napisz, który. **2 pkt**

Oceniane są warunki opisane w fikcyjnych projektach, a nie dostępność całego kursu. Źródło: [W3C, WCAG 2.2, objaśnienie 2.2.1: Timing Adjustable](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html).
