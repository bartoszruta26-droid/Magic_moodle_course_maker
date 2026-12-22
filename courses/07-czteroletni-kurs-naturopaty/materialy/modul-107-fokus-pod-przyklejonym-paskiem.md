# Moduł 107. Przycisk ma fokus, ale zasłania go pasek

**Cel:** sprawdzisz klawiaturą, czy element z fokusem nie znika całkowicie pod paskiem stworzonym przez autora strony.

## Teoria

WCAG 2.2, 2.4.11 (poziom AA), rozpatruje widoczność elementu, gdy otrzymuje fokus klawiatury. Pasek przypięty do brzegu strony nie może wtedy zasłaniać całego elementu. Częściowe zasłonięcie nie narusza samo w sobie tego minimum; może jednak utrudniać użycie. Osobno sprawdzamy, czy widać sam wskaźnik fokusu. To, że przycisk można uruchomić Enterem, nie dowodzi, że go widać.

## Rozwiązany przykład

W fikcyjnej karcie ćwiczenia Tab przewija stronę do przycisku „Sprawdź”. Domyślnie widoczny pasek u dołu zakrywa cały przycisk. Enter go uruchamia, lecz próba nie spełnia 2.4.11. Jeśli strona pozostawi miejsce nad paskiem i przewinie do przycisku tak, że jest on widoczny, problem może zniknąć. Poprawkę trzeba sprawdzić w układzie, w którym występował błąd.

## Zadanie

Na próbnej stronie pierwszy Tab ustawia fokus na linku, który wystaje spod paska tylko częściowo. Następny Tab przenosi fokus na przycisk, całkowicie ukryty pod tym samym paskiem. Opisz wynik dla obu elementów względem 2.4.11. Zaproponuj poprawkę i wyjaśnij, czemu trzeba po niej sprawdzić również Shift+Tab.

## Odpowiedź i uzasadnienie

Pierwszy link nie jest całkowicie zakryty, więc taki stan nie narusza sam w sobie minimum 2.4.11. Drugi przycisk jest całkowicie zakryty i tę próbę oblewa. Można przewidzieć miejsce na pasek w obszarze przewijania albo umieścić pasek poza treścią zamiast ją nakładać. Ponowny test w dwóch kierunkach jest ważny, bo cofnięcie fokusu może pozostawić inny fragment strony pod paskiem. Zapisz konkretny element, rozmiar okna i kierunek przejścia, zamiast uznawać pojedynczą próbę za ocenę całej strony.

Źródło: [W3C WAI, WCAG 2.2: Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html).
