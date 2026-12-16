# 4.12. Interpolacja przesunięcia a pomiar pośredni

Ćwiczenie z jakości dokumentacji. Dane dotyczą fikcyjnego rejestru szkoleniowego; bez wyników badań i decyzji klinicznych. Dodatnie przesunięcie oznacza, że zegar rejestru wyprzedza zegar odniesienia.

| Czas odniesienia | Zaobserwowane przesunięcie |
| --- | ---: |
| 09:00 | +3 s |
| 09:20 | +7 s |

## Zadanie

1. Jakie przesunięcie wypadnie o 09:10 po interpolacji liniowej? Czy zostało ono zmierzone?
2. Odnaleziono niezależny zapis kontroli o 09:10: +8 s. Co to zmienia?
3. Czy z pomiarów o 09:00 i 09:20 wynika, że przez całe 20 minut przesunięcie mieściło się w granicach od +3 do +7 s?

## Klucz

1. Przy założeniu liniowej zmiany: +3 s + połowa z 4 s = **+5 s**. To oszacowanie, nie odczyt o 09:10.
2. Dla tej chwili zapis kontroli wskazuje +8 s, czyli o 3 s więcej od oszacowania. Przy danych traktowanych w ćwiczeniu jako dokładne model liniowy nie odtwarza trzech punktów. Nie kasuj dwóch wcześniejszych zapisów ani nie zakładaj teraz stałego +8 s.
3. Nie. Dwa pomiary na końcach nie ustalają granic pośrednich; +8 s w przykładzie pokazuje, jak można wyjść poza ten zakres. Nawet trzeci pomiar nie ustala wartości dla wszystkich chwil.

W raporcie oznacz czas, źródło i to, czy liczba jest obserwacją, czy wynikiem modelu. Nie przedstawiaj oszacowania ani zakresu z dwóch punktów jako potwierdzonej dokładności całego rejestru.
