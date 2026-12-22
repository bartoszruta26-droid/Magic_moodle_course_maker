# Moduł 107. Gdy pasek albo panel zasłania element z fokusem

**Cel:** oceń trzy fikcyjne przypadki według WCAG 2.2, 2.4.11, i zaproponuj próbę z klawiaturą. Maksymalnie 8 pkt.

Jeśli element otrzymuje fokus klawiatury, treść stworzona przez autora nie powinna go całkowicie ukryć. Jeśli użytkownik sam otworzył nakładkę, a element da się odsłonić bez przesuwania fokusu dalej, kryterium uwzględnia tę sytuację osobno. Widoczność wskaźnika fokusu sprawdza się też osobno.

**Rozwiązany przykład:** otwarty domyślnie pasek zasłania cały przycisk „Wróć”, który właśnie dostał fokus. Działający Enter nie naprawia problemu: przycisk nadal jest całkowicie niewidoczny.

- **A:** domyślny pasek zasłania dolną połowę przycisku, reszta jest widoczna.
- **B:** uczeń otworzył panel pomocy skrótem. Panel zakrywa przycisk, ale Esc zamyka go i odsłania bez przenoszenia fokusu.
- **C:** uczeń otworzył podobny panel. Przycisk pozostaje całkowicie zasłonięty, a panel można zamknąć tylko przechodząc do innego elementu.

1. Oceń A, B i C tylko pod kątem 2.4.11, podając powód (3 pkt).
2. Zaproponuj poprawkę dla C. Podaj czynność testową i oczekiwany stan fokusu (3 pkt).
3. Zapisz dwa szczegóły w raporcie, które pozwolą drugiej osobie odtworzyć wynik (2 pkt).

[W3C WAI: objaśnienie 2.4.11 i uwaga o treści otwartej przez użytkownika](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html).
