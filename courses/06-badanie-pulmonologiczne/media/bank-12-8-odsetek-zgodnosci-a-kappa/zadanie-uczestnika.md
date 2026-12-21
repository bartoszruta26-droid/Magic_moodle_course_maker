# 12.8. Zgodność ocen: ten sam procent, inna kappa

**Cel:** policzyć zgodność dwóch niezależnych oznaczeń oraz wyjaśnić, co w obliczeniu zmienia częstość kategorii.

## Teoria i rozwiązany przykład

Dwie osoby niezależnie oznaczają te same fikcyjne zapisy szkoleniowe jako „czytelny” lub „do przeglądu”. Odsetek zgodności obserwowanej Pₒ to suma przekątnej tabeli podzielona przez liczbę zapisów. Zgodność oczekiwana Pₑ to suma iloczynów udziałów danej kategorii u obu oceniających. Kappa Cohena wynosi (Pₒ − Pₑ)/(1 − Pₑ). To korekta względem modelu opartego na rozkładach ocen, nie obliczenie poprawności ocen względem wzorca.

Przykład: wśród czterech zapisów są dwa zgodne „czytelny”, jeden zgodny „do przeglądu” i jeden zapis uznany za czytelny wyłącznie przez osobę A. Pₒ = 3/4. Udziały „czytelny” wynoszą 3/4 i 2/4, więc Pₑ = (3/4 × 2/4) + (1/4 × 2/4) = 1/2, a kappa = 1/2.

## Zadanie samodzielne (8 pkt)

Dwa zestawy zawierają po 100 fikcyjnych zapisów. Żaden nie ma rozstrzygnięcia wzorcowego.

| Zestaw | Obie: czytelny | Tylko A: czytelny | Tylko B: czytelny | Obie: do przeglądu |
|---|---:|---:|---:|---:|
| I | 40 | 10 | 10 | 40 |
| II | 80 | 10 | 10 | 0 |

1. Oblicz Pₒ dla obu zestawów.
2. Oblicz udziały obu kategorii u każdej osoby i Pₑ dla obu zestawów.
3. Oblicz kappę w obu zestawach. Podaj wyniki z dokładnością do dwóch miejsc.
4. Wyjaśnij różnicę w dwóch zdaniach. Czy z tabel można ustalić, która osoba częściej oznaczała zapis prawidłowo?

[Źródło metody: Jacob Cohen, 1960, A Coefficient of Agreement for Nominal Scales](https://doi.org/10.1177/001316446002000104). Ćwiczenie dotyczy metodologii dokumentacji, nie oceny pacjenta.
