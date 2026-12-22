# Moduł 34 · Nierówne liczby powtórzeń nadają dniom różne wagi

**Cel:** oblicz wpływ wspólnego składnika dnia na średnią wszystkich odczytów, gdy dni mają różną liczbę odczytów.

## Teoria

W fikcyjnym modelu każdy odczyt ma niezależny rozrzut o standardowej niepewności `s`. Wszystkie odczyty z jednego dnia dzielą też ten sam losowy wpływ o standardowej niepewności `b`, a wpływy różnych dni są niezależne. Jeżeli liczysz zwykłą średnią z wszystkich `N` odczytów, udział dnia w wyniku to `w = liczba odczytów dnia / N`. Wpływ tego dnia na wariancję średniej wynosi `w² × b²`; dodajemy wkłady dni oraz `s²/N` od pojedynczych odczytów. Przy nierównych wagach nie można użyć `b² / liczba dni` dla średniej wszystkich odczytów. Taki składnik dzienny odpowiada równym wagom dni.

## Rozwiązany przykład

W dwóch fikcyjnych seriach mamy po 8 odczytów z dwóch dni oraz `s = b = 2` jednostki umowne. Rozrzut odczytów daje zawsze `4/8 = 0,50` jednostki kwadratowej.

| Odczyty w dniach | Wagi | Wkład dni do wariancji | Łączna niepewność standardowa |
|---|---|---:|---:|
| 4 i 4 | 1/2 i 1/2 | 4 × (1/4 + 1/4) = 2,00 | √2,50 ≈ 1,58 |
| 6 i 2 | 3/4 i 1/4 | 4 × (9/16 + 1/16) = 2,50 | √3,00 ≈ 1,73 |

Ta sama liczba zapisów i dni nie gwarantuje tej samej niepewności. Dzień z sześcioma odczytami przesuwa średnią silniej niż drugi dzień.

## Samodzielna praktyka

Masz 10 odczytów, `s = b = 2`. Porównaj układ 5+5 z układem 8+2. Oblicz łączne niepewności dla średniej wszystkich odczytów. Czy średnia z dwóch średnich dziennych byłaby tym samym obliczeniem w układzie 8+2?

### Odpowiedź i uzasadnienie

W 5+5: `u = √(4/10 + 4 × (0,5² + 0,5²)) = √2,40 ≈ 1,55`. W 8+2: `u = √(4/10 + 4 × (0,8² + 0,2²)) = √3,12 ≈ 1,77`. Przy średniej z dwóch średnich dziennych każdy dzień dostałby 1/2 zamiast 0,8 i 0,2. To inny sposób ważenia; nie wolno przenosić do niego składnika rozrzutu pojedynczych odczytów bez ponownego rachunku. To obliczenia dla podanego modelu, nie instrukcja doboru niepewności wyniku pacjenta.

Źródło reguły propagacji: [JCGM 100:2008 (GUM), sekcje 5.1–5.2](https://www.bipm.org/documents/20126/2071204/JCGM1002008E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6).
