# 1.3. Ekstrakcja równoległa przy różnych stężeniach dopływu

**Cel:** dobierz odpowiednie wagi dla dwóch równoległych torów, gdy stężenia wejściowe nie są takie same.

## Teoria

Ułamek ekstrakcji E mówi, jaka część sygnału wpływającego do **danego toru** jest w nim usuwana. Wygodnie liczyć w jednostkach sygnału na minutę: dopływ to przepływ Q pomnożony przez stężenie C, a ilość usuwana na minutę to Q × C × E. Łączny ułamek to suma usuwanych ilości podzielona przez sumę dopływających. Wagi są więc proporcjonalne do Q × C, nie do samego Q. Dopiero przy jednakowym C można skrócić obliczenie do [ważenia przepływami](1_3_lekcja_ekstrakcja_rownolegla_a_udzial_przeplywu.md).

## Rozwiązany przykład

W fikcyjnym modelu dwa osobne dopływy łączą się dopiero po przejściu przez tory A i B. Żaden tor nie wytwarza sygnału, a objętość płynu nie zmniejsza się.

| Tor | Przepływ (l/min) | Stężenie (j./l) | Ułamek usuwany | Dopływ (j./min) | Usunięto (j./min) |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 1 | 20 | 75% | 20 | 15 |
| B | 3 | 4 | 25% | 12 | 3 |

Z 32 j./min usunięto 18 j./min, czyli **56,25%**. Mimo mniejszego przepływu tor A dostał więcej jednostek sygnału niż B. Na wyjściu pozostaje 14 j./min, co po zmieszaniu w 4 l/min daje **3,5 j./l**.

## Zadanie samodzielne

Zmień stężenia wejściowe w obu torach na 8 j./l; nie zmieniaj przepływów ani ułamków ekstrakcji. Oblicz łączną ilość dopływającą na minutę, odsetek usuniętego sygnału i stężenie po połączeniu odpływów. Dlaczego odsetek zmienia się mimo takiego samego dopływu ogółem?

## Odpowiedź i uzasadnienie

Dopływy 8 i 24 j./min dają znów **32 j./min**. A usuwa 8 × 0,75 = 6 j./min, a B 24 × 0,25 = 6 j./min. Razem 12/32 = **37,5%**. Po połączeniu pozostaje 20 j./min przy 4 l/min, więc wynik to **5 j./l**. Ten sam dopływ ogółem jest teraz inaczej rozłożony: większa część trafia do toru o niższej ekstrakcji.

## Źródło i zakres

[Benet, Liu i Wolfe, równanie bilansu pojedynczego przepływu](https://pmc.ncbi.nlm.nih.gov/articles/PMC6364827/), równanie 3. Połączenie torów jest własnym przykładem dydaktycznym. To fikcyjny bilans jednego przejścia, nie opis konkretnego hormonu ani interpretacja wyniku osoby badanej.
