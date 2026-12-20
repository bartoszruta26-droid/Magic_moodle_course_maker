# 5.5. Partial Fourier a akwizycja równoległa

## Cel
Po lekcji potrafisz odczytać z fikcyjnych metadanych Enhanced MR, który mechanizm skrócenia pomiaru zapisano, i nie pomylisz jego kierunku ze współczynnikiem redukcji.

## Teoria
DICOM opisuje te mechanizmy osobnymi polami. `Partial Fourier` (0018,9081) wskazuje użycie częściowego zbierania danych przestrzeni k. Jeżeli klatka ma typ `ORIGINAL` i pole ma wartość `YES`, wymagany jest `Partial Fourier Direction` (0018,9036), np. `PHASE`. To nazwa kierunku, nie liczba.

`Parallel Acquisition` (0018,9077) wskazuje użycie akwizycji równoległej. Dla klatki `ORIGINAL` z wartością `YES` w tym polu makro wymaga techniki i określonych współczynników redukcji, m.in. dla kierunku w płaszczyźnie i poza nią. Współczynnik 2 w płaszczyźnie oznacza stosunek czasu odniesienia do zredukowanego czasu dla tego kierunku. Nie oznacza automatycznie, że całe badanie trwało o połowę krócej.

## Rozwiązany przykład
Klatka A: `ORIGINAL`, `Partial Fourier=YES`, `Direction=PHASE`, `Parallel Acquisition=NO`. Można odczytać, że użyto Partial Fourier w kierunku kodowania fazy. Można też odczytać, że nie użyto tu akwizycji równoległej. Z samej etykiety `PHASE` nie wynika żaden współczynnik redukcji.

## Ćwiczenie samodzielne
Na fikcyjnej karcie klatki B zapisano `ORIGINAL`, `Partial Fourier=NO`, `Parallel Acquisition=YES` i `In-plane=2`. Czas odniesienia dla tego kierunku w prostym modelu wynosi 80 s. Karta nie podaje techniki ani współczynnika poza płaszczyzną. Oblicz zredukowany czas w modelu. Czy karta dowodzi użycia Partial Fourier? Co zrobić z niepełnym opisem akwizycji równoległej?

## Odpowiedź i uzasadnienie
W modelu wyjdzie **80/2 = 40 s** dla rozpatrywanego kierunku, nie dla całej wizyty ani całego badania. Partial Fourier jest opisane osobnym polem z wartością `NO`. W pokazanym zapisie brakuje wymaganych informacji o akwizycji równoległej dla `ORIGINAL` przy `YES`: zaznacz brak i sprawdź pełne metadane. Nie uzupełniaj wartości domysłem i nie wyciągaj wniosków o anatomii z samej techniki akwizycji.

Źródło: [DICOM PS3.3, C.8.13.5.5, MR Modifier Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.5.html). Dane są fikcyjne; nie są nastawami do wykonywania badania.
