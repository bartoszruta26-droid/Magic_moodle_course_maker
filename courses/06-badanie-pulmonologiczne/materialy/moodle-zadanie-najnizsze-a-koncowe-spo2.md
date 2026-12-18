# Zadanie Moodle · Najniższe zarejestrowane SpO₂ a odczyt na końcu

[Powiązanie: moduł 4.7, próby wysiłkowe i testy funkcjonalne](../course.md#47-próby-wysiłkowe-i-testy-funkcjonalne) · 12–15 min · 8 pkt · Zadanie otwarte do ręcznej oceny.

**Cel:** wyznaczyć najniższą dostępną wartość i wartość końcową w fikcyjnych zapisach oraz umieć oznaczyć ograniczenie niepełnych danych.

## Teoria i przykład

Odczyt końcowy dotyczy jednego określonego momentu. Najniższa zarejestrowana wartość dotyczy całego dostępnego przebiegu, więc może wypaść wcześniej. Gdy w środku rejestracji jest luka, możemy podać minimum z dostępnych odczytów, ale nie znamy najniższego wskazania w brakującym okresie.

**Przykład:** na uproszczonej osi czasu fikcyjna seria pokazuje 97%, 93% i 96% na końcu. Minimum z zapisanych odczytów to **93%**, odczyt końcowy to **96%**. Odczyt końcowy jest wyższy o **3 punkty procentowe**. Z samej liczby 96% nie dałoby się odtworzyć minimum.

## Zadanie

W fikcyjnych raportach poniżej liczby oznaczają odczyty dostępne w ćwiczeniu. „Brak zapisu” oznacza, że w tym fragmencie nie ma żadnych danych. Nie przeprowadzaj próby na osobie.

| Raport | Początek | Punkt 1 | Punkt 2 | Zakończenie |
| --- | ---: | ---: | ---: | ---: |
| A | 98% | 94% | 92% | 96% |
| B | 98% | 97% | 97% | 96% |
| C | 98% | 95% | brak zapisu | 96% |

1. Dla A i B podaj najniższą zapisaną wartość, odczyt końcowy i różnicę „końcowy minus najniższy”. Podaj jednostkę różnicy.
2. Czy zgodne wyniki końcowe w A i B pozwalają stwierdzić, że przebiegi były takie same? Uzasadnij.
3. Dla C podaj najniższy dostępny odczyt i odczyt końcowy. Napisz jedno zdanie, które nie ukrywa luki ani nie imputuje brakującego wyniku.

## Klucz i punktacja

| Kryterium | Odpowiedź | Punkty |
| --- | --- | ---: |
| A: minimum, końcowy, różnica | 92%; 96%; 4 punkty procentowe. | 3, po 1 za każdy element |
| B: minimum, końcowy, różnica | 96%; 96%; 0 punktów procentowych. | 3, po 1 za każdy element |
| Wniosek A–B | Nie: oba kończą się na 96%, ale mają różne minima. | 1 za poprawny wniosek z porównaniem |
| C: zapis z ograniczeniem | „Najniższy z dostępnych odczytów 95%, końcowy 96%; brak zapisu w punkcie 2 nie pozwala ustalić minimum całego przebiegu”. | 1 za oba wyniki i ograniczenie |

Źródło: [standard techniczny ERS/ATS dotyczący terenowych prób marszu](https://publications.ersnet.org/content/erj/44/6/1428/). Przykładowe liczby służą wyłącznie do nauki zapisu i nie są progami postępowania.
