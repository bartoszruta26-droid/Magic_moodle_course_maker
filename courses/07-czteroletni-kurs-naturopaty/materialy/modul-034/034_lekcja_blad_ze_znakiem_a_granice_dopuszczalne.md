# Moduł 34. Błąd wskazania a dopuszczalna granica błędu

**Cel:** obliczysz błąd ze znakiem i sprawdzisz jego położenie względem dwóch różnych granic w fikcyjnym przykładzie.

## Teoria

Błąd pomiaru to wartość zmierzona minus wartość odniesienia. Znak mówi, czy wskazanie jest wyższe, czy niższe od odniesienia. Największy dopuszczalny błąd to granica określona dla danego przyrządu lub pomiaru, a nie liczba stwierdzona w każdej próbie. Jeżeli specyfikacja podaje dwie niesymetryczne granice, nie zastępuj ich jedną wartością bezwzględną. W ćwiczeniu sprawdzamy tylko położenie obliczonego błędu; formalna ocena zgodności może wymagać niepewności i reguły decyzji.

Źródła: [JCGM VIM 2.16: błąd pomiaru](https://jcgm.bipm.org/vim/en/2.16.html) oraz [VIM 4.26: największy dopuszczalny błąd](https://jcgm.bipm.org/vim/en/4.26.html).

## Rozwiązany przykład

W fikcyjnym zadaniu masa odniesienia wynosi 100,0 g, a granice błędu to od −0,3 g do +0,5 g włącznie. Odczyt 100,4 g daje błąd +0,4 g, wewnątrz granic. Odczyt 99,6 g daje błąd −0,4 g, poza dolną granicą. Oba błędy są tej samej wielkości bezwzględnej, ale działają inne limity po obu stronach.

## Zadanie samodzielne

Zachowaj te same fikcyjne granice. Dla odniesienia 80,0 g rozpatrz wskazania A = 79,7 g, B = 80,5 g i C = 80,6 g. Policz błędy. Wskaż, które leżą na granicy, a które poza nią. Wyjaśnij, czy sama specyfikacja mówi, jaki rzeczywisty błąd wystąpi przy następnym pomiarze.

## Odpowiedź i uzasadnienie

A: −0,3 g, na dolnej granicy. B: +0,5 g, na górnej granicy. Oba mieszczą się w zapisanym przedziale, bo w przykładzie końce są włączne. C: +0,6 g, powyżej granicy. Specyfikacja mówi, ile wolno, nie ile następny pomiar rzeczywiście odbiegnie. Ten prosty rachunek nie zastępuje formalnej oceny przyrządu.
