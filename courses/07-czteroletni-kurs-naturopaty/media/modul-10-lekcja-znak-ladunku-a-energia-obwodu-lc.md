# Moduł 10. Znak ładunku i prądu a energia w obwodzie LC

**Cel:** rozpoznaj, gdzie jest energia w modelu LC, nawet gdy ładunek lub natężenie zmienia znak.

## Teoria

W idealnym obwodzie LC kondensator magazynuje energię pola elektrycznego `Q²/(2C)`, a cewka energię pola magnetycznego `LI²/2`. Oba wyrażenia mają kwadrat. Zmiana znaku ładunku opisuje zamianę polaryzacji kondensatora, a zmiana znaku prądu odwrócenie jego kierunku. Nie zmienia to znaku energii.

W modelu bez oporu, bez zasilania w trakcie drgania i bez innych strat energia przechodzi między polami. Jeżeli zaczynamy od maksymalnego ładunku i zerowego prądu, po ćwierci okresu ładunek wynosi zero, lecz prąd ma wtedy największą wartość bezwzględną. Nie zniknęła energia, tylko zmieniło się miejsce jej magazynowania.

## Rozwiązany przykład

W papierowej symulacji całkowita energia odpowiada 12 żetonom. W chwili startu wszystkie leżą po stronie kondensatora. Po ćwierci okresu wszystkie są po stronie cewki. Po połowie okresu wszystkie są ponownie po stronie kondensatora, choć jego ładunek ma znak przeciwny niż na początku.

## Zadanie

W tym samym modelu w jednej chwili bezwzględna wartość ładunku wynosi połowę maksymalnej. Ile z 12 żetonów przypiszesz wtedy kondensatorowi, a ile cewce? Czy przy takim samym ładunku o przeciwnym znaku odpowiedź się zmieni? Co oznacza zerowy prąd po połowie okresu?

## Odpowiedź i uzasadnienie

Połowa wartości bezwzględnej ładunku daje `(1/2)² = 1/4` maksymalnej energii kondensatora, więc **3 żetony** są po jego stronie, a **9** po stronie cewki. Przeciwny znak niczego nie zmienia w podziale energii. Po połowie okresu zerowy prąd oznacza zerową energię cewki w tej chwili, nie brak energii w całym obwodzie.

Źródło: [MIT OpenCourseWare, rozdział 11.5: drgania LC](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/chap11inductance.pdf#page=21). Ćwiczenie jest rachunkowe, bez budowy układu i bez zastosowań klinicznych.
