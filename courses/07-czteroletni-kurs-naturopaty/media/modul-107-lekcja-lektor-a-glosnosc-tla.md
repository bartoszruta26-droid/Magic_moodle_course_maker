# Moduł 107. Głos lektora a głośność tła

**Cel:** sprawdzisz na fikcyjnych danych, czy da się zrozumiale udostępnić nagrany materiał głosowy według kryterium 1.4.7 WCAG 2.2.

## Teoria

Suwak głośności całego nagrania podnosi lub obniża razem lektora i muzykę. Nie usuwa konkurencji między głosem a tłem. Kryterium **1.4.7, poziom AAA**, obejmuje nagrane wcześniej materiały wyłącznie dźwiękowe, w których na pierwszym planie jest przede wszystkim mowa; nie dotyczy dźwiękowej CAPTCHA, logo dźwiękowego ani wokalu będącego głównie ekspresją muzyczną. Materiał w zakresie kryterium może spełnić wymaganie przez brak tła, możliwość wyłączenia samego tła albo tło co najmniej 20 dB poniżej mowy. Przy ostatniej opcji dopuszczalne są sporadyczne dźwięki trwające jedną lub dwie sekundy.

## Rozwiązany przykład

W fikcyjnym nagraniu kursu, w porównywalnym pomiarze tej samej skali, głos ma −16 dB, a stała muzyka −32 dB. Różnica to **16 dB**. Odtwarzacz ma wyłącznie suwak całego nagrania. Jeśli zmniejszymy oba poziomy o 4 dB, otrzymamy −20 i −36 dB: różnica nadal wynosi 16 dB. Dla tej wersji można przygotować miks bez tła albo udostępnić oddzielne wyłączenie tła. Sam suwak nie rozwiązuje problemu.

## Ćwiczenie samodzielne

Jako recenzent kursu odebrałeś trzy niezależne projekty nagrań. Podane wartości są umownymi wynikami porównywalnego pomiaru.

| Wersja | Zawartość | Weryfikacja |
|---|---|---|
| A | Samo nagranie mowy ze stałą muzyką | Głos −15 dB; muzyka −35 dB |
| B | Samo nagranie mowy ze stałą muzyką | Głos −15 dB; muzyka −30 dB; osobny przełącznik wyłącza tylko muzykę |
| C | Lekcja wideo ze stale widocznym wykresem i lektorem | Głos −15 dB; muzyka −30 dB |

Dla każdej wersji wskaż, czy można zastosować to kryterium, i uzasadnij wynik. Czy przejście jednej kontroli wystarcza do deklaracji zgodności całego kursu z WCAG AAA?

### Odpowiedź i uzasadnienie

- **A:** tak, w tej karcie różnica wynosi **20 dB**, więc spełnia ścieżkę z odpowiednio cichszym tłem.
- **B:** tak, mimo różnicy **15 dB** można wyłączyć samą muzykę. To odrębna droga spełnienia tego kryterium.
- **C:** ten przypadek nie podlega temu konkretnemu kryterium, bo nie jest materiałem wyłącznie dźwiękowym. Czytelny głos nadal jest dobrą praktyką.
- **Nie.** Przykład sprawdza jedną cechę wybranych materiałów, nie zgodność całego kursu.

Źródła: [WCAG 2.2, 1.4.7](https://www.w3.org/TR/WCAG22/#low-or-no-background-audio), [wyjaśnienie W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/low-or-no-background-audio.html).
