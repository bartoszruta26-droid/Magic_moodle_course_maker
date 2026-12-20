# 1.3. Usuwanie sygnału równoległymi torami: odsetek zależy od przepływu

**Cel:** oblicz odsetek sygnału usuniętego w jednym przejściu przez dwa równoległe tory o różnych przepływach.

## Teoria

Wyobraź sobie fikcyjny sygnał hormonalny niesiony przez ciecz. Dopływ rozdziela się na tory A i B, które potem się łączą. Oba dostają ciecz o tym samym stężeniu wejściowym. Każdy usuwa określoną część sygnału z **własnego dopływu**. Ciecz nie znika, a w torach nie powstaje nowy sygnał.

Jeśli Q oznacza przepływ (l/min), C stężenie wejściowe (j./l), a E ułamek ekstrakcji, to Q × C × E oznacza ilość usuwaną na minutę. Dodajemy usunięte ilości, nie odsetki. Przy jednakowym stężeniu wejściowym łączny ułamek ekstrakcji wynosi (Q_A × E_A + Q_B × E_B) / (Q_A + Q_B): to średnia ważona przepływami. Prosta średnia wystarcza przy równych przepływach. W układzie szeregowym natomiast tor B dostałby to, co pozostało po A, a nie osobną porcję dopływu.

## Rozwiązany przykład

Do obu torów wpływa ciecz o stężeniu 10 j./l. A usuwa 80% swojego dopływu, a B 20%.

| Tor | Przepływ (l/min) | Dopływ (j./min) | Usunięto (j./min) | Odpływ (j./min) |
| --- | ---: | ---: | ---: | ---: |
| A | 1 | 10 | 8 | 2 |
| B | 3 | 30 | 6 | 24 |
| Razem | 4 | 40 | 14 | 26 |

Usunięto 14/40 = **35%**, a nie (80% + 20%)/2 = 50%. Więcej sygnału trafiło do toru o mniejszej ekstrakcji. Po połączeniu odpływów stężenie wynosi 26/4 = 6,5 j./l.

## Zadanie samodzielne

Zamień przepływy: A dostaje 3 l/min, a B 1 l/min. Stężenie na wejściu i ułamki ekstrakcji pozostają takie same. Oblicz łączny odsetek usuniętego sygnału i stężenie po połączeniu odpływów. Dlaczego wynik się zmienił, choć ułamki ekstrakcji torów są te same?

## Odpowiedź i uzasadnienie

A usuwa 30 × 0,8 = 24 j./min, B usuwa 10 × 0,2 = 2 j./min. Razem usunięto 26/40 = **65%**. Pozostałe 14 j./min w przepływie 4 l/min daje **3,5 j./l**. Większa część dopływu przeszła teraz przez tor o większym ułamku ekstrakcji. Sprawdzenie bilansu: 26 + 14 = 40 j./min.

## Źródło i granice modelu

[Lekcja o dwóch torach szeregowych](1_3_lekcja_ekstrakcja_dwoch_etapow_a_wspolny_doplyw.md) pokazuje inny sposób liczenia. Bilans pojedynczego toru oparto na równaniu przepływu i różnicy stężeń w pracy [Benet, Liu i Wolfe, równanie 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6364827/). Układ dwóch torów i wszystkie liczby są przykładem dydaktycznym jednego przejścia, nie opisem konkretnego hormonu ani podstawą rozpoznania.
