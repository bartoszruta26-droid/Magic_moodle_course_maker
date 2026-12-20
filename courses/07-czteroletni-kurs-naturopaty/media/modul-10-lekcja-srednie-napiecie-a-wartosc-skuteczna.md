# Moduł 10. Średnie napięcie a wartość skuteczna

**Cel:** policzysz wartość skuteczną napięcia w prostym modelu i wyjaśnisz, dlaczego średnia równa zeru nie oznacza zerowej mocy na oporniku.

## Teoria

Średnia arytmetyczna napięcia uwzględnia znak. Dodatnie i ujemne fragmenty mogą się w niej znosić. Wartość skuteczna (RMS) to pierwiastek ze średniej kwadratów napięcia. Dla przedziałów o jednakowym czasie każdy kwadrat ma taką samą wagę. Na idealnym oporniku moc chwilowa to U²/R, więc średnia moc wynosi U²_RMS/R. Zmiana znaku napięcia nie zmienia chwilowej mocy na oporniku. Nie oznacza to, że dwa sygnały o tym samym RMS są równoważne dla człowieka albo innego obciążenia.

## Rozwiązany przykład

W modelu opornik ma 8 Ω, a napięcie przez połowę okresu wynosi +2 V i przez drugą −2 V. Średnia to **0 V**, RMS to **√[(4 + 4)/2] = 2 V**, a średnia moc **2²/8 = 0,5 W**. Stałe 0 V również ma średnią 0 V, ale RMS i moc są zerowe.

## Zrób samodzielnie

Na tym samym modelowym oporniku porównaj dwa przebiegi. Wartości w każdym wierszu trwają jednakowo długo.

| Przebieg | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| A | +4 V | −4 V | +4 V | −4 V |
| B | +4 V | 0 V | −4 V | 0 V |

Policz średnią arytmetyczną, RMS i średnią moc obu przebiegów. Czy takie samo napięcie szczytowe i taka sama średnia arytmetyczna wystarczą, by moc była równa?

### Odpowiedź i uzasadnienie

Obie średnie to **0 V**. Dla A średnia kwadratów to **16 V²**, RMS **4 V**, moc **2 W**. Dla B średnia kwadratów to **8 V²**, RMS **√8 V ≈ 2,83 V**, moc **1 W**. Oba przebiegi mają szczyt 4 V, lecz B spędza połowę okresu na zerze. Kwadraty w zerowych odcinkach nie dodają mocy.

To rachunek na papierze, nie instrukcja pracy z urządzeniem ani stosowania prądu na ciele. Źródło: [OpenStax, University Physics, §15.4 Power in an AC Circuit](https://openstax.org/books/university-physics-volume-2/pages/15-4-power-in-an-ac-circuit).
