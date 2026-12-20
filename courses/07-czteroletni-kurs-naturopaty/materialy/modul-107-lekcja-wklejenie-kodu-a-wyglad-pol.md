# Moduł 107. Sześć pól na ekranie nie musi oznaczać sześciu operacji

**Cel:** W makiecie logowania sprawdzisz, czy uczestnik może użyć kodu w otrzymanej postaci bez ręcznego przepisywania.

## Teoria

WCAG 2.2, kryterium 3.3.8 (AA), dotyczy wymagań poznawczych na każdym etapie uwierzytelniania, nie tylko wpisywania hasła. Gdy obowiązkowy krok wymaga zapamiętania lub przepisania kodu, wklejenie może być mechanizmem pomagającym go wykonać. Jeśli interfejs pokazuje sześć rubryk, ale wklejenie całego kodu wypełnia tylko jedną, mechanizm nie działa dla całego kodu. Sama liczba widocznych rubryk nie rozstrzyga wyniku: jedno pole tekstowe może wyglądać jak sześć segmentów. Oceniamy zachowanie, a nie dekorację.

## Rozwiązany przykład

W fikcyjnym portalu szkoleniowym makieta po podaniu hasła wyświetla sześć rubryk. Uczestnik używa kodu ćwiczeniowego „184206”. Wklejenie całości do pierwszej rubryki pozostawia tylko „1”, a pozostałe cyfry trzeba przepisać. Makieta nie pokazuje alternatywnej metody ani innego sposobu wpisania kodu bez przepisywania. **Ten krok nie spełnia 3.3.8 w opisanym scenariuszu.** To, że pole hasła na wcześniejszym ekranie obsługuje wklejanie, nie rozwiązuje problemu na następnym ekranie.

## Ćwiczenie samodzielne

W makiecie A sześć prostokątów jest tylko wyglądem jednego pola, do którego można wkleić cały kod ćwiczeniowy. W makiecie B sześć osobnych pól rozdziela cyfry poprawnie po wklejeniu całego kodu. W makiecie C da się wkleić tylko po jednej cyfrze, a dostępnej alternatywy nie ma. Wskaż, gdzie test wklejania przechodzi i co zanotujesz w sprawie C.

## Odpowiedź i uzasadnienie

A i B przechodzą **test wprowadzenia całego kodu**. C go nie przechodzi: wklejenie nie pozwala użyć kodu w otrzymanej postaci, a obowiązkowy krok nie daje innego sposobu uniknięcia ręcznego dzielenia kodu. Zapisz zachowanie, oceniane kryterium i informację o braku alternatywy. Pojedynczy test nie potwierdza zgodności całego procesu logowania ani całego kursu z WCAG. Ćwiczenie wykonuj wyłącznie w makiecie i bez prawdziwych danych logowania.

**Źródła:** [W3C: WCAG 2.2, 3.3.8](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) oraz [technika niepowodzenia F109](https://www.w3.org/WAI/WCAG22/Techniques/failures/F109).
