# Moduł 107. Kolejność fokusu a sens zadania

Rok IV · [Program kursu](../course.md) · Ćwiczenie do projektu końcowego

**Cel:** prześledzić kolejność przejść klawiszem Tab i ocenić ją na podstawie zadania uczestnika, nie samego układu graficznego.

## Teoria

Fokus oznacza element gotowy do obsługi klawiaturą. Kolejne naciśnięcia Tab przenoszą fokus między sterowalnymi elementami. Jeżeli kolejność wpływa na sens lub wykonanie zadania, powinna pozwalać wykonać je bez zbędnego cofania i zaskakujących skoków. Nie każda różnica względem układu graficznego jest błędem: dwa niezależne linki mogą mieć różną kolejność, o ile nie zmienia to ich znaczenia i działania. Sama kolejność Tab nie sprawdza jeszcze całej kolejności odczytu tekstu ani widoczności fokusu.

## Rozwiązany przykład

Na planszy kursu są trzy elementy: „Otwórz wzór”, pole „Wpisz odpowiedź” i „Wyślij odpowiedź”. Obserwacja daje: **Otwórz wzór → Wyślij odpowiedź → Wpisz odpowiedź**. Przycisk do zakończenia zadania pojawia się przed polem niezbędnym do jego wykonania. Logiczna kolejność tego zadania to **Otwórz wzór → Wpisz odpowiedź → Wyślij odpowiedź**.

## Zrób samodzielnie

Na dwóch papierowych makietach zaznacz cyfry 1–3 zgodnie z obserwowaną kolejnością. Nie korzystaj z prawdziwego kursu ani nie wysyłaj odpowiedzi.

- **A:** uczestnik musi wybrać jeden wariant, napisać uzasadnienie i zapisać odpowiedź. Fokus przechodzi: „Wybierz wariant” → „Zapisz odpowiedź” → „Uzasadnienie”.
- **B:** ekran ma dwa niezależne, opcjonalne linki „Glosariusz” i „Kontakt do organizatora” oraz główny przycisk „Rozpocznij lekcję”. Fokus przechodzi: „Glosariusz” → „Kontakt do organizatora” → „Rozpocznij lekcję”. Wizualnie linki są w odwrotnej kolejności.

1. Wskaż sekwencję, która przeszkadza w wykonaniu opisanego zadania, i zaproponuj poprawkę.
2. Czy w drugim przypadku sama różnica kolejności wystarcza do stwierdzenia błędu? Uzasadnij.
3. Zapisz krótki wynik próby: co test już wykazał, a czego nie sprawdził?

## Odpowiedź i uzasadnienie

1. **A:** „Wybierz wariant” → „Uzasadnienie” → „Zapisz odpowiedź”. Uzasadnienie jest wymagane przed zapisem, więc umieszczenie przycisku wcześniej nie wspiera przebiegu zadania.
2. **Nie.** Linki są niezależne, a odmienna kolejność sama nie dowodzi utrudnienia. Trzeba jeszcze sprawdzić, czy fokus jest widoczny, działanie linków przewidywalne i całość nie dezorientuje.
3. Przykład: „W A zauważono przycisk zapisu przed wymaganym polem. Sprawdzono papierowy przebieg, nie obsługę Tab ani czytnika w aktywnym Moodle”. W prawdziwym teście zanotuj faktyczną kolejność i osobno wynik próby klawiaturą.

[Źródło: W3C WAI, WCAG 2.4.3 — kolejność fokusu](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html).
