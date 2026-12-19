# Moduł 107. Mała ikona a obszar do kliknięcia

**Cel:** rozróżnić rozmiar znaku na ekranie, rozmiar klikalnej kontrolki i odstęp od sąsiadów. **8 pkt.** Wszystkie wymiary dotyczą modelu w pikselach CSS, a wszystkie cele są samodzielnymi przyciskami, nie odnośnikami w zdaniu.

## Teoria

WCAG 2.2, kryterium 2.5.8, dotyczy obszaru aktywowanego wskaźnikiem. Sama mała ikona może mieścić się w większym klikalnym przycisku. Dla małych celów poniżej 24 × 24 px CSS istnieje warunek odstępu: wokół środka najmniejszego prostokąta obejmującego każdy mały cel narysuj koło o średnicy 24 px CSS. Takie koło nie może przecinać innego celu lub koła innego małego celu. W ćwiczeniu nie występują inne wyjątki.

## Rozwiązany przykład

Ikona ma 12 × 12, ale klikalny przycisk ma 28 × 28: spełnia test rozmiaru. Osobno są dwa małe przyciski 16 × 16, których środki dzieli poziomo 30 px CSS. Dwa koła o promieniu 12 nie przecinają się, bo 30 > 24. W tym szkicu nie ma innych sąsiednich celów, więc można zastosować warunek odstępu.

## Zadanie

W każdej wersji wszystkie środki leżą na tej samej linii poziomej. Nie ma innych celów poza opisanymi.

- **A:** ikona 12 × 12; jeden klikalny obszar 24 × 24.
- **B:** dwa małe obszary 16 × 16, odległość ich środków 22.
- **C:** dwa małe obszary 16 × 16, odległość ich środków 28.
- **D:** mały cel 16 × 16 ze środkiem x = 0. Duży sąsiad ma obszar 24 × 24, a jego lewa krawędź jest przy x = 10.

1. Dla A, B i C wskaż, czy przechodzą test rozmiaru lub odstępu. Dla D rozstrzygnij, czy **mały** cel spełnia warunek odstępu. Uzasadnij każde rozstrzygnięcie. (4 pkt)
2. Zaproponuj jedną poprawkę w B i jedną w D. Podaj konkretne wymiary lub odległości po poprawce. (2 pkt)
3. W gotowym kursie co zmierzysz zamiast samej ikony? Jak sprawdzisz zachowanie po zwężeniu okna? (2 pkt)

[Źródło: W3C WAI, objaśnienie WCAG 2.2, 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
