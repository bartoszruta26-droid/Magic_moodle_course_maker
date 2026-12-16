# Moduł 33. Ta sama etykieta, dwie reguły wyświetlania czasu

Fikcyjny model zegara warsztatowego. Surowe wartości są nieujemnymi całymi sekundami. Wyświetlacz Z zaokrągla do najbliższych 10 sekund, a w połowie w górę. Wyświetlacz O obcina do pełnych dziesiątek w dół. Oba pokazują „20 s”.

| Kolejność zapisów | Zakres pierwszej wartości | Zakres drugiej wartości | Druga minus pierwsza |
| --- | --- | --- | --- |
| Z, potem Z | 15–24 s | 15–24 s | od −9 do +9 s |
| Z, potem O | 15–24 s | 20–29 s | od −4 do +14 s |
| O, potem Z | 20–29 s | 15–24 s | od −14 do +4 s |

**Zadanie:** ułóż po jednej możliwej parze dla najmniejszej i największej zmiany w wierszach Z→O i O→Z. Czy zmiana kolejności ekranów zmienia rzeczywisty czas zapisów?

**Klucz:** dla Z→O: 24→20 oraz 15→29; dla O→Z: 29→15 oraz 20→24. Reguła wyświetlania nie zmienia surowej wartości. To, który ekran zastosowano do którego zapisu, zmienia zakres tego, co można odtworzyć z etykiet. W każdym wierszu wciąż możliwy jest spadek, wzrost i brak zmiany. Nie są to granice niepewności rzeczywistego zegara.

Zobacz też: [Etykieta czasu a granice zmiany](modul-33-etykieta-a-granice-roznicy.md).
