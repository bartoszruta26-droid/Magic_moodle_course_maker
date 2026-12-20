# Moduł 10. W rezonansie napięcie na elemencie może przewyższać napięcie źródła

**Cel:** Obliczysz napięcia skuteczne na trzech elementach obwodu RLC i wyjaśnisz, dlaczego ich wartości nie sumują się arytmetycznie.

## Teoria

W idealnym szeregowym RLC prąd jest wspólny dla opornika R, cewki L i kondensatora C. Napięcie opornika jest zgodne w fazie z prądem. Napięcie cewki wyprzedza prąd o 90°, a napięcie kondensatora jest opóźnione o 90°. Dlatego dwa ostatnie napięcia mają przeciwne fazy i w rezonansie się znoszą **w sumie**, mimo że każde osobno może być duże. Gdy reaktancje mają tę samą wartość X, w rezonansie prąd skuteczny to Uźr / R, a napięcia skuteczne na cewce i kondensatorze mają wartości I × X.

## Rozwiązany przykład

W symulatorze źródło ma 6 V skutecznych, R = 3 Ω, a w rezonansie obie reaktancje wynoszą 12 Ω. Prąd skuteczny to **2 A**. Napięcia skuteczne: **6 V** na oporniku oraz **po 24 V** na cewce i kondensatorze. W zapisie fazowym opornik daje 6 V pod kątem 0°, cewka 24 V pod +90°, a kondensator 24 V pod −90°. Dwie składowe reaktywne dają łącznie zero. Napięcia źródła nie obliczamy jako 6 + 24 + 24.

## Ćwiczenie samodzielne

Zmień parametry modelu: źródło 8 V skutecznych, R = 4 Ω, obie reaktancje w rezonansie 10 Ω. Oblicz prąd i trzy napięcia skuteczne. Następnie w tej samej częstotliwości rozważ R = 8 Ω, przy pozostałych danych bez zmian. Które napięcia zmienią się i czy napięcie reaktywne przestanie przewyższać napięcie źródła?

## Odpowiedź i uzasadnienie

Przy R = 4 Ω prąd wynosi **2 A**, na oporniku jest **8 V**, a na cewce i kondensatorze **po 20 V**. Przy R = 8 Ω prąd spada do **1 A**, na oporniku pozostaje **8 V**, a na cewce i kondensatorze jest **po 10 V**. Nadal przewyższają one 8 V, lecz mniej niż wcześniej. W obu wariantach te dwa napięcia pozostają w przeciwfazie. Nie wynika z tego, że w rzeczywistym obwodzie można przekraczać dopuszczalne napięcia elementów.

**Źródło:** [OpenStax, University Physics, §15.3: szeregowe obwody RLC](https://openstax.org/books/university-physics-volume-2/pages/15-3-rlc-series-circuits). To ćwiczenie rachunkowe w modelu, nie instrukcja budowy urządzenia.
