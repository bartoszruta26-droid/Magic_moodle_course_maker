# 4.12 · Zadanie: zaplanuj liczbę odczytów, zanim zobaczysz maksimum

**Cel:** dobierz minimalną liczbę niezależnych odczytów w fikcyjnym doświadczeniu dla zadanego pokrycia i ufności.

W modelu ciągłym, przy niezależnym losowaniu z jednej stabilnej populacji, maksimum próby jest górną granicą tolerancji o pokryciu co najmniej `p` z ufnością `γ = 1 − pⁿ`. Innymi słowy, tylko wtedy nie obejmie kwantyla `p`, gdy wszystkie odczyty wypadną poniżej niego. Aby zaplanować próbę, znajdź najmniejsze całkowite `n` spełniające `pⁿ ≤ 1 − γ`.

**Przykład rozwiązany:** dla pokrycia 90% i ufności 90% próba 21 daje około 89,06%, a próba 22 około 90,15%. Zatem minimum to 22; nie wystarczy zaokrąglić ufności mniejszej próby do progu.

Fikcyjne stanowisko ocenia rozrzut odczytów wzorca szkoleniowego, nie wyniki pacjentów. Zespół ma **28 niezależnych odczytów** i jedną kopię wcześniejszego odczytu. Nie ustalił jeszcze żadnej konkretnej granicy liczbowej.

1. Wyznacz minimalne `n` dla pokrycia co najmniej 90% z ufnością co najmniej 95%. Pokaż kontrolę dla minimum i o jeden mniejszej próby.
2. Czy 29 zapisanych wierszy wystarczy? Co trzeba zmienić w zebranych danych, przy zachowaniu modelu?
3. Drugi plan zmienia wymaganie na pokrycie co najmniej 95% przy ufności co najmniej 95%. Podaj nowe minimalne `n` i wyjaśnij różnicę między pokryciem a ufnością.
4. Czy te obliczenia bez wartości odczytów podają już granicę liczbową?

Maksymalnie 8 pkt. Źródło: [California Water Boards, §10.1](https://water.waterboards.ca.gov/water_issues/programs/tmdl/docs/303d_policydocs/273.pdf). Przykładowe wymagania nie są kryteriami klinicznymi.
