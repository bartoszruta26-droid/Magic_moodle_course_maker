# 4.10 — Klucz i informacja zwrotna: średnia, mediana, źródło

Wyłącznie fikcyjne dane papierowych elementów w pudełkach. Nie jest to materiał egzaminacyjny, system oceny jakości rzeczywistych badań ani instrukcja podejmowania decyzji medycznych. Porównuj zapis liczb z właściwym ID i statusem źródła. Jeżeli otrzymałeś inny wynik, wróć do uporządkowanej listy, a dopiero potem sprawdź rachunek.

## Stanowisko 1 — Środek szeregu nie zależy od kolejności wpisania

| wariant | szereg rosnący | S | N | średnia | mediana |
|---|---|---:|---:|---:|---:|
| A | 1,3,5,7,8,12 | 36 | 6 | 6 | 6 |
| B | 3,5,7,8,12 | 35 | 5 | 7 | 7 |
| A2 | 1,3,5,7,8,42 | 66 | 6 | 11 | 6 |

W A pozycje środkowe to trzecia oraz czwarta, wartości 5 i 7, które dają (5+7)/2=6. N jest liczbą pudełek, a nie sumą wszystkich papierowych kwadratów. W B mamy pięć pudełek, mediana to trzecia pozycja, wartość 7. Sumę obliczamy 3+5+7+8+12=35. Różnica pomiędzy B i A polega na tym, że nie ma karty o wartości 1. Suma maleje o 1, ale przeciętna wzrasta o 1, bo zmniejszył się również mianownik. To dobry przykład sytuacji, w której intuicja oparta tylko na sumie nie wystarcza do porównania średnich.

A2 zachowuje wszystkie sześć ID, w tym to odpowiadające pierwotnej wartości 12. Zmiana 12→42 zwiększa sumę o 30, co podnosi średnią o 30/6=5. Mediana pozostaje 6, ponieważ zmieniono tylko najwyższą wartość i nadal jest najwyższa. Dla kontroli rachunku można zacząć od 36+30=66; nie trzeba powtarzać całego sumowania. Nie oznacza to, że zbiór się nie zmienił. Proponowany podpis: „A: sześć pudełek, średnia/mediana 6/6; B: pięć pudełek po pominięciu karty z 1, 7/7; A2: sześć pudełek przy zamianie 12→42, 11/6”. Wartości są liczbami kwadratów na pudełko w ramach opisanych wariantów. Bez ID i definicji wariantu etykieta nie pozwalałaby odtworzyć rachunku.

## Stanowisko 2 — Ta sama średnia nie opisuje całego układu

| zestaw | S | średnia | mediana | min | max | rozstęp |
|---|---:|---:|---:|---:|---:|---:|
| C | 30 | 6 | 6 | 6 | 6 | 0 |
| D | 30 | 6 | 6 | 1 | 12 | 11 |
| E | 30 | 6 | 4 | 2 | 16 | 14 |

Wszystkie zestawy mają N=5, sumę 30 i średnią 6. C i D dzielą też medianę 6. Jednak rozstęp C to 0, a D 11; są to różne rozkłady, choć dwie wybrane miary położenia mają te same wartości. Rozstęp nie opisuje wszystkich cech rozkładu, ale w tym przykładzie wystarcza jako prosta informacja, która ujawnia różnicę. E ma medianę 4, mimo że średnia to 6. Nie można z różnicy tych dwóch liczb samodzielnie ustalić wszystkich pozostałych liczb ani przyczyny ich rozmieszczenia. Nasze dane zostały arbitralnie wymyślone do ćwiczenia i nie reprezentują żadnego rozkładu biologicznego.

Przykład własnego rozwiązania: 3,4,5,8,10; suma 30, mediana 5, rozstęp 7. Drugi przykład: 2,3,5,9,11; suma 30, mediana 5, rozstęp 9. Oba spełniają zadanie mimo różnego minimum, maksimum i rozstępu. Jeśli w swoim przykładzie uzyskałeś sumę inną niż 30, możesz zmienić skrajny wpis, zachowując środkową pozycję 5, pod warunkiem że porządek pozostanie rosnący i wartości będą nieujemnymi liczbami całkowitymi. To konstruowanie danych fikcyjnych jest tutaj jawną częścią zadania, nie metodą „dopasowania” jakiegokolwiek rzeczywistego zestawu.

## Stanowisko 3 — Zmieniona wartość i jej pozycja

| wariant | szereg rosnący | S | N | średnia | mediana |
|---|---|---:|---:|---:|---:|
| F | 2,4,6,8,10 | 30 | 5 | 6 | 6 |
| F1 | 2,4,6,8,40 | 60 | 5 | 12 | 6 |
| F2 | 2,4,8,10,40 | 64 | 5 | 12,8 | 8 |
| F3 | 2,3,6,9,10 | 30 | 5 | 6 | 6 |

F1 zwiększa średnią o 6, F2 o 6,8. F2 zmienia medianę: wartość 6 zanika z trzeciej pozycji, a po uporządkowaniu jej miejsce zajmuje 8. Wartość 40 jest najwyższa w obu wariantach, ale zmieniony pierwotny wpis był inny. Różnica pozostaje ukryta, jeżeli patrzymy tylko na nową skrajną wartość 40. Zmiana 4→3 oraz 8→9 w F3 powoduje w sumie −1+1=0. Średnia i mediana zostają bez zmian, ponieważ suma jest stała, pozycja środkowa nadal 6. Jednak lista jest inna, a dwa pudełka mają nowe przypisane wartości. Uczciwy podpis: „F3 i F mają takie same S, N, średnią i medianę; nie są tym samym zestawem wartości kart”.

W razie rozbieżności sprawdź, czy porównywałeś F1 i F2 niezależnie do F. Jeżeli zastąpiłeś szóstkę czterdziestką już po zamianie dziesiątki, uzyskasz zbiór z dwiema czterdziestkami. To odrębny wariant, którego zadanie nie przewiduje. Ten błąd nie wynika z definicji średniej ani mediany, lecz z utraty tożsamości wersji i wspólnej bazy porównania.

## Stanowisko 4 — Potwierdzenie, porównanie i korekta

| wariant | status | S | N | średnia | mediana |
|---|---|---:|---:|---:|---:|
| G1 | pełny odczyt 3,4,5,6,7,32 | 57 | 6 | 9,5 | 5,5 |
| G1-P | hipotetycznie bez K25 | 25 | 5 | 5 | 5 |
| G2 | autor potwierdził 32 | 57 | 6 | 9,5 | 5,5 |
| G3 | autor potwierdził 8 zamiast 32 | 33 | 6 | 5,5 | 5,5 |

G1 i G2 mają identyczne liczby, lecz w G2 dysponujemy dodatkowym potwierdzeniem ze źródła. Nie zmieniamy arytmetyki dlatego, że zmienił się status informacji. G3 ma skorygowaną wartość w istniejącej karcie, liczebność pozostaje sześć. Suma zmienia się o −24, średnia o −4, a mediana pozostaje 5,5. G1-P jest wyłącznie warunkowym porównaniem, liczebność maleje do pięciu. Porównanie G1-P i G3 pokazuje, że wyłączenie ID nie jest tym samym co jego zachowanie ze skorygowaną wartością.

Powiedziałbym odbiorcy: „32 jest jawne w wersji G1 i autor może potwierdzić jego wartość. Możemy oddzielnie pokazać hipotetyczną średnią bez K25, ale nie wolno uznać tego za właściwą tabelę tylko dlatego, że wygląda bardziej jednorodnie. Jeśli dostaniemy świadectwo G3, zapiszemy osobno korektę”. Żadna z tych zasad nie stanowi reguły postępowania z badaniami medycznymi, ponieważ nie ma żadnych takich danych w zadaniu. Chodzi o zachowanie źródła oraz warunkowe opisywanie porównań matematycznych.

## Stanowisko 5 — Kompletność i mianownik

Zaplanowane ID to H1,H2,H3,H4,H5,H6: sześć. Potwierdzone różne ID to H1,H2,H3,H5,H6: pięć. H1 ma potwierdzone zero, H4 ma brak wartości, H5 występuje dwukrotnie lecz jest tym samym pudełkiem. Prawidłowa potwierdzona lista 0,4,6,8,10 ma sumę 28, średnią 28/5=5,6 i medianę 6. Kompletność wynosi pięć z sześciu ID.

Błędny wariant z zastąpieniem braku zerem i doliczeniem kopii ma listę 0,0,4,6,8,8,10, sumę 36, N=7, średnią 36/7≈5,14 oraz medianę 6. Mediana przypadkiem pozostała taka sama, mimo dwóch błędów w założeniach. Nie dowodzi to poprawności źródłowej; jedna zgodna miara nie wystarcza do potwierdzenia tożsamości danych. Potwierdzone zero H1 pozostaje częścią zbioru, ponieważ ma wartość i status odmienny od braku informacji H4.

Po potwierdzeniu H4=12 lista obejmuje 0,4,6,8,10,12, S=40, N=6, średnia 40/6≈6,67, mediana (6+8)/2=7. Komunikat: „W pierwszej wersji znamy 5/6 ID, średnia potwierdzonej części 5,6, mediana 6; po potwierdzeniu H4 znamy 6/6, średnia wszystkich 6,67, mediana 7. Nie ustalono zmiany rzeczywistej zawartości pudełek między wersjami, jedynie uzupełniono brakującą informację”. Pytanie do autora: „Czy następny pusty wiersz ma potwierdzoną wartość, status braku, czy jest powtórzeniem któregoś ID?”. Unika ono sugerowania liczby, którą autor powinien podać.

## 📝 Rubryka samodzielnego namysłu

| Obszar | Jeszcze ćwiczę | Potrafię samodzielnie |
|---|---|---|
| S | mylę sumę i średnią | zapisuję sumę w jej jednostce |
| N | wliczam brak i kopię | identyfikuję różne potwierdzone ID |
| M | wybieram środkowy wiersz bez sortowania | porządkuję i stosuję umowę parzystej liczebności |
| Wrażliwość | zakładam równość miar | porównuję obie miary na tej samej wersji |
| Ź | usuwam nietypowy wpis | odróżniam potwierdzenie, korektę i hipotezę |

Bez punktów, progów i ocen. Jeśli potrzebujesz ponownej praktyki, wróć do odpowiedniego stanowiska i rozwiąż je z nowymi fikcyjnymi kartami. Przejdź do [samotestu](4_10_praktyka_srednia_mediana_zrodlo_samotest.md) lub [materiału](4_10_praktyka_srednia_mediana_zrodlo.md).
