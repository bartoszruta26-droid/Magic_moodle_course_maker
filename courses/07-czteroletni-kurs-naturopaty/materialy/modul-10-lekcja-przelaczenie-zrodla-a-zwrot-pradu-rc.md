# Moduł 10. Po zmianie źródła prąd RC może odwrócić zwrot natychmiast

**Cel:** przewidzieć napięcie kondensatora i zwrot prądu tuż przed i tuż po skokowej zmianie napięcia źródła.

## Teoria

W prostym szeregowym modelu RC źródło jest połączone z kondensatorem przez opornik. Przyjmujemy, że prąd dodatni ładuje wybraną okładkę. Wtedy I = (Uź − UC)/R. Jeżeli napięcie źródła zmienia się skokowo, napięcie kondensatora w samej chwili przełączenia pozostaje ciągłe: skończony prąd przez opornik nie może w zerowym czasie zmienić jego ładunku. Prąd może jednak zmienić się skokowo, bo nowa wartość Uź natychmiast zmienia napięcie na oporniku.

Po zmianie źródła do stałego napięcia U₂ kondensator zbliża się do tej wartości. Po czasie τ = RC z początkowej różnicy UC − U₂ pozostaje 1/e. W tym ćwiczeniu nie ma odłączania kondensatora ani idealnego zwarcia jego okładek.

## Rozwiązany przykład

W symulacji R = 2 kΩ, C = 1 mF, przed przełączeniem kondensator osiągnął 8 V, a źródło ma 10 V. Prąd wynosi (10 − 8)/2 kΩ = +1 mA. Gdy źródło spada do 2 V, kondensator nadal ma w tej chwili 8 V. Prąd tuż po zmianie wynosi (2 − 8)/2 kΩ = −3 mA, czyli płynie w przeciwnym kierunku. Źródło i kondensator mają oba dodatnie napięcia; o zwrocie decyduje ich różnica.

## Zadanie samodzielne

W drugiej symulacji R = 3 kΩ, C = 1 mF. Kondensator ma 4 V, gdy źródło skacze z 6 V do 1 V. Podaj UC tuż po zmianie, prąd przed i po zmianie oraz UC po jednej stałej czasowej.

## Odpowiedź i uzasadnienie

Tuż po zmianie UC = 4 V. Prąd przed zmianą to (6 − 4)/3 kΩ ≈ +0,67 mA, a po niej (1 − 4)/3 kΩ = −1,00 mA. Stała czasowa to 3 s. Po 3 s pozostaje 3/e V ponad nowym napięciem źródła, więc UC = 1 + 3/e ≈ 2,10 V. Ciągłe było napięcie kondensatora, nie prąd opornika.

To model do obliczeń lub symulacji. Nie dotyczy podłączania układów do człowieka.
