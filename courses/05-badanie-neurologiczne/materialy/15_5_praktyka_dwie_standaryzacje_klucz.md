# 🔑 15.5 — Klucz i rubryka: dwie standaryzacje kart

Wyłącznie papierowy model fikcyjnych kolekcji. Porównuj wyniki ze swoim rachunkiem. Nic nie jest tu oceną ryzyka ani interpretacją realnych danych. Podane wyniki zaokrąglono dopiero na końcu, aby zachować poprawną kolejność działań. Można pozostawić dokładny ułamek. Odsetki zapisujemy ze znakiem procenta, ilorazy I bez niego.

## A — struktura i referencja

| Karta | O | P | pK | pL | D(S) | E(R) | I |
|---|---:|---:|---:|---:|---:|---:|---:|
| A1 | 14 | 14% | 10% | 50% | 30% | 11,5 | 1,2174 |
| A2 | 46 | 46% | 10% | 50% | 30% | 23,5 | 1,9574 |

A1. O=9+5=14 dla A1, O=1+45=46 dla A2. Oba zbiory mają po 100 kart, zatem udział surowy tak samo liczbowo jak O, ale inna jednostka. Dla A1 wagi własne wynoszą 0,9 i 0,1. P=0,9·0,10+0,1·0,50=0,14. Dla A2: 0,1·0,10+0,9·0,50=0,46. To różnice struktury, nie różnice kategorii w tym konkretnym przykładzie.

A2. D=0,5·0,10+0,5·0,50=0,30 w obu zestawach. Hipotetyczny zbiór o liczebności 50 K i 50 L zawierałby według tych udziałów 5+25=30 oznaczonych kart. To wyłącznie ilustracja standardu S. Rzeczywista liczba w A1 to 14, a w A2 to 46. Nie wolno podmieniać O liczbą 30 tylko dlatego, że standard ma również 100 kart.

A3. A1: E=90·0,1+10·0,25=9+2,5=11,5; I=14/11,5≈1,2174. A2: E=10·0,1+90·0,25=1+22,5=23,5; I=46/23,5≈1,9574. Oczekiwanie modelowe może być niecałkowite; nie oznacza dosłownego ułamka karty. Nie zaokrąglamy 11,5 do 12 przed dzieleniem. Mimo równości D ilorazy I różnią się, ponieważ w modelu pośrednim referencja jest stosowana do własnych liczebności kategorii. To nie błąd średniej, tylko odpowiedź na inne pytanie.

A4. Tabela wyżej jest kompletnym podpisem: O liczba rzeczywistych oznaczeń, P udział własny, D udział przy zadanym S, E oczekiwana liczba przy R, I bezwymiarowe O/E. Bez nagłówka „14” może znaczyć liczbę kart, ale nie wiadomo, czy odpowiada temu odsetkowi w innym zbiorze. W A1 i A2 mianownik wynosi akurat 100, co daje ten sam zapis liczbowy O i P w procentach. Nie należy przenosić tej przypadkowej równości do zbiorów o innej liczebności.

## B — tylko suma oznaczeń

B1. O=20 jest podane, P=20/100=20%. E i I można wyliczyć z własnych liczebności kategorii i referencyjnych udziałów. Do D brakuje własnych xK oraz xL lub odpowiadających im udziałów pK,pL. S jest znany, ale nie stanowi zamiennika brakujących udziałów. Możemy pozostawić symboliczne pK=xK/60, pL=xL/40 i warunek xK+xL=20.

B2. E=60·0,1+40·0,2=6+8=14. I=20/14=10/7≈1,4286. Modelowe oczekiwanie to 14 kart, rzeczywistych oznaczeń jest 20. Nie ma potrzeby dzielić O przez 100 w celu uzyskania tego ilorazu; mianownikiem jest oczekiwana liczba, nie liczebność całego zbioru. I nie może oznaczać „142,86% kart oznaczonych”, choć można byłoby zapisać go jako procent oczekiwania z odpowiednim pełnym podpisem.

B3. Profil przykładowy Bα: xK=12, xL=8, pK=0,2,pL=0,2, D=0,2. Profil Bβ: xK=4, xL=16, pK=1/15≈0,0667,pL=0,4; D=(1/15+0,4)/2=7/30≈0,2333. Oba mają O=20 i P=0,2. E=14 w obu, I=10/7 w obu, ponieważ oczekiwanie nie zależy od sposobu rozdzielenia oznaczeń. D zależy. Przykładowe profile nie są odczytami pierwotnego zbioru ani przewidywanymi najbardziej prawdopodobnymi rozkładami. Wykazują niejednoznaczność.

B4. „P=20% z całości; D przy S nieokreślone bez podziału X na K i L. Możliwy D=20% w Bα, ale równie dopuszczalne są inne wartości”. Nie należy wstawiać jednej możliwości jako potwierdzonego wyniku. Informacja o nieoznaczeniu kategorii nie jest informacją o braku elementów tej kategorii.

## C — trzy standardy

| Standard | D(C1) | D(C2) | Różnica C1−C2 |
|---|---:|---:|---:|
| S1 | 20% | 30% | −10 pp |
| S2 | 40% | 30% | +10 pp |
| S3 | 30% | 30% | 0 pp |

C1. S1: 0,75·0,1+0,25·0,5=0,20. S2: 0,25·0,1+0,75·0,5=0,40. S3=0,30. W C2 udziały obu kategorii są równe 0,30, więc każda suma z wagami równymi łącznie 1 daje 0,30. Porównywanie C1 przy S1 i C2 przy S2 nie stosuje wspólnego standardu. Nawet jeśli C2 przypadkowo zachowuje wartość, podpisy powinny być jednakowe w danej kolumnie porównania.

C2. Kategoria K: różnica C1−C2 wynosi −0,20, kategoria L: +0,20. S1 mocniej waży różnicę ujemną: −0,15+0,05=−0,10. S2 mocniej waży dodatnią: −0,05+0,15=+0,10. Przy równych wagach różnice redukują się do zera. Są to punkty procentowe, nie względna różnica procentowa. Nie nastąpiła żadna zmiana rzeczywistych kart, zmieniła się tylko konstrukcja wspólnego hipotetycznego zbioru.

C3. Wniosek: „Profile kategorii mają przeciwne różnice; D zależy od wyboru standardu. Dla S1 C1 jest liczbowo mniejsze, dla S2 większe, dla S3 równe C2”. Pokazanie wszystkich trzech standardów nie oznacza, że każdy byłby jednakowo uzasadniony w realnej publikacji; w naszym modelu stanowią eksperyment matematyczny z wagami. Bez profili kategorii odbiorca nie mógłby ustalić przyczyny zmiany.

C4. Przy równych wagach D=0,30 otrzymujemy między innymi pK=0,20,pL=0,40 albo pK=0,50,pL=0,10. Obydwie sumy dzielone przez 2 wynoszą 0,30. Nie znamy rzeczywistej struktury, liczebności ani liczby oznaczeń. Nie należy wyprowadzać liczby X z odsetka hipotetycznego standardu.

## D — mianowniki

D1. R1: E=30·0,1+70·0,3=3+21=24, I=21/24=0,875. R2: E=30·0,2+70·0,4=6+28=34, I=21/34≈0,6176. Własne O=21 i n=100 pozostają identyczne. Zmiana referencyjnych udziałów zmienia oczekiwanie, a przez to iloraz. To nie oznacza zmniejszenia liczby rzeczywistych znaków.

D2. R3: E=30·0+70·0=0 w obu zbiorach. Ani 21/0, ani 0/0 nie jest określonym ilorazem I. Zerowa suma obserwowana D2 może dać I=0, jeśli E byłoby dodatnie, lecz w R3 tak nie jest. W metadanych wyniku wpisujemy „I nieokreślone, E=0” i zachowujemy O. Nie używamy kodu 0, który mógłby zostać błędnie odczytany przez kolejną osobę jako rzeczywisty wynik ilorazu.

D3. R4: E=30·0,21+70·0,21=6,3+14,7=21, I=1. Podział xK=3,xL=18 daje 21; xK=15,xL=6 również daje 21. Udziały kategorii są w nich różne od R4, a w drugim różnią się bardzo od pierwszego. I=1 oznacza równość łącznej sumy i oczekiwania, a nie tożsamość każdego składnika.

D4. „I jest ilorazem O/E względem wskazanej referencji, dla E>0. Bez referencji i liczebności kategorii nie da się samodzielnie odtworzyć oczekiwanej liczby i nie da się interpretować ilorazu jako oceny jakości”. Zapis „I<1” nie mówi, ile dokładnie jest oznaczonych kart, jaki jest surowy udział ani jakie kategorie wytworzyły różnicę.

## E — raport kompletny

| Karta | O | P | pK | pL | D(S) | E(R) | I |
|---|---:|---:|---:|---:|---:|---:|---:|
| E1 | 28 | 28% | 20% | 40% | 30% | 14 | 2 |
| E2 | 26 | 26% | 10% | 30% | 20% | 18 | 1,4444 |

E1. E1: E=60·0,1+40·0,2=6+8=14; E2: E=20·0,1+80·0,2=2+16=18. D obu przy równych wagach to odpowiednio (0,2+0,4)/2=0,3 i (0,1+0,3)/2=0,2. O=28 i 26 wynikają z rzeczywistych fikcyjnych znaków. P=28/100 i 26/100. I=28/14=2 oraz 26/18=13/9≈1,4444.

E2. W tym konkretnym przykładzie wszystkie cztery porównania wskazują większą wartość E1. Nie ustanawia to ogólnej zasady. Porównaj stację A, gdzie O i I są różne, lecz D równe, oraz stację C, gdzie kierunek D zależy od standardu. Należy odróżnić przypadkową zgodność porządków od tożsamości definicji. Różne wartości oczekiwane mogą wpływać na kolejność I, nawet gdy dwa zbiory mają po 100 kart.

E3. Nowy S: D(E1)=0,8·0,2+0,2·0,4=0,16+0,08=0,24; D(E2)=0,8·0,1+0,2·0,3=0,08+0,06=0,14. Nadal E1 jest większa o 10 pp. E i I pozostają identyczne, bo zależą od nK,nL oraz R, której nie zmieniono. Wspólne wagi standardu S nie są używane w wyliczaniu E.

E4. W tabeli kompletnej należy jeszcze podpisać S=(0,5;0,5) i R=(0,1;0,2) oraz typ kategorii K/L, status modelu fikcyjnego. Przykładowy wniosek: „E1 ma więcej oznaczeń i większe udziały kategorii niż E2 w podanym modelu; przy S obliczono 30% i 20%, przy R ilorazy 2 i 13/9. Oznaczenia te nie rozstrzygają przyczyny ani znaczenia poza kolekcją”. Nie przedstawiaj wyniku D jako rzeczywiście obserwowanego odsetka.

## 🟢 Rubryka samodzielnej pracy

| Cel | Samodzielnie | Po podpowiedzi | Jeszcze ćwiczę |
|---|---|---|---|
| Definicje | oddzielam O, P, D, E, I | potrzebuję tabeli | mieszam iloraz i odsetek |
| Wagi | rozróżniam własne n, wspólne S, referencyjne R | sprawdzam po przykładzie | stosuję S do E |
| Braki | podaję, czego nie da się wyliczyć | rozpoznaję po wskazaniu | uzupełniam brak zerem |
| Raport | podaję zakres, definicję, standard | dopisuję brakujące podpisy | porównuję liczby bez definicji |

Wybierz stację odpowiadającą konkretnemu błędowi. Nie ma automatycznej oceny. Własne przykłady twórz wyłącznie na kartach lub symbolicznych liczbach.
