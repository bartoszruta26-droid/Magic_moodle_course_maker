# Moduł 72 — Dwa pliki nie rozstrzygają liczby kart

**Rok III · Fikcyjna karta oceny raportu warsztatowego.** W zestawie jest 11 bezspornych kart, w tym 7 zaliczonych. Wiadomo, że nie obejmują żadnego z dwóch nowych plików. Plik P podaje „zaliczono”, plik Q podaje „nie zaliczono”. Oba mają tę samą roboczą etykietę K, lecz eksport nie zawiera trwałych identyfikatorów kart ani powiązań między wersjami. Raport ma liczyć tylko aktualne wersje kart właściwego okresu.

| Co później potwierdzono? | Które oceny doliczyć? | Wynik |
|---|---|---|
| Q jest aktualną korektą P dla jednej karty z tego okresu. | Jedno niezaliczenie z Q. | 7/12 |
| P i Q dotyczą dwóch różnych kart z tego okresu; obie wersje są aktualne. | Jedno zaliczenie i jedno niezaliczenie. | 8/13 |
| P jest aktualną kartą z tego okresu, a Q dotyczy innego okresu. | Jedno zaliczenie z P. | 8/12 |

**Zadanie.** Dziennik audytu gwarantuje, że prawdziwy jest dokładnie jeden z tych trzech wariantów, ale nie mówi który. Co można podać, zamiast wybrać wygodny mianownik?

**Klucz:** podaj trzy pary **(7,12), (8,13), (8,12)**, wskazując źródło niepewności. Nie łącz dowolnie licznika z mianownikiem: 7/13 nie wynika z żadnego wariantu. Zgodność etykiety K nie dowodzi wspólnej karty, a rozbieżność ocen nie dowodzi dwóch obserwacji. Ustal oddzielnie tożsamość karty, aktualność wersji i okres.

Zobacz też: [Jak odróżnić odzyskaną kartę od kopii](modul-72-odzyskana-karta-a-duplikat.md).
