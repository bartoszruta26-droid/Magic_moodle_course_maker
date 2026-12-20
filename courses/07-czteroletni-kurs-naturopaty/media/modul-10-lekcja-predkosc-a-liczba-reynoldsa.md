# Moduł 10. Ta sama prędkość nie oznacza tej samej liczby Reynoldsa

**Cel:** obliczysz liczbę Reynoldsa w papierowym modelu rurki i wskażesz, co oprócz prędkości zmienia jej wartość.

## Teoria

Przepływ zależy od bezwładności płynu i od działania lepkości. Liczba Reynoldsa **Re = ρvD/μ** porównuje znaczenie tych efektów. W modelu prostej okrągłej rurki `ρ` to gęstość cieczy, `v` średnia prędkość, `D` **średnica wewnętrzna**, a `μ` lepkość dynamiczna. To liczba bez jednostki. Przy pozostałych danych bez zmian podwojenie prędkości lub średnicy podwaja Re; podwojenie lepkości zmniejsza Re o połowę. Nie wynika z tego, że w rzeczywistym układzie o stałym napędzie po zmianie średnicy prędkość zostanie taka sama. W zadaniach wartości prędkości są już podane.

## Przykład rozwiązany

W fikcyjnym modelu A gęstość wynosi **1000 kg/m³**, prędkość **0,20 m/s**, średnica **0,010 m**, a lepkość **0,002 Pa·s**. Mamy `Re = 1000 × 0,20 × 0,010 ÷ 0,002 = 1000`. W modelu B prędkość jest taka sama, ale średnica wynosi **0,020 m**. Wynik to **2000**. Stosunek prędkości wynosi 1, lecz stosunek liczb Reynoldsa wynosi 2, bo różnią się średnice.

## Ćwiczenie samodzielne

Zachowaj gęstość **1000 kg/m³**. Oblicz Re dla obu modeli i odpowiedz: czy większa prędkość wystarczyła tu do uzyskania większego Re?

| Model | Prędkość | Średnica wewnętrzna | Lepkość |
| --- | ---: | ---: | ---: |
| C | 0,50 m/s | 4 mm | 0,004 Pa·s |
| D | 0,25 m/s | 8 mm | 0,002 Pa·s |

Następnie odpowiedz, jak zmieniłoby się Re w D, gdyby tylko lepkość wzrosła do **0,004 Pa·s**, przy tej samej prędkości i średnicy.

## Odpowiedź i uzasadnienie

- **C:** 4 mm = 0,004 m, więc `Re = 1000 × 0,50 × 0,004 ÷ 0,004 = 500`.
- **D:** 8 mm = 0,008 m, więc `Re = 1000 × 0,25 × 0,008 ÷ 0,002 = 1000`. Prędkość w C jest większa, ale to D ma większe Re: iloczyn prędkości i średnicy jest w obu modelach równy, a lepkość w D jest mniejsza.
- **D przy większej lepkości:** **500**, ponieważ tylko mianownik się podwoił.

To rachunek w modelu. Nie wyznacza granicy dla przepływu w organizmie i nie pozwala interpretować wyniku u konkretnej osoby.

- [Program kursu: moduł 10](../course.md)
- [NASA Glenn: liczba Reynoldsa jako parametr podobieństwa przepływów](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/similarity-parameters/)
