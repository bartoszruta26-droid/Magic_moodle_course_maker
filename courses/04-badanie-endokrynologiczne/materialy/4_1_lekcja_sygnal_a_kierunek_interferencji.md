# Lekcja 4.1: Słabszy sygnał nie zawsze oznacza niższy wynik

**Cel:** Z opisu fikcyjnych metod odczytasz, w którą stronę może przesunąć się raportowany wynik po osłabieniu sygnału, i wskażesz, kiedy brakuje danych.

## Teoria

Aparat mierzy sygnał, a metoda przelicza go na wynik. W uproszczonym modelu niektórych **testów kanapkowych** sygnał rośnie wraz z ilością oznaczanej substancji. W modelu **testu konkurencyjnego** sygnał znacznika maleje, gdy ilość oznaczanej substancji rośnie. Wniosek o kierunku błędu zależy więc od zależności między sygnałem a raportowaną liczbą, nie od samego słowa „interferencja”.

Przykładem zakłócenia jest nadmiar biotyny w próbce w części testów wykorzystujących wiązanie biotyny ze streptawidyną. Skutek zależy od konstrukcji konkretnej metody. Nie każdy test korzysta z tego mechanizmu i sam rodzaj odchylenia nie pozwala ustalić jego przyczyny.

## Rozwiązany przykład

W dwóch fikcyjnych metodach przy pewnej rzeczywistej ilości aparat powinien wskazać 60 jednostek sygnału. Zakłócenie zmniejszyło sygnał do 45 bez zmiany rzeczywistej ilości.

- Metoda A przelicza niższy sygnał na niższą ilość. Poda zatem wynik **zaniżony**.
- Metoda B przelicza niższy sygnał na wyższą ilość. Poda zatem wynik **zawyżony**.
- Nie da się przeliczyć 15 jednostek utraconego sygnału na konkretną różnicę wyniku bez krzywej przeliczeniowej. Rzeczywista ilość z założenia się nie zmieniła.

## Ćwiczenie samodzielne

Dla każdej sytuacji wskaż wynik: zawyżony, zaniżony lub brak podstaw do przewidzenia. Wszystkie sceny dotyczą modelu, w którym zakłócenie obniża sygnał przy niezmienionej rzeczywistej ilości.

1. W metodzie X większa ilość daje większy sygnał.
2. W metodzie Y większa ilość daje mniejszy sygnał.
3. Dwa laboratoria nazywają oznaczenie identycznie, ale dla metody Z dokumentacja w zadaniu nie podaje, jak sygnał zależy od ilości.

## Klucz z uzasadnieniem

1. **Zaniżony:** niższy sygnał zostaje odczytany przez X jako mniejsza ilość.
2. **Zawyżony:** niższy sygnał zostaje odczytany przez Y jako większa ilość.
3. **Nie można przewidzieć:** ta sama nazwa oznaczenia nie wystarcza do ustalenia konstrukcji metody ani jej podatności. Potrzebna jest informacja o konkretnej metodzie z laboratorium.

Model nie podaje dawek, czasu odstawienia ani instrukcji wykonania oznaczenia. Rozbieżność w rzeczywistych wynikach wymaga oceny przez laboratorium i osobę prowadzącą, a nie samodzielnej zmiany przyjmowanych preparatów.

**Powrót:** [4.1. Wprowadzenie do diagnostyki laboratoryjnej](../4_1_wprowadzenie_do_diagnostyki_laboratoryjnej.md).

**Źródła teorii:** [Wytyczne AACC dotyczące interferencji biotyny](https://doi.org/10.1093/jalm/jfz010) i [FDA, informacja o podatności niektórych metod](https://www.fda.gov/medical-devices/in-vitro-diagnostics/biotin-interference-troponin-lab-tests-assays-subject-biotin-interference).
