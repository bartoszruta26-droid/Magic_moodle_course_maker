# 3.2. Częstość oddechów: przeliczenie krótkiego okna a obserwacja całej minuty

**Cel:** sprawdzić, co wynika z zarejestrowanego okresu obserwacji, a czego nie można dopowiedzieć. Dane są fikcyjne. Każda kolumna obejmuje kolejne 15 sekund; liczby oznaczają liczbę oddechów w tych przedziałach.

| Karta | 0–15 s | 15–30 s | 30–45 s | 45–60 s |
| --- | ---: | ---: | ---: | ---: |
| A | 3 | 3 | 7 | 7 |
| B | 5 | 5 | 5 | 5 |
| C | 3 | 3 | brak | brak |

## Zadanie

Porównaj przeliczenie pierwszych 30 sekund na minutę z liczbą z pełnych 60 sekund. W C zapisz, które informacje pochodzą z obserwacji, a które byłyby założeniem. Czy z identycznej sumy A i B można wnioskować, że przebieg w czasie był taki sam?

## Klucz

- **A:** 6 oddechów w 30 sekund daje przeliczenie 12/min; w rzeczywiście obserwowanej minucie naliczono 20 oddechów. Krótszy fragment nie odtworzył pełnego pomiaru.
- **B:** 10 oddechów w 30 sekund przeliczono na 20/min. Pełne okno w tym przykładzie także dało 20 oddechów. Zgodność nie jest gwarancją, że metoda krótsza zadziała tak samo gdzie indziej.
- **C:** Obserwacja daje 6 oddechów w 30 sekund. Przeliczenie 12/min zakłada utrzymanie tempa; pełna minuta nie została zarejestrowana. Nie wpisuj brakujących przedziałów jako zera ani nie przedstawiaj przeliczenia jako pełnego pomiaru.

A i B mają tę samą minutową sumę, ale inny rozkład liczby oddechów w kolejnych przedziałach. Z samych sum nie można też odtworzyć regularności pojedynczych oddechów. W zapisie rozdziel czas obserwacji, liczbę, metodę i ograniczenie. W sytuacji nagłej nie odkładaj uruchomienia właściwej pomocy po to, by uzupełnić ćwiczenie.

**Źródło:** [Badanie obserwacyjne porównujące 15 i 30 sekund z pełną minutą](https://pubmed.ncbi.nlm.nih.gov/30888422/). Powyższe liczby są wymyślone; nie są progami klinicznymi.
