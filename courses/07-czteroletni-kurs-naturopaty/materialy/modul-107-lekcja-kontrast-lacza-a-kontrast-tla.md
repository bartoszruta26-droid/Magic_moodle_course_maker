# Moduł 107. Odróżnienie łącza od tekstu to nie to samo co czytelność na tle

**Cel:** przy odbiorze projektu edukacyjnego sprawdzić osobno rozpoznawalność łącza w akapicie i czytelność obu tekstów.

## Teoria

Na stronie z instrukcją dla uczestnika trzeba móc zauważyć łącze w tekście, zanim najedzie się na nie kursorem. Stałe podkreślenie daje wskazówkę niezależną od koloru. Dla łączy w akapicie wyróżnionych wyłącznie kolorem i jasnością W3C opisuje technikę **G183**: co najmniej **3:1** między tekstem łącza a tekstem obok. Jest to jedna z technik dla WCAG 2.2, kryterium 1.4.1, a nie wymagany sposób projektowania każdego łącza. Osobno kryterium 1.4.3 na poziomie AA wymaga w rozpatrywanym przypadku zwykłego tekstu co najmniej **4,5:1** między każdym z tekstów a jego tłem.

## Rozwiązany przykład

Bez podkreślenia zwykły tekst ma kontrast z tłem **15:1**, a łącze **5:1**. Łącze ma **3:1** względem tekstu sąsiedniego. W tym przykładzie oba pomiary tła oraz próg techniki G183 są spełnione. To nie jest ocena całej strony, stanów klawiatury ani widoczności fokusu.

## Zadanie samodzielne

Oba linki prowadzą do ćwiczenia. W każdym przypadku zwykły tekst ma kontrast **15:1** względem tego samego tła. Link jest zwykłej wielkości i nie ma podkreślenia.

| Wariant | Łącze do sąsiedniego tekstu | Łącze do tła |
|---|---:|---:|
| A | 2:1 | 7,5:1 |
| B | 5:1 | 3:1 |

1. Co nie przechodzi w A, a co w B?
2. Który problem możesz rozwiązać stałym podkreśleniem? Czego nadal ono nie naprawi?
3. Jaką próbę odbiorczą wykonasz w praktyce przed przekazaniem kursu?

### Odpowiedź i uzasadnienie

1. **A** jest czytelne na tle, ale 2:1 nie spełnia techniki G183, a założenie o braku innego wyróżnienia pozostaje problemem. **B** ma odpowiedni kontrast względem tekstu obok, ale 3:1 z tłem nie wystarcza dla zwykłego tekstu na poziomie AA.
2. Stałe podkreślenie daje A inną wskazówkę niż kolor lub jasność. Nie naprawia niewystarczającego kontrastu łącza B z tłem; kolor tekstu lub tła trzeba poprawić osobno.
3. Sprawdzę pomiar obu tekstów względem tła, rozpoznawalność łącza bez najeżdżania oraz przejście klawiaturą z widocznym fokusem. Nie będę wnioskować o całej zgodności z jednego pomiaru.

[W3C: technika G183](https://www.w3.org/WAI/WCAG22/Techniques/general/G183) · [W3C: kontrast minimalny 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
