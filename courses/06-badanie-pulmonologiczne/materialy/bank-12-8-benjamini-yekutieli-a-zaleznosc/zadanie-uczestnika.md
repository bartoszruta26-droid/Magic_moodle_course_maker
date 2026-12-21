# Dwa progi kontroli FDR: BH i BY

Moduł 12.8 • Krytyczna analiza publikacji • 8 pkt

**Cel:** zastosujesz obie procedury i wyjaśnisz, z jakim założeniem wiąże się wybór metody. Dane są fikcyjne. Wartości p pochodzą z czterech poprawnie skalibrowanych testów jednej, ustalonej wcześniej rodziny. Nie są wynikami pacjenta.

## Teoria

FDR to wartość oczekiwana udziału błędnych odrzuceń wśród wszystkich odrzuceń; gdy nie ma odrzuceń, udział przyjmujemy za zero. Nie jest to prawdopodobieństwo, że konkretne odrzucenie jest błędne. BH kontroluje FDR m.in. dla niezależnych testów i dla pewnych struktur dodatniej zależności (PRDS). Sama dodatnia korelacja nie dokumentuje PRDS. Jeśli takiej struktury nie można uzasadnić, BY pozwala kontrolować FDR bez założenia o zależności między testami, przy zachowaniu ważności poszczególnych wartości p.

Uporządkuj p rosnąco. Dla każdej rangi i z m testów próg BH wynosi i × q / m, a BY: i × q / (m × Hₘ), gdzie Hₘ = 1 + 1/2 + … + 1/m. W obu metodach znajdź **największą** rangę, której p nie przekracza jej progu; odrzuć hipotezy do tej rangi włącznie. Nie zatrzymuj się przy pierwszym nieprzejściu.

## Rozwiązany przykład

Dla m = 4 i q = 0,05, H₄ = 25/12. Progi BH to 0,0125; 0,025; 0,0375; 0,05, a BY: 0,006; 0,012; 0,018; 0,024. Dla uporządkowanych p = 0,004; 0,019; 0,035; 0,070 ostatnia przechodząca ranga BH to 3, a BY to 1. Różnica dotyczy reguły odrzucenia przy innych założeniach, nie wielkości obserwowanych efektów.

## Zadanie

W fikcyjnym raporcie cztery analizy korzystają z tych samych pomiarów. Raport nie uzasadnia niezależności ani własności PRDS. Ustalono q = 0,05.

| Analiza | p |
|---|---:|
| A | 0,030 |
| B | 0,009 |
| C | 0,060 |
| D | 0,011 |

1. Uporządkuj wyniki i podaj próg BH oraz BY dla każdej rangi.
2. Dla obu metod podaj ostatnią przechodzącą rangę i oznaczenia odrzuconych hipotez. Wyjaśnij, co robisz z B w BY i dlaczego.
3. Napisz dwa zdania do recenzji: która z tych metod ma uzasadnienie bez określenia struktury zależności i czego wynik nie mówi o jednej konkretnej hipotezie?

Źródło: [Benjamini i Yekutieli, 2001, twierdzenia 1.2–1.3](https://doi.org/10.1214/aos/1013699998).
