# 4.12 — Niezmiennik pod wspólną zmianą skali 🔍

**Samodzielny materiał formujący, nieoceniany.** Powiązanie z lekcją 4.12 „Dokumentacja i interpretacja wyników badań laboratoryjnych” dotyczy wyłącznie czytania matematycznych zapisów wraz z ich podstawą odniesienia. Wszystkie dane to fikcyjne liczby na kartach katalogu, nie wyniki badań, wielkości fizyczne ani informacje o osobach. Nie ustalamy zakresów referencyjnych, progów, klinicznych wskaźników z, parametrów urządzeń, procedur rzeczywistych, rozpoznania ani leczenia. Ćwiczenie nie uczy standaryzowania rzeczywistych wyników medycznych.

## Cel i organizacja

Po rozwiązaniu stacji uczestnik powinien potrafić:

- odróżnić zmianę zapisu liczbowego od zmiany relacji względem tego samego odniesienia;
- obliczyć abstrakcyjny iloraz odchylenia od średniej i odchylenia standardowego w zamkniętym katalogu;
- sprawdzić, kiedy wspólna dodatnia transformacja afiniczna zachowuje taki iloraz;
- wymienić założenia dotyczące skali oraz transformacji wszystkich elementów, w tym podstawy odniesienia;
- rozpoznać ograniczenie przy ujemnym mnożniku, zerowym rozrzucie i transformacji nieliniowej;
- przygotować notatkę, która odróżnia pomyłkę rachunkową od nieuzasadnionego połączenia dwóch skal lub dwóch katalogów.

Pracuj na podanych tabelach i kartce. Każdy zapis dotyczy wyłącznie abstrakcyjnego papierowego modelu bez jednostek fizycznych. Po wykonaniu stacji zajrzyj do osobnego klucza. Nie ma punktów ani progu zaliczenia; celem jest wyjaśnienie zależności własnymi słowami. Można wykorzystać wersję tekstową i pominąć ruchomy obraz.

## Co pozostaje niezmienne?

Wyobraź sobie katalog z osią liczbową. Na tej osi zapisano położenie interesującego nas znacznika x oraz dwa parametry samego katalogu: jego średnią m i odchylenie standardowe s. Umownie definiujemy w papierowym zadaniu q=(x−m)/s, jeśli s jest dodatnie. Liczba q mówi, jaką wielokrotnością rozrzutu katalogu jest podpisane odchylenie x od jego średniej. Nie przypisujemy jej znaczenia prawdopodobieństwa, centylu, jakości ani oceny osoby. To wzór statystyczny stosowany tutaj jako relacja matematyczna. Nie zakładamy rozkładu normalnego i nie wyznaczamy żadnych progów.

Jeżeli każdy zapis x zamienimy według tego samego wzoru x'=a·x+b, gdzie a jest dodatnie, wtedy średnia całego przekształconego katalogu wynosi m'=a·m+b, a odchylenie standardowe s'=a·s. Człon przesunięcia b znika, kiedy odejmujemy nową średnią. Mnożnik a skraca się w ilorazie. Stąd q'=(x'−m')/s'=q. To niezmiennik przy określonej regule przekształcenia. Nie oznacza, że same x, m lub s są niezmienne. Gdy a jest ujemne, zachowujemy bezwzględną wielkość odchylenia standardowego (s'=|a|s), więc znak ilorazu się odwraca. Przypadek a=0 powoduje, że wszystkie wartości redukują się do tej samej liczby i s'=0; iloraz nie jest określony.

Zastosowanie wzoru tylko do x lub tylko do podanych parametrów katalogu nie zachowuje niezmiennika. Wtedy powstają liczby odnoszące się do różnych skal. Nie można nazwać ich zgodnymi przez dodanie nowej etykiety. Równie ważna jest przynależność do tego samego katalogu: jeżeli inny zbiór posiada tę samą średnią, ale inne odchylenie standardowe, to ten sam x może mieć inne q. I odwrotnie, równe q nie dowodzą, że dwie surowe liczby są identyczne lub że pochodzą z identycznego zbioru. 

Nie każda rosnąca transformacja jest afiniczna. Jeśli zamienimy nieujemne liczby na ich kwadraty, kolejność się zachowuje, ale odstępy na osi zmienią się w różny sposób. Nie mamy wówczas powyższego dowodu zachowania q. Właśnie dlatego w opisie zmiany skali należy nazwać rodzaj transformacji, a nie tylko napisać „przeliczono”. Nie wykonujemy żadnej transformacji realnego wyniku.

![Mapa czterech elementów: wartość, średnia, rozrzut, iloraz](4_12_praktyka_niezmiennik_zmiany_skali.svg)

[Mapa interaktywna H5P](../h5p/4_12_praktyka_niezmiennik_zmiany_skali.h5p) przedstawia cztery odkrywane pola, kolejne etapy, animację i trzy pytania z feedback. Tekstowy odpowiednik pozwala całkowicie pominąć animację. Nie zweryfikowano importu ani renderu Moodle.

```mermaid
flowchart LR
A["x → ax+b"] --> D["(x'−m')/s'"]
B["m → am+b"] --> D
C["s → |a|s"] --> D
D --> E["Przy a>0: q'=q"]
```

Alternatywa: wszystkie wartości wraz z ich średnią przekształcamy tą samą funkcją; rozrzut mnożymy przez moduł współczynnika. Gdy współczynnik jest dodatni i rozrzut nie znika, iloraz pozostaje ten sam.

## Rozwiązany przykład

W katalogu A zadano m=8 i s=2; wybrany abstrakcyjny wpis x=12. Wtedy q=(12−8)/2=2. W nowej skali a=3, b=5. Zapis x' wynosi 41, średnia katalogu m'=29, a s'=6. Różnica x'−m'=12, czyli trzy razy więcej niż wcześniej. Iloraz wynosi jednak 12/6=2, tak samo jak na pierwotnej osi. 

Nie oznacza to, że 41=12 ani że rozrzut 6=2. Te liczby są różne, lecz relacja względem wspólnego katalogu pozostaje taka sama. Jeśli ktoś przekształci jedynie x, pozostawi m=8 i s=2, otrzyma (41−8)/2=16,5. Rachunek jest liczbowo wykonalny, ale nie opisuje spójnej relacji do katalogu A w żadnej z dwóch podanych skal. Dlatego nie wolno ogłaszać zmiany właściwości obiektu na podstawie tak zmieszanego zapisu. 

## Stacje praktyczne

### Stacja 1. Przesunięcie i mnożenie

Katalog K: m=10, s=4, x=18. Przygotowano trzy odmienne zapisy tej samej tablicy: K1 przesuwa wszystkie wartości o 7; K2 mnoży wszystkie przez 2; K3 stosuje wspólnie x'=2x+7. Zapisz tabelę z x, m, s, różnicą oraz q w czterech wersjach.

Rozstrzygnij, które z tych wielkości zachowały się w każdej wersji. Wyjaśnij różnicę między przesunięciem a rozciągnięciem osi, nie przypisując żadnemu z nich zmiany właściwości rzeczywistych. Wymyśl jeszcze jedną dodatnią transformację afiniczną i oblicz jej wyniki. Sprawdź, czy q pozostało takie samo, a następnie uzasadnij to nie tylko rachunkiem dla jednej liczby, lecz przez wskazanie wspólnej reguły.

### Stacja 2. Błędne połączenie skal

Katalog L: m=6, s=2, x=10. Druga skala jest opisana funkcją x'=4x−3. Redaktor przeliczył x, ale pozostawił pierwotne informacje o średniej i rozrzucie. W innej wersji redaktor przeliczył średnią i x, lecz nie rozrzut.

Oblicz q dla oryginalnego katalogu, poprawnie przekształconej wersji i obu błędnych połączeń skal. Przygotuj tabelę z nagłówkiem każdego pola, zaznaczając starą lub nową skalę. Napisz dwa zdania korygujące interpretację redaktora. Wyjaśnij, dlaczego poprawny arytmetyczny rachunek nie czyni niespójnego zapisu interpretowalnym. Nie modyfikuj oryginalnego wiersza w ramach zadania.

### Stacja 3. Odwrócenie zwrotu

Katalog M: m=8, s=2, x=10. Nowa funkcja to x'=20−x. Oblicz m', s', x' i q'. Porównaj znak oraz bezwzględną wartość q z pierwotnym zapisem. Następnie przygotuj jeszcze jedną transformację z ujemnym mnożnikiem różnym od minus jeden, np. x'=30−3x, i powtórz obliczenia.

Wyjaśnij, co stało się z porządkiem dwóch różnych wartości na osi, gdy mnożnik jest ujemny. Nie pozwól, aby ujemny mnożnik doprowadził do zapisu ujemnego odchylenia standardowego. Narysuj dwie odwrócone osie i zaznacz na obu odpowiednią średnią oraz x. Zakończ zdaniem o warunku dodatniego mnożnika w twierdzeniu o niezmienniku.

### Stacja 4. Nieliniowa relabelizacja

Cały katalog N zawiera cztery równoważne liczby 1,2,3,4; x jest liczbą 4. Oblicz średnią i odchylenie standardowe całego katalogu z definicji (średnia kwadratów odchyleń, następnie pierwiastek). Potem utwórz nowy katalog, zastępując każdą liczbę jej kwadratem. Oblicz nową średnią, nowe odchylenie standardowe i q dla liczby odpowiadającej dawnej liczbie 4.

Porównaj kolejność obu list, stosunki odstępów pomiędzy kolejnymi kartami i otrzymane q. Czy fakt, że kolejność została zachowana, wystarczy do wykazania niezmiennika? Uzasadnij odpowiedź na podstawie swoich obliczeń. Nie interpretuj modelu jako przeliczenia jakiejkolwiek fizycznej lub biologicznej wielkości.

### Stacja 5. Brak lub zerowy rozrzut

Katalog O1 zawiera trzy równe wartości 5,5,5. Katalog O2 opisano wyłącznie informacją m=5, x=5, bez s. Katalog O3 ma m=5, s=2, x=5. Katalog O4 ma te same parametry co O3, ale wszystkie wpisy przekształca według reguły x'=9 (mnożnik zero).

Dla każdej karty ustal, czy q można obliczyć, a jeśli tak, podaj wartość. Rozróżnij zero jako ustaloną wartość ilorazu od dzielenia przez zero i nieustalonego mianownika. Wykaż, dlaczego O2 mogłoby dawać zero albo nieokreślony iloraz zależnie od s. Narysuj tabelę z opisem przyczyny zamiast jednolitego symbolu zera. Nie uzupełniaj nieznanego s domysłem.

### Stacja 6. Dwa katalogi i notatka

P: m=10, s=2, x=12. Q: m=20, s=4, x=24. R: m=10, s=5, x=12. Autor raportu twierdzi, że P i Q pochodzą z identycznego katalogu przeliczonego na drugą skalę, ponieważ mają takie samo q. Według niego P i R także powinny mieć taki sam q, gdyż x oraz m są równe.

Oblicz q dla trzech wpisów. Ustal, czy istnieje dodatnia transformacja afiniczna zgodna z podanymi trzema wielkościami P i Q. Wyjaśnij różnicę między istnieniem takiego przeliczenia dla trzech liczb a dowodem tożsamości pełnych katalogów. Podaj własną parę katalogów, w której ten sam x i m, ale inny s prowadzą do odmiennego q. Przygotuj trzyzdaniową notatkę nazwanego odniesienia i ograniczeń wniosku.

## Źródła i materiały uzupełniające

- OpenStax, [Statistics: Key Terms, rozdział 6](https://openstax.org/books/statistics/pages/6-key-terms), USA, EN; definicja standaryzowanego odchylenia.
- Penn State, [STAT 500: Probability Distributions](https://online.stat.psu.edu/stat500/Lesson03), §3.16, USA, EN; definicja z-score. Nie wykorzystujemy norm, rozkładów i zastosowań klinicznych.
- [Spreadsheets Tutorial: Standardizing data](https://www.youtube.com/watch?v=Xg54m8f5sJI), DataCamp, 22.04.2020, opis EN, region platformy niepotwierdzony.
- [z-Scores - Introductory Statistics](https://www.youtube.com/watch?v=d9fEVBWiVfI), Quantitative Specialists, 21.07.2014, opis EN, region niepotwierdzony.
- [Laboratorio de Estadística – Puntuaciones típicas](https://www.youtube.com/watch?v=M3PopoWeW5A), Jesús Soto, UCAM Universidad Católica de Murcia, Hiszpania, ES, 23.03.2020.

Metadane sprawdzono 27.12.2026; nagrań nie odtwarzano, prawa do kopiowania i dostępność regionalna niepotwierdzone. Odnośniki służą wyłącznie do nauki matematycznego pojęcia. Nie skopiowano filmu ani ilustracji; grafika i animacja w pakiecie autorskie.
