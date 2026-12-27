# 7.5. Klucz: dwie serie i stałe pole

## Stacja A

| n | C X,Y | Q_C | K_C | R X,Y | Q_R | K_R | Q_C·K_R |
|---|---|---:|---:|---|---:|---:|---:|
| 0 | 3,3 | 1 | 1 | 6,6 | 1 | 1 | 1 |
| 1 | 3,6 | 2 | 1/2 | 3,6 | 2 | 1/2 | 1 |
| 2 | 3,9 | 3 | 1/3 | 2,6 | 3 | 1/3 | 1 |

1. C ma zawsze X=3, R ma zawsze Y=6. Kolumny zmienne to Y w C i X w R.
2. Każdy Q i K z tego samego wiersza daje iloczyn 1. Wyniki w tabeli.
3. W tym szczególnie skonstruowanym przykładzie iloczyny obu serii wynoszą 1 w każdym wierszu. Są to dobrane, różne pary, a nie dowód ogólnej reguły.
4. C i R mają odmienne warunki stałości. W przykładzie W wiersz 1 daje 3/4, więc to kontrprzykład powszechności jedności między seriami.
5. Nowy ostatni wiersz R (1,6) daje K_R=1/6, Q_R=6; Q_C·K_R=3/6=1/2. Q_R·K_R=1 nadal, gdy obliczono obydwa z tej nowej pary. Zmiana jednego wpisu zmieniła relację między seriami, nie arytmetyczną własność tej samej pary.
6. Przykład: „Odwrotne ilorazy w tym samym niezerowym wierszu dają jedność. Między seriami wyniki nie są automatycznie odwrotne, nawet przy takim samym indeksie”.

## Stacja B

1. L: X stale 2, Y rośnie 1,2,3,4. M: Y stale 2, X rośnie tym samym ciągiem. Ciąg sam nie wskazuje etykiety.
2. Q_L=(1/2,1,3/2,2), K_L=(2,1,2/3,1/2); Q_M=K_L, K_M=Q_L.
3. M powstało przez zamianę wartości pól w stosunku do L przy tych samych indeksach. Przykładowo n=2: L=(2,3), M=(3,2), Q_L=3/2=K_M. Nie każda para odrębnych serii spełnia ten warunek; W podaje kontrprzykład.
4. N może oznaczać X=2 i zmienne Y np. 1,2,3,4, albo Y=2 i zmienne X np. 1,2,3,4. Rysunek N nie wskazuje, jak nazywa się jego kolumna.
5. Poprawnie: C, X stałe, Y zmienne. Błędnie: R, Y stałe, X zmienne — odczyty Y różnią się między wierszami.
6. Potrzeba nazwy pola, definicji X i Y oraz jawnego opisu umowy. Linia wykresu nie zawiera tych informacji.

## Stacja C

| Wiersz P | Zgodność X | Q | K |
|---|---|---:|---:|
| 4,8 | tak | 2 | 1/2 |
| 4,? | tak dla X | nieustalone | nieustalone |
| 5,10 | nie | 2 | 1/2 |
| 4,0 | tak | 0 | niezdefiniowane |

1. Wiersz 3 ma X=5 zamiast zadanej wartości 4. Nie znamy przyczyny. Nie zastępujemy odczytu.
2. Wiersz 2 ma nieustalone Y; nie można podać ilorazów. W wierszu 4 Y jest jawnie zerowe, więc Q=0, a K wymaga dzielenia przez zero i nie jest określone.
3. Odczyt (5,10): Q=2,K=1/2; hipotetyczne (4,10): Q=5/2,K=2/5. Nie możemy samodzielnie założyć, że błędna jest właśnie liczba 5, a nie deklaracja lub przypisanie wiersza.
4. W Q znane X są wszystkie równe 3, wszystkie znane Y równe 6. Brakujący X uniemożliwia potwierdzenie stałości X dla całej planszy. Stałe odczyty Y nie dowodzą, że autor wybrał formalną umowę R.
5. Trzeci wiersz (3,6) daje Q=2,K=1/2 i X stałe; (4,6) daje Q=3/2,K=2/3 i X niestałe. W obu wersjach Y pozostaje stałe.
6. „W P jawne zero w Y pozwala obliczyć tylko Q, nie K. Trzeci wiersz P jest niezgodny z deklaracją X, lecz nie znamy przyczyny. W Q trzecie X jest nieodczytane, więc nie przypisujemy mu żadnej liczby”.

## Stacja D

| n | U X,Y | Q_U | K_U | V X',Y' | Q_V | K_V | W X'',Y'' | Q_W | K_W |
|---|---|---:|---:|---|---:|---:|---|---:|---:|
| 0 | 2,4 | 2 | 1/2 | 4,12 | 3 | 1/3 | 4,2 | 1/2 | 2 |
| 1 | 2,6 | 3 | 1/3 | 4,18 | 9/2 | 2/9 | 6,2 | 1/3 | 3 |
| 2 | 2,8 | 4 | 1/4 | 4,24 | 6 | 1/6 | 8,2 | 1/4 | 4 |

1. Q_V to 3/2 wartości Q_U, K_V to 2/3 odpowiedniej K_U. Dwie konwencje liczbowe nie są identyczne.
2. Każdy iloczyn w tym samym wierszu V daje jedność; zachowała się relacja odwrotności jednej pary.
3. W W stałe Y''=2, a X'' jest zmienne. Należy opisać nową konwencję R i jawną zamianę nazw. Nie używamy etykiety C z pierwotnym znaczeniem.
4. Q_U=K_W w każdym wierszu, bo X''/Y''=Y/X. To konkretna operacja zamiany w parach, nie reguła dla różnych niezależnie określonych serii.
5. Q_U·K_V=3·2/9=2/3. Po odtworzeniu X=4/2=2, Y=18/3=6 otrzymujemy K=1/3 i Q_U·K=1.
6. Przykład: „W U,V,W indeks pozostaje niezmieniony. V stosuje dwie różne skale zapisu, W zamienia nazwy pól. Odwrotność w tej samej parze można wykazać algebraicznie; nie wolno przenosić jej na dowolne odrębne serie bez ustalonej relacji”.

## Rubryka samooceny bez punktów

| Umiejętność | Samodzielnie | Po przykładzie | Wracam do teorii |
|---|---|---|---|
| Rozpoznaję stałe i zmienne pole | A1,B1 | B4 | 2.1 |
| Rozumiem granicę odwrotności | A2–6,D4–5 | W | 2.2 |
| Odróżniam zero i brak | C1–3 | C5 | 2.2 |
| Oddzielam odczyt stałości od zadanej umowy | C4–6 | B5 | 2.3 |
| Uwzględniam konwencje zapisu | D1–6 | D3 | 2.4 |

Wybierz jeden wiersz, w którym początkowo pomyliłeś ilorazy jednej pary z ilorazami dwóch serii. Zapisz jego pełne pary X,Y, oznaczenie serii i oba prawidłowe ilorazy. Jeżeli nie popełniłeś tego błędu, przeanalizuj zmianę konwencji V i W. Samokontrola dotyczy wyłącznie abstrakcyjnej arytmetyki, nie kompetencji zawodowych, organizmów, mechaniki lub praktyki medycznej.
