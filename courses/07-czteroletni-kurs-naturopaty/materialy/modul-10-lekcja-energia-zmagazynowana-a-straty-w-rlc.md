# Moduł 10. Straty w obwodzie RLC a zmagazynowana energia

**Cel:** oblicz chwilową moc wydzielaną w oporniku i wyjaśnij, dlaczego prąd równy zero w jednej chwili nie oznacza zerowej energii obwodu.

## Teoria

W idealnym obwodzie LC energia przechodzi między kondensatorem i cewką. W szeregowym RLC bez zasilania opornik dodatkowo zamienia część energii elektrycznej na ciepło. Chwilowa moc wydzielana w oporniku to **P = I²R**. Znak prądu nie zmienia tej mocy: zarówno dodatni, jak i ujemny prąd ogrzewa opornik. Spadek sumy energii zgromadzonej w cewce i kondensatorze ma w tej chwili tempo P. W opisanym obwodzie nie dopływa energia ze źródła.

## Rozwiązany przykład

W modelu na papierze R = 3 Ω. Porównujemy trzy odczyty chwilowe, nie budujemy obwodu.

| Prąd I | Moc wydzielana w R |
| ---: | ---: |
| 0 A | 0 W |
| +2 A | 12 W |
| −2 A | 12 W |

Przy 0 A moc jest chwilowo zerowa. Jeżeli kondensator ma w tym samym momencie niezerowy ładunek, nadal przechowuje energię elektryczną. Nie można z jednego odczytu prądu wnioskować, że obwód nie zgromadził energii.

## Zadanie samodzielne

Dla R = 4 Ω policz moce przy +1 A, −2 A i 0 A. Ile razy rośnie chwilowa moc pomiędzy pierwszym i drugim odczytem? Czy z tych trzech odczytów, bez czasu i przebiegu pomiędzy nimi, można obliczyć całe ciepło wydzielone w oporniku?

## Odpowiedź i uzasadnienie

Moce wynoszą odpowiednio **4 W, 16 W i 0 W**. Dwukrotny wzrost wartości bezwzględnej prądu daje czterokrotny wzrost mocy przy tym samym oporze. Trzy osobne wartości chwilowe nie wystarczają do obliczenia energii w dżulach: potrzebny jest czas i przebieg mocy pomiędzy odczytami.

## Źródło i zakres

[MIT OpenCourseWare, rozdział 11.6, bilans energii szeregowego obwodu RLC](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/chap11inductance.pdf#page=26). To rachunek na papierze, nie instrukcja pracy z urządzeniem ani analogia do dawkowania energii w zabiegach.
