# Moduł 70. Te same próbki mogą pokazać pozorny kierunek

**Cel:** z papierowego modelu wyjaśnisz, dlaczego identyczna kolejność próbek nie musi oznaczać identycznego przebiegu pomiędzy nimi.

## Teoria

Próbkowanie to wykonywanie odczytu w wybranych chwilach, na przykład co sekundę. Odczyty mówią, co zarejestrowano w tych chwilach, ale nie pokazują samodzielnie wszystkiego między nimi. W sygnale powtarzalnym dwa różne przebiegi mogą dać identyczne próbki. Gdy przez próbkowanie jeden przebieg wygląda jak inny, mówimy o **aliasingu**, czyli pozornej zmianie obserwowanego przebiegu.

## Rozwiązany przykład

Narysuj tarczę z ośmioma pozycjami ponumerowanymi 0–7 zgodnie z ruchem wskazówek zegara. Fotografia jest robiona co sekundę. Wskazówka startuje z 0. Porównaj dwa ruchy:

- o jedną pozycję zgodnie z ruchem zegara między zdjęciami;
- o siedem pozycji przeciwnie do ruchu zegara między zdjęciami.

Na zdjęciach oba ruchy dają **0, 1, 2, 3**. W drugiej wersji rzeczywisty ruch jest przeciwny, tylko kończy się w tym samym miejscu, bo 7 pozycji wstecz to na tej tarczy 1 pozycja w przód. Sama lista zdjęć nie rozstrzyga kierunku.

## Ćwiczenie samodzielne

Zmień ruchy: P przesuwa się o 2 pozycje zgodnie z ruchem zegara na sekundę, Q o 6 pozycji przeciwnie. W obu przypadkach zaczyna z 0 i porusza się jednostajnie.

1. Zapisz pozycje widoczne na zdjęciach w sekundach 0, 1, 2 i 3.
2. Dodaj jedno zdjęcie po pół sekundy od startu. Jaką pozycję pokaże P, a jaką Q?
3. Czy identyczne odczyty raz na sekundę wystarczą, by uznać jeden z tych przebiegów za prawdziwy? Uzasadnij.

## Odpowiedź i uzasadnienie

1. **P i Q: 0, 2, 4, 6.** Dwie pozycje w przód i sześć wstecz kończą się w tym samym miejscu na ośmiopolowej tarczy.
2. **P: 1. Q: 5.** Po pół sekundy P przesunął się o jedno pole w przód, Q o trzy pola wstecz.
3. **Nie.** Próbki co sekundę pasują do obu modeli. Dodatkowe zdjęcie rozróżnia te dwa konkretne modele, ale samo nie wyklucza wszystkich innych możliwych ruchów.

Wykonaj zadanie wyłącznie na papierze. To model odczytu sygnału, nie instrukcja doboru ustawień urządzenia do biofeedbacku ani interpretacji wyniku osoby.

[Wróć do programu semestru VI](../course.md#rok-iii--semestr-vi)

**Źródło pojęcia:** [MIT OpenCourseWare, Signals and Systems, Lecture 16: Sampling](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/).
