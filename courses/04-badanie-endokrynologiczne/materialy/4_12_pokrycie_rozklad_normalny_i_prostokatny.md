# 4.12. To samo 95% pokrycia, różne współczynniki

**Cel:** sprawdzisz, czy z podanego współczynnika można odczytać poziom pokrycia, i porównasz dwa przedziały zbudowane w różnych modelach.

## Teoria

Niepewność rozszerzona U to złożona niepewność standardowa u_c pomnożona przez współczynnik pokrycia k. W zapisie y ± U otrzymujesz granice przedziału. Aby przypisać mu poziom pokrycia, trzeba jeszcze znać model rozkładu i założenia użyte do wyznaczenia k. W idealnym modelu normalnym środkowe 95% odpowiada k ≈ 1,960. W idealnym modelu prostokątnym środkowe 95% odpowiada k = 0,95 × √3 ≈ 1,645: 95% szerokości zawiera 95% masy, bo gęstość jest stała.

## Rozwiązany przykład

Dwa fikcyjne raporty szkoleniowe dotyczą wyniku y = 10,00 i podają u_c = 0,50. Oba mają pokrycie 95% w zadeklarowanym modelu. W raporcie A (model normalny) U ≈ 0,980, więc granice to około 9,020 i 10,980. W raporcie B (model prostokątny) U ≈ 0,823, więc granice to około 9,177 i 10,823. Przedział B jest węższy, ale nie świadczy to o niższej u_c ani samo w sobie o lepszej metodzie. Różni się przyjęty rozkład.

## Samodzielna praktyka

Arkusz C pokazuje y = 20,00, u_c = 0,40 i k = 2, ale nie dokumentuje rozkładu. Wyznacz granice. Następnie ustal, jakie pokrycie miałby ten przedział w idealnym modelu normalnym i w idealnym modelu prostokątnym. Czy w wolnej rubryce arkusza można od razu wpisać „95%”?

## Odpowiedź i uzasadnienie

U = 0,80, więc granice to 19,20 i 20,80. W modelu normalnym k = 2 daje około 95,45%. W modelu prostokątnym połowa całej szerokości rozkładu to √3 × 0,40 ≈ 0,693. Ponieważ 0,80 jest większe od 0,693, przedział obejmuje cały idealny rozkład, czyli 100% **w tym modelu**, a nie 100% pewności w rzeczywistym badaniu. Bez udokumentowanych założeń nie wpisujemy 95%: opisujemy podane k i zaznaczamy, że poziomu pokrycia nie ustalono.

Źródło: [JCGM 100:2008 (GUM), § G.1.3 i tabela G.1](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6). Dane są fikcyjne; przedział niepewności nie jest przedziałem referencyjnym ani progiem klinicznym.
