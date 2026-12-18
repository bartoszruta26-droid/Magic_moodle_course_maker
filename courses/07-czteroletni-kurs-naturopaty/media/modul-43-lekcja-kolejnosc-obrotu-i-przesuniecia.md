# Moduł 43. Kolejność obrotu i przesunięcia

**Cel:** przewidzieć, jak zamiana kolejności dwóch ruchów zmienia położenie znacznika na papierowym modelu. [Moduł 43 w programie](../course.md). To geometria ruchu, nie instrukcja wykonywania ćwiczeń lub rehabilitacji.

## Teoria

Przesunięcie dodaje każdemu punktowi ten sam odcinek w ustalonym kierunku. Obrót o ćwierć obrotu wokół kropki O przenosi punkt na inną stronę tej kropki, ale nie zmienia jego odległości od O. Kiedy przesuniemy znacznik **przed** obrotem, obracamy już jego nowe położenie względem O. Gdy najpierw obrócimy znacznik, przesunięcie pozostaje skierowane względem kartki, nie względem obróconego modelu. [Stanford: składanie przekształceń](https://www.graphics.stanford.edu/courses/cs148-10-fall/lectures/transform.pdf#page=6).

## Przykład rozwiązany

Na papierze w kratkę zaznacz O = (0, 0), oś x w prawo i y w górę. Znacznik startuje w (1, 0). Używamy dwóch działań: obrót o 90° w lewo wokół nieruchomego O oraz przesunięcie o 2 kratki w prawo. Kartka przez cały czas leży nieruchomo.

- **Obrót, potem przesunięcie:** (1, 0) → (0, 1) → **(2, 1)**.
- **Przesunięcie, potem obrót:** (1, 0) → (3, 0) → **(0, 3)**.

Wykonano te same dwa działania, ale otrzymano dwa różne położenia.

## Zadanie samodzielne

Zacznij tym razem w (1, 2). Na tej samej siatce obracaj zawsze o 90° w lewo wokół O. Przesunięcie to 3 kratki w górę, wzdłuż osi kartki.

1. Narysuj stan pośredni i końcowy dla obu kolejności.
2. Druga osoba napisała tylko „obrót i przesunięcie”. Zapisz, jakiej informacji potrzebujesz, aby jej ślad odtworzyć bez zgadywania. Załóż, że obie osoby mają już uzgodniony punkt startowy, punkt O, kąt i odcinek przesunięcia.

## Odpowiedź i uzasadnienie

1. **Obrót, potem przesunięcie:** (1, 2) → (−2, 1) → **(−2, 4)**. **Przesunięcie, potem obrót:** (1, 2) → (1, 5) → **(−5, 1)**. Obrót zamienia (x, y) na (−y, x), a ruch w górę zwiększa tylko y.
2. Potrzebna jest **kolejność wykonania**. Żaden z punktów końcowych nie wynika z samej listy dwóch ruchów.
