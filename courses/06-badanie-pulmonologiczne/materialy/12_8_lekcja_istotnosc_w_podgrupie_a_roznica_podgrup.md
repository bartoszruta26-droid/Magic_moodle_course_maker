# 12.8. Wyniki w podgrupach a różnica pomiędzy nimi

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Przedział obejmujący zero a twierdzenie o braku różnicy](12_8_lekcja_przedzial_a_brak_roznicy.md).

## Cel

Odczytasz dwie pary oszacowań i odróżnisz pytanie „jaki jest wynik w tej podgrupie?” od pytania „czy wyniki rzeczywiście różnią się między podgrupami?”.

## Teoria

Każdy przedział dla podgrupy porównuje jej własne oszacowanie z wartością oznaczającą brak różnicy. Jeżeli w jednej podgrupie przedział omija zero, a w drugiej je obejmuje, nie oznacza to automatycznie, że podgrupy różnią się między sobą. Jedno oszacowanie może być po prostu mniej precyzyjne.

Żeby ocenić różnicę między grupami, szukaj **bezpośredniego porównania efektów**, na przykład oszacowania interakcji i jego przedziału. Możesz obliczyć różnicę samych oszacowań, ale nie odtwarzaj przedziału tej różnicy przez odejmowanie końców dwóch osobnych przedziałów. Najpierw sprawdź, czy obie podgrupy oceniono na tej samej skali i względem tego samego porównania.

## Rozwiązany przykład

W fikcyjnym projekcie edukacyjnym oceniono zmianę punktów w zadaniu o dokumentacji. Każdy wiersz porównuje dwie metody nauki w danej podgrupie.

| Podgrupa | Oszacowanie różnicy | Przedział 95% |
|---|---:|---|
| A | +4 punkty | od +1 do +7 |
| B | +4 punkty | od −2 do +10 |

W A przedział nie obejmuje zera, w B obejmuje. W obu wierszach oszacowanie wynosi jednak +4 punkty. Różnica oszacowań A − B to **0 punktów**; raport nie podaje przedziału dla tej różnicy. Napisz: „Oszacowania mają tę samą wartość, lecz drugie ma szerszy przedział. Raport nie pozwala potwierdzić ani różnicy między podgrupami, ani równoważności”.

## Zadanie do samodzielnego wykonania

W drugim fikcyjnym raporcie oszacowanie dla A wynosi **+3 punkty** (od +1 do +5), a dla B **−1 punkt** (od −4 do +2). Osobna analiza bezpośrednia podaje A − B = **+4 punkty** z przedziałem 95% **od −2 do +10**.

1. Oblicz różnicę oszacowań i wskaż, który przedział odpowiada na pytanie o różnicę między podgrupami.
2. Oceń zdanie: „Metoda na pewno daje inny wynik w A i B, bo przedział tylko jednej podgrupy obejmuje zero”.
3. Co można byłoby napisać, gdyby raport nie podał żadnego przedziału dla A − B?

## Odpowiedź i uzasadnienie

1. **3 − (−1) = +4 punkty**. Do porównania podgrup służy przedział bezpośredni, od −2 do +10.
2. Zdanie jest nieuzasadnione. Przedział dla różnicy podgrup zawiera zero i pozwala także na wartości obu znaków. Nie przesądza różnicy ani nie dowodzi równości.
3. „Oszacowania różnią się o 4 punkty, ale raport nie podaje niepewności bezpośredniego porównania”. Wniosku nie zastępuje się porównaniem dwóch oddzielnych ocen istotności.

Wszystkie liczby są fikcyjne. Lekcja uczy czytania wyników, nie decyzji o leczeniu.

Źródło: [Cochrane Handbook, rozdział 10, §10.11: analizy podgrup i interakcje](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10).
