# 4.6. Ten sam najwyższy odczyt, inne pole w czasie

[Program kursu: diagnostyka osi podwzgórze–przysadka–nadnercza](../course.md#46-diagnostyka-osi-podwzgórzeprzysadkanadnercza) · zadanie oceniane · 8 punktów

**Cel:** oszacujesz pole pod fikcyjną krzywą w określonym oknie i odróżnisz je od najwyższego odczytu.

## Teoria

Najwyższy zarejestrowany odczyt to jedna liczba z szeregu. Przybliżone pole pod wykresem zależy także od wartości na pozostałych odcinkach i czasu ich trwania. W metodzie trapezów mnożysz średnią dwóch sąsiednich odczytów przez dzielący je czas, a potem sumujesz pola. Przez to jednostką jest jednostka odczytu razy jednostka czasu. Zakładamy proste odcinki między punktami, ale nie twierdzimy, że rzeczywisty przebieg był prosty.

## Rozwiązany przykład

W chwilach 0, 1, 3 min zapisano 2, 8, 4 jednostki. Najwyższy odczyt to 8. Pole z pierwszego odcinka to (2+8)/2 × 1 = 5, a z drugiego (8+4)/2 × 2 = 12. Łącznie **17 jednostek·min** w oknie 0–3 min.

## Zadanie

| Czas (min) | 0 | 2 | 4 |
|---|---:|---:|---:|
| A (jedn.) | 2 | 8 | 2 |
| B (jedn.) | 6 | 8 | 6 |

1. Podaj najwyższy odczyt A i B i wskaż, czy można na tej podstawie wybrać krzywą z większym polem.
2. Oblicz po dwa pola trapezów i całkowite pole obu przebiegów. Podaj jednostkę.
3. W kopii raportu B utracono znacznik czasu ostatniego odczytu. Czy nadal można bez dodatkowych założeń policzyć pole B w oknie 0–4 min? Uzasadnij.
4. Czy wyższe pole samo dowodzi wyższego rzeczywistego szczytu albo rozpoznania?

## Klucz i punktacja

- **2 pkt:** oba maksymalne odczyty to 8 jednostek; nie rozstrzygają o polu.
- **2 pkt:** w A pola to 10 i 10; suma **20 jednostek·min**.
- **2 pkt:** w B pola to 14 i 14; suma **28 jednostek·min**.
- **1 pkt:** nie. Nie znamy szerokości drugiego trapezu, ani tego, czy ostatni odczyt przypada przy końcu okna. Nie podstawiamy 4 min z innego zapisu.
- **1 pkt:** nie. Większe pole może wynikać z wyższych odczytów poza maksimum lub z innego przebiegu w czasie. Oba szeregi mają tu ten sam najwyższy odczyt, a dane nie są kryteriami rozpoznania.

Źródło metody trapezów: [FDA, omówienie parametrów z krzywej stężenie–czas](https://www.fda.gov/media/70115/download#page=16). Wartości są umowne i nie opisują żadnej procedury diagnostycznej.
