# 4.1. Czy można uporządkować odczyty z dwóch raportów? (8 pkt)

**Cel:** oceń możliwe uporządkowanie liczb podanych z różną liczbą miejsc po przecinku.

**Teoria:** każdy zapis zaokrąglony do najbliższego kroku odpowiada zakresowi o szerokości jednego kroku. W tym ćwiczeniu nie występują wartości dokładnie w połowie kroku. Jeśli zakresy się przecinają, same zapisy mogą nie rozstrzygać kolejności wejść. Zakres zapisu nie jest niepewnością pomiaru.

**Rozwiązany przykład:** zapis 5 z krokiem 1 odpowiada liczbom między 4,5 a 5,5. Zapis 5,8 z krokiem 0,1 odpowiada liczbom między 5,75 a 5,85. Te przedziały są rozłączne. Pierwszy odczyt był mniejszy przy podanych założeniach.

## Zadanie

W fikcyjnej karcie kontroli odczytów, we wspólnych jednostkach, A = 12 z krokiem 1, B = 12,35 z krokiem 0,01, C = 12,8 z krokiem 0,1.

1. Podaj zakresy liczb zgodnych z A i B. (2 pkt)
2. Podaj dwie pary zgodne z tymi zapisami, po jednej dla A > B oraz A < B. (2 pkt)
3. Porównaj A i C. Podaj zakres C i rozstrzygnij, co można stwierdzić o wartości wejściowej. (2 pkt)
4. Kolega proponuje zaokrąglić B do jedności i obwieścić równość odczytów. Wskaż błąd oraz napisz, czy z zakresów zaokrąglenia można poznać niepewność przyrządu. (2 pkt)

[Źródło: NIST SP 811, dodatek B.7](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors).
