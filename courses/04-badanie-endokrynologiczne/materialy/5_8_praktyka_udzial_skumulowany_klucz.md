# 5.8 · Udział skumulowany — klucz i samoocena

Zestaw odpowiedzi dotyczy tylko fikcyjnych opraw i arbitralnych liczb żetonów. Oznaczenia są matematyczne, nie są jednostkami badań, wynikami obserwacji, progami ani normami. Nie wyciągamy wniosków o żadnym rzeczywistym obiekcie, osobie lub zastosowaniu medycznym.

## 1. Suma a profil
| k | A posortowane | L_k A | B posortowane | L_k B |
|---|---:|---:|---:|---:|
| 0 | – | 0 | – | 0 |
| 1 | 3 | 3/12 | 0 | 0 |
| 2 | 3 | 6/12 | 2 | 2/12 |
| 3 | 3 | 9/12 | 4 | 6/12 |
| 4 | 3 | 12/12 | 6 | 12/12 |

Oba katalogi mają sumę 12 i średnią 3. W A liczby są równe, więc punkty leżą na przekątnej. W B profil jest niżej dla każdego wewnętrznego punktu. Najmniejsza połowa opraw A ma połowę puli, a najmniejsza połowa B jedną szóstą. Dla trzech czwartych opraw A udział wynosi 3/4, a w B 1/2. Każda liczba jest poprawnie zapisana w katalogu, w tym zero. Obiekt o wartości 0 nie wnosi żetonów do sumy, ale nadal liczy się do liczby opraw. W katalogu B po usunięciu zera nie zmieniłaby się suma, ale liczba opraw wynosiłaby trzy; pierwsza dodatnia liczba 2 byłaby związana z udziałem 1/3, a nie z udziałem 1/2 obejmującym również pierwszą oprawę. Wyznaczony profil dotyczyłby innego zbioru.

W typowej błędnej odpowiedzi uczący się rozpoznaje, że jedna oprawa ma najwięcej żetonów, i myli część z całością. Wynik tutaj nie dotyczy żadnej wartości prawdziwej poza zadaniem. Poprawny raport: oba katalogi mają tę samą pulę i tę samą średnią, ale w A udziały skumulowane nie są mniejsze niż w B na każdym wspólnym punkcie, zatem zachodzi porządek Lorenza w ustalonym kierunku. Nie używamy zwrotu „A jest lepsze”, ponieważ nie podano kryterium jakości, celu ani innych właściwości opraw. Słowo „równomierniejszy” oznacza tylko wskazany porządek matematyczny.

## 2. Skala nie określa sumy ani identyfikatora
Po uporządkowaniu C i E mają (0,2,4,6), a D ma (0,4,8,12). Udziały C, D i E wynoszą kolejno 0,1/6,1/2,1, z pominięciem wspólnego początkowego zera dla k=0. W C i E suma wynosi 12. W D wynosi 24. D jest dokładnym dwukrotnym przeskalowaniem posortowanego C. Dla dowolnego k suma pierwszych k liczb w D jest dwukrotnością odpowiedniej sumy w C. Dzieląc przez dwukrotnie większą całość 24, otrzymujemy ten sam ułamek:
```
L_k(D) = 2 S_k(C) / (2 T(C))
       = S_k(C) / T(C) = L_k(C).
```
Jeżeli zachowamy oznaczenia identyfikatorów, w C liczba 6 należy do c1. W E odpowiednia pozycja w zapisanej kolejności to trzeci wiersz; jeśli nazwaliśmy etykiety e1,e2,e3,e4, jest to e3. Udziały tego nie ujawniają. Gdy suma nie jest znana, krzywa nie pozwala stwierdzić, czy liczby były dwukrotnie większe czy mniejsze. Jeśli znamy sumę i liczbę opraw, a wszystkie węzły profilu są określone, można odtworzyć posortowane wartości, ale nie przypisanie do pierwotnych identyfikatorów. Osobny identyfikator to odmienna informacja, a nie jeszcze jeden przyrost profilu.

Częsta pomyłka: porównywanie pierwotnej kolejności 6,2,0,4 z kolejnością 0,4,8,12 bez sortowania i wyciąganie z różnicy pierwszego punktu wniosku o koncentracji. Krzywa z definicji używa kolejności rosnącej, dlatego oznaczamy ją jawnie. Dodatkowy eksperyment wyłącznie na kartce: zamień dwie równe liczby w rozwiązanym przykładzie. Krzywa nie zmieni się, a identyfikatory mogą być różne. Nie oznacza to, że obiekty są tożsame.

## 3. Przecięcie jest merytorycznym wynikiem
| k/n | L_k F | L_k G |
|---|---:|---:|
| 0 | 0 | 0 |
| 1/4 | 0 | 1/12 |
| 1/2 | 4/12 | 2/12 |
| 3/4 | 8/12 | 7/12 |
| 1 | 1 | 1 |

Suma obu katalogów wynosi 12. W pierwszej ćwiartce G jest wyżej, ponieważ najmniejsza oprawa w F nie wnosi nic. To nie rozstrzyga pozostałych punktów. Po dodaniu drugiej oprawy F ma już 4/12 puli, a G tylko 2/12. Przy trzech czwartych F ma 8/12, G 7/12. Zatem nieprawdziwe są oba twierdzenia o jednokierunkowym porządku Lorenza: G nie jest wszędzie nie niżej od F i F nie jest wszędzie nie niżej od G. Ich odcinki między pierwszą a drugą ćwiartką przecinają się. Możemy wskazać wartość przecięcia wewnętrznego, choć nie było to konieczne: różnica F–G zmienia się liniowo z –1/12 do +2/12. Zero wypada po jednej trzeciej długości odcinka, czyli na osi poziomej przy 1/3. Poza wspólnymi punktami początkowym i końcowym jest to punkt zmiany uporządkowania. Obie funkcje na poszczególnych odcinkach są liniowe z definicji sposobu rysowania.

Raport: najmniejsza ćwiartka G ma większy udział niż najmniejsza ćwiartka F, zaś najmniejsza połowa i trzy czwarte mają większy udział w F. Brak pełnego porządku nie jest brakiem danych, nie jest błędem arytmetycznym i nie wymaga wymyślania preferencji. Wykresy przekazują właśnie informację, że kierunek porównania zależy od położenia. Gdybyśmy wybrali tylko połowę, otrzymalibyśmy prawdziwą, lecz ograniczoną informację o jednym punkcie. Nie powinna zastępować całego opisu profilu. W szczególności nie ustalamy dodatkowej funkcji punktowej, która sztucznie zredukuje nieporównywalność do jednej skali.

## 4. Odwrotność przy znanych założeniach
| Punkt | Przyrost w X | Liczba żetonów |
|---|---:|---:|
| 1/4 | 1/8 | 3 |
| 1/2 | 2/8 | 6 |
| 3/4 | 2/8 | 6 |
| 1 | 3/8 | 9 |

Przyrosty sumują się do 1 i są nieujemne, niemalejące. Mnożymy przez 24; posortowane liczby to (3,6,6,9), razem 24. Przykładowe różne uporządkowania pierwotnych etykiet: (9,3,6,6) oraz (6,9,3,6). Możemy wskazać wartości, ale nie rozstrzygnąć, która była pierwotnie wpisana pod daną etykietą. Jeżeli w kluczu zamiast 3,6,6,9 otrzymałeś 3,9,15,24, odczytałeś sumy kumulowane zamiast pojedynczych przyrostów. Dwie wartości 6 nie są jednym obiektem: dwie oprawy zajmują dwie pozycje. Powtarzająca się wartość nie uzasadnia usunięcia elementu.

Profil Y ma kolejne przyrosty 1/4,1/2,1/8,1/8. Udziały są rosnące i kończą się jedynką, ale po drugim przyroście następuje spadek. Odtworzone liczby 6,12,3,3 nie są uporządkowane rosnąco; taki zapis może być sumą kumulowaną w innej kolejności, lecz nie krzywą Lorenza zgodną z założeniami. Gdy posortujemy te liczby, dostaniemy (3,3,6,12), a więc inny przebieg: 1/8,1/4,1/2,1. Nie naprawiamy Y bez informacji o jego pochodzeniu, tylko wyraźnie wskazujemy niezgodność. Sama monotoniczność funkcji nie gwarantuje prawidłowej kolejności przyrostów.

## 5. Domena i kompletność
H ma T=0, więc udział 0/0 nie jest określony. Nie podstawiamy przekątnej tylko dlatego, że wartości są równe. I ma T=8 i wszystkie wartości nieujemne; pierwsze trzy udziały są równe zeru, ostatni wynosi 1. To skoncentrowanie sumy na jednej papierowej oprawie, nie określa żadnego zastosowania poza fikcyjną tabelą.
Dla J:
| Uzupełnienie | Posortowane liczby | T | L_1 | L_2 |
|---|---|---|---|---|
| 0 | 0,0,2,6 | 8 | 0 | 0 |
| 4 | 0,2,4,6 | 12 | 0 | 1/6 |

Widzimy zatem, że L_1 wynosi 0 w obu tych uzupełnieniach, lecz L_2 jest różne. Nie dowodzi to, że wszystkie możliwe uzupełnienia muszą mieć podane wyniki poza tym, co wynika z zakresu nieujemności. Nie wybrano prawdziwego uzupełnienia; brak informacji o konkretnej liczbie nie jest wartością 0. L ma dodatnią sumę, ale zawiera liczbę ujemną, więc nie spełnia przyjętych założeń. Nie rozszerzamy tu definicji na rozkłady ze znakiem i nie wymagamy zastosowania innej konwencji. Przesunięcie każdej wartości o dodatnią stałą nie jest tym samym co mnożenie przez dodatnią stałą, może zmienić proporcje. Nie wprowadzamy go dla ominięcia warunku.

Raport o czterech przypadkach rozróżnia „dane kompletne, definicja niezastosowalna ze względu na sumę”, „profil wyznaczony”, „brak wartości, porównanie warunkowe” oraz „naruszone założenie o nieujemności”. To cztery inne logiczne stany, nawet jeśli w dwóch przypadkach nie powstał wykres. Sam brak wykresu nie informuje, dlaczego go nie można określić. W raporcie zachowaj tę różnicę.

## 6. Jednostka katalogu
| Zakres | n | T | L przy 1/2 |
|---|---:|---:|---:|
| pojedyncze oprawy | 4 | 12 | 2/12 |
| grupy w podziale I | 2 | 12 | 2/12 |
| grupy w podziale II | 2 | 12 | 6/12 |

Dla czterech opraw cały profil poza początkiem to 0,2/12,6/12,1, a dla podziału I to 2/12,1, dla podziału II 1/2,1. Równość środkowego punktu w podziale I z pierwotnym profilem wynika z tego szczególnego podziału na dwa bloki uporządkowanych liczb. W podziale II grupy mają równą sumę, ponieważ skrajne liczby i środkowe liczby sumują się do tej samej wartości 6. Nie znaczy to, że wszystkie cztery liczby są równe. Oś pozioma opisuje w każdej z dwóch nowych tabel udział liczby grup, nie liczbę pierwotnych jednostek; nawet gdy grupy mają tutaj tyle samo opraw, ich sumy ukrywają rozkład wewnętrzny. Zachowanie T nie zachowuje kolejności i przyrostów.

Raport o grupach w podziale II: „Dwie grupy mają po 6 żetonów, więc ich profil sum grup jest równy”. Raport o oprawach: „Cztery oprawy mają odpowiednio 0,2,4,6 żetonów, zatem ich skumulowany profil nie jest prostą równości”. Oba raporty są zgodne, bo opisują różne jednostki. Nie wnioskuj z pierwszego o drugim. Z samej sumy zgrupowanej można odtworzyć grupową pulę, nie jej wewnętrzny skład.

## Samoocena bez stopni
Zapisz przy każdej kompetencji „potrafię uzasadnić”, „potrzebuję jeszcze rozpiski”, lub „nie rozróżniam jeszcze”. Kompetencje: posortowanie wraz z zerami; oddzielenie sumy od profilu; rozpoznanie przecięcia; powrót z przyrostów; jawne założenia; zachowanie jednostki katalogu. Nie jest to ocena punktowa ani próg. Jeżeli masz wątpliwość, wróć do odpowiedniego wiersza, a nie do zbiorczego wyniku quizu. Dwanaście pytań i komentarzy zawiera [osobny plik samosprawdzenia](5_8_praktyka_udzial_skumulowany_samosprawdzenie.gift), niewłączony do banku oceniania. 
