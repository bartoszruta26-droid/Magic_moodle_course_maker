# Zadanie oceniane: tyle samo litrów, inne tempo

**Cel:** uczestnik oblicza objętość minutową w modelu oddychania, rozróżnia liczbę cykli od objętości i wskazuje, czego nie mierzy uproszczony model. To ćwiczenie rachunkowe z fizjologii. Nie wymaga zmiany sposobu oddychania ani badania człowieka.

## Teoria i przykład

W modelu przepływu całkowita objętość w jednostce czasu to liczba cykli w jednostce czasu pomnożona przez średnią objętość jednego cyklu. Przy 10 cyklach na minutę i 0,40 l w jednym cyklu daje to 4,0 l/min. Liczba cykli na minutę i litry na minutę opisują różne rzeczy.

Jeżeli zapis trwa pół minuty, 7 zarejestrowanych cykli oznacza tempo 14 cykli/min **w przeliczeniu z tego odcinka**, a nie pomiar 14 cykli w całej minucie.

## Zastosuj samodzielnie

Symulator podał liczbę pełnych cykli i średnią objętość jednego cyklu w każdym fikcyjnym przebiegu.

| Przebieg | Czas zapisu | Liczba cykli | Średnia objętość cyklu |
| --- | ---: | ---: | ---: |
| A | 60 s | 12 | 0,50 l |
| B | 60 s | 20 | 0,30 l |
| C | 30 s | 9 | 0,40 l |

1. Oblicz dla każdego przebiegu tempo w cyklach/min i objętość w l/min. Przy C zaznacz, że wynik jest przeliczeniem.
2. Wskaż parę o tej samej objętości minutowej mimo innej liczby cykli. Wyjaśnij wynik jednym zdaniem.
3. Na podstawie tabeli kolega twierdzi, że w A i B taka sama ilość tlenu trafiła do krwi. Wyjaśnij, dlaczego te dane nie pozwalają tego sprawdzić. Nie formułuj rozpoznania ani zaleceń.

## Klucz dla prowadzącego

- **A:** 12 cykli/min × 0,50 l = 6,0 l/min.
- **B:** 20 cykli/min × 0,30 l = 6,0 l/min.
- **C:** 9 / 0,5 = 18 cykli/min, a 18 × 0,40 l = 7,2 l/min w przeliczeniu. Bezpośrednio symulator zarejestrował 3,6 l przez 30 s.
- A i B dają tę samą całkowitą objętość w minutę: większa liczba cykli w B równoważy mniejszą objętość jednego cyklu.
- Tabela opisuje tylko przepływ symulowanego powietrza. Nie ma pomiaru wymiany gazowej ani ilości tlenu przechodzącego do krwi. Równa całkowita objętość nie pozwala obliczyć tych wielkości.

**Ocena (6 pkt):** po 1 pkt za każde poprawne przeliczenie z jednostkami (3 pkt, C wymaga zaznaczenia ekstrapolacji); 1 pkt za wskazanie A i B; 1 pkt za wyjaśnienie zależności między tempem a objętością cyklu; 1 pkt za rozróżnienie objętości od przepływu tlenu do krwi.
