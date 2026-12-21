# 4.12. Rozrzut w obrębie serii a rozrzut wszystkich odczytów

**Cel:** rozdzielisz w fikcyjnym raporcie kontrolnym rozrzut wokół średniej własnej serii od różnic między średnimi serii.

## Teoria

Cztery odczyty z dwóch serii można porównać na dwa sposoby. Gdy odejmujesz od każdego odczytu średnią jego własnej serii, usuwasz różnice poziomu między seriami. Gdy odejmujesz średnią wszystkich odczytów, te różnice także wchodzą do obliczeń. Suma kwadratów odchyleń od średniej ogólnej jest sumą składnika wewnątrz serii i składnika między seriami. W drugim składniku każdą kwadratową różnicę średniej serii od średniej ogólnej mnożysz przez liczbę odczytów tej serii. To porównanie opisowe, nie reguła akceptacji wyniku.

## Rozwiązany przykład

W umownych jednostkach próbka kontrolna dała w serii A odczyty 9 i 11, a w B 13 i 15. Średnie serii to 10 i 14, a średnia ogólna to 12.
- Wewnątrz serii: kwadraty czterech odchyleń po 1 dają razem 4.
- Między seriami: po dwa odczyty na serię, więc 2 × (10 − 12)² + 2 × (14 − 12)² = 16.
- Łącznie: kwadraty odchyleń od 12 to 9, 1, 1, 9; suma 20 = 4 + 16.

Jeśli raport podaje zwykłe odchylenie standardowe z czterech liczb, wynosi ono √(20/3) ≈ 2,58. Odchylenie obliczone z połączonej zmienności **wewnątrz** serii to √(4/2) ≈ 1,41: po oszacowaniu dwóch średnich serii pozostają dwa stopnie swobody. Obie liczby mają inne znaczenie.

## Zadanie

Seria A pozostaje 9 i 11, a w B odczyty zmieniają się na 17 i 19. Oblicz nową średnią ogólną, sumy kwadratów wewnątrz serii i między seriami oraz oba odchylenia standardowe. Czy wzrost całkowitego rozrzutu dowodzi pogorszenia powtarzalności wewnątrz serii?

## Odpowiedź i uzasadnienie

Średnia ogólna to 14. Suma wewnątrz nadal wynosi 4. Między seriami jest 2 × (10 − 14)² + 2 × (18 − 14)² = 64. Suma łączna to 68, odchylenie łączne to √(68/3) ≈ 4,76, a wewnątrzserii √(4/2) ≈ 1,41. Zmieniło się położenie jednej serii, nie rozstęp odczytów w jej obrębie. Cztery fikcyjne pomiary nie wystarczają do oceny przyczyny przesunięcia ani do orzekania o jakości rzeczywistej metody.

Źródło metodyczne: [NIST, rozkład sum kwadratów w jednoczynnikowej analizie wariancji](https://www.itl.nist.gov/div898/handbook/prc/section4/prc431.htm).
