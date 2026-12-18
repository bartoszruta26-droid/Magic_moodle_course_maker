# 5.6. Lekcja: suma zliczeń tła a liczba pikseli

**Cel:** w papierowym modelu obrazu przeliczysz sumę tła na liczbę pikseli obszaru ocenianego i wskażesz, kiedy brakuje informacji do takiego porównania.

## Teoria

Suma z większego pola może być większa tylko dlatego, że zawiera ono więcej pikseli. W uproszczonym modelu zakładamy równe pola pikseli i tło równomierne w obu obszarach. Dzielimy sumę z pola tła przez jego liczbę pikseli. Uzyskaną wartość na piksel mnożymy przez liczbę pikseli ocenianego pola, a dopiero potem odejmujemy od jego sumy. W rzeczywistym obrazie tło może nie być równomierne ani reprezentatywne. Tu model służy wyłącznie do nauki dobierania mianownika.

## Przykład rozwiązany

Pole A ma 6 pikseli i 90 umownych zliczeń. Osobne pole tła ma 3 piksele i 24 zliczenia. Tło daje średnio **24/3 = 8** zliczeń na piksel. Dla A odpowiada to **6 × 8 = 48**, więc po odjęciu w modelu zostaje **90 − 48 = 42**. Odjęcie wprost 24 dałoby 66 i porównywałoby pola o różnej liczbie pikseli.

## Ćwiczenie samodzielne

| Wariant | Pole oceniane | Pole tła |
| --- | --- | --- |
| B | 8 pikseli, suma 104 | 4 piksele, suma 36 |
| C | 5 pikseli, suma 55 | 10 pikseli, suma 80 |
| D | 5 pikseli, suma 55 | suma 40, brak liczby pikseli |

1. Oblicz średnią tła i wynik po odjęciu w B i C.
2. Oceń twierdzenie: „W C tło ma sumę 80, większą od 55, więc wynik po odjęciu musi być ujemny”.
3. Wskaż jedną brakującą informację, bez której nie można wykonać tego rachunku w D.

## Odpowiedź i uzasadnienie

1. **B:** 36/4 = 9 na piksel; 104 − 8 × 9 = **32**. **C:** 80/10 = 8 na piksel; 55 − 5 × 8 = **15**.
2. **Nie.** Suma 80 obejmuje dwa razy tyle pikseli co pole oceniane. Tło przeliczone na jego rozmiar to 40, nie 80.
3. Potrzebna jest **liczba pikseli pola tła** albo bezpośrednio podana średnia tła na piksel. Z samej sumy nie można ustalić średniej. Nie zastępuj nieznanego odejmowania zerem.

Nie używano obrazów pacjentów. Ćwiczenie nie jest procedurą analizy scyntygrafii i nie uzasadnia wniosków klinicznych.

- [Program kursu: rozdział 5.6](../course.md#56-scyntygrafia-i-diagnostyka-radioizotopowa)
- [IAEA, Quantitative Nuclear Medicine Imaging: Concepts, Requirements and Methods](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1605_web.pdf#page=38) (pojęcie tła na piksel).
