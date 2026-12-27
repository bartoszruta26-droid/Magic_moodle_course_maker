# Klucz samokształceniowy — 3.9 Wspólny fragment

Rozwiązania dotyczą wyłącznie papierowych katalogów i fikcyjnych obiektów. Nie są narzędziem oceny wydolności czy jakiejkolwiek cechy osoby. Nie wykonujemy badań ani testów, nie proponujemy postępowania medycznego. Każde twierdzenie o porównywalności ogranicz do zadanej definicji, pełnego zakresu informacji oraz wskazania konkretnej karty.

## Stacja 1. Dwie równe sumy, odmienne profile

W A suma czterech wartości 1, 1, 0, 0 wynosi 2. B ma również wynik 2, ponieważ dodajemy 0, 1, 1, 0. Oba arkusze mają wspólne pola „opis” i „kod”, o ile rzeczywiście mają tę samą definicję. Wynik wspólnego fragmentu w A to 1 + 1 = 2, natomiast w B 0 + 1 = 1. Jednakowa wartość całkowita nie oznacza zatem identycznego wspólnego wyniku. 

| Pole | A | B | Status |
|---|---:|---:|---|
| opis | 1 | 0 | wspólne warunkowo |
| kod | 1 | 1 | wspólne warunkowo |
| kolor etykiety | 0 | — | wyłącznie A |
| format papieru | 0 | — | wyłącznie A |
| miejsce | — | 1 | wyłącznie B |
| numer strony | — | 0 | wyłącznie B |

Znak „—” oznacza, że pole nie zostało uwzględnione, nie wartość zero. Jeżeli obie karty opisują tę samą jednostkę i wspólne reguły były identyczne, w A odnotowano spełnienie kryterium opisu, a B go nie potwierdziło. Pole kodu ma natomiast tę samą wartość. To porównanie właśnie tych zapisów. Nie rozstrzygamy automatycznie, czy obiekt został zmieniony, gdyż nie znamy okoliczności sporządzenia dokumentów. W drugim dokumencie wyłączono ocenę formatu papieru, więc z niego nie można wnioskować o zmianie formatu. Nawet przy znajomości całkowitej sumy nie ma możliwości odtworzenia pola, które w ogóle nie było uwzględnione.

Właściwy opis nie utożsamia karty z wynikiem sumarycznym. Mówi o konkretnych polach i warunku ich porównywalności. Jeżeli zamiast pełnej tabeli dysponujemy tylko sumami, nie powinniśmy domyślać się tożsamości składowych.

## Stacja 2. Nagłówek nie określa znaczenia

W starej wersji warunkiem jest obecność kodu, w nowej jego zgodność z określonym wykazem. Karta P zawiera X, kod zatem jest obecny, ale nie jest zgodny z podanym wykazem. Stara wartość to 1, nowa 0. Q zawiera Y, więc obie definicje dają 1. Właściwe neutralne nazwy pól to „obecność kodu” oraz „zgodność kodu z wykazem Y”. Jeśli wykaz ma wersję albo datę, trzeba ją uwzględnić w dokumentacji, ponieważ inny wykaz może dopuszczać inne symbole. Nie dodajemy rzeczywistych oznaczeń katalogowych.

Równość wyników Q nie stanowi dowodu, że oba warunki zawsze są równoważne. Karta P jest kontrprzykładem. Liczba jeden odpowiada dwóm różnym twierdzeniom: „kod istnieje” i „kod odpowiada podanemu wykazowi”. Nie wolno ich zastąpić jednolitym stwierdzeniem o poprawności kodu. W drugą stronę, zero na nowej skali nie oznacza, że kod nie istnieje; może być obecny, tylko niezgodny z podanym kryterium. 

Jeżeli zachowano wyłącznie wspólny nagłówek „kod”, potrzebna jest definicja pola, opis konwencji przyznawania wartości, data lub wersja wykazu oraz informacja, czy dana karta była objęta tym samym porównaniem. Sam tytuł kolumny nie stanowi dowodu niezmienności jej treści. Nawet gdy osoba przygotowująca raport rozpoznaje nazwę pola z poprzedniej wersji, musi opierać się na zachowanym opisie. Bez niego status porównania pozostaje nieustalony.

## Stacja 3. Waga zmienia znaczenie sumy

Profil karty X to (1,1,0) w kolejności kolor, podpis, kod. Profil Y to (1,0,1). W A obie karty mają wynik dwa, w B X ma 1 + 2 + 0 = 3, a Y 1 + 0 + 1 = 2. Z wcześniejszego remisu powstała różnica wyniku. Własności obiektów nie zostały zmienione; zmieniła się wyłącznie reguła łączenia wartości poszczególnych pól.

| Karta | Profil bez wag | Suma A | Suma B |
|---|---|---:|---:|
| X | 1,1,0 | 2 | 3 |
| Y | 1,0,1 | 2 | 2 |

Wspólny jest profil definicji pól, dopóki rzeczywiście ustalono tożsamość kryteriów. Jednak ich wkład do sumy w B jest odmienny. Maksimum A wynosi trzy, maksimum B cztery. Nawet po podzieleniu sum przez maksimum nie otrzymujemy dowodu równoważności. X ma w A 2/3, a w B 3/4. Y ma 2/3 i 2/4. Zmieniło się względne znaczenie podpisu w regule, więc ten sam profil daje inną proporcję. 

Nie uznajemy jednej wagi za lepszą w każdym kontekście. Powinna odpowiadać określonemu celowi działania w fikcyjnej redakcji, a cel niekoniecznie jest wspólny nawet przy identycznej liście pól. W sprawozdaniu właściwe jest przedstawienie oddzielnych profili i sposobów ich agregacji, bez nazywania wyniku ważonego zmianą własności obiektu. Nie jest to propozycja ważenia medycznych wyników lub punktów przypisywanych ludziom.

## Stacja 4. Wspólne trzy pola a dwa odmienne

Suma wspólnego fragmentu wynosi 2 w obu wersjach: 1 + 0 + 1. W A dodatkowe pola mają sumę 2, więc wynik całkowity to cztery. W B dodatkowe pola mają sumę zero, więc wynik całości to dwa. Różnica całkowita wynika z wartości pól spoza wspólnej części, a nie z pogorszenia wartości wspólnych pól.

Przykładowy podpis: „Wspólna część obu wersji ma profil 1,0,1. Całość A = 4 przy dodatkowych polach 1,1; całość B = 2 przy dodatkowych polach 0,0. Dodatkowe pola odnoszą się do różnego zakresu”. Każdy składnik występuje w tabeli z nazwą lub statusem, dlatego odbiorca nie musi odtwarzać jego znaczenia z sumy.

Jeżeli mamy jedynie wyniki A i B, powyższy profil przestaje być informacją dostępną. Dwa odmienne możliwe wiersze B o sumie dwa: (1,0,1,0,0) ma sumę wspólnej części 2, a (0,0,0,1,1) ma sumę wspólnej części 0. Możliwy jest także przykład (1,0,0,1,0), część wspólna ma sumę 1. Reguła sumowania ukrywa rozkład składowych. Nie wolno wybierać pierwszego profilu jako rzeczywistego tylko dlatego, że pasuje do wcześniej analizowanego przykładu. 

Suma A równa cztery również nie pozwala ustalić każdego pola. Można na przykład rozmieścić jedno zero w dowolnym miejscu pięciopolowego arkusza, zachowując pozostałe cztery jedynki. Jeśli interesuje nas wspólna część, potrzebujemy danych o tym, gdzie zero się znajduje. Bez takiego kontekstu nie można interpretować całkowitych liczb jako bezpośrednio porównywalnych.

## Stacja 5. Rachunek warunkowy

W A zachowały się F = 1, H = 1. Jeżeli suma wszystkich trzech pól F+G+H wynosi dwa, to G = 2 − 1 − 1 = 0. W B zachowały się F = 1, G = 0. Jeżeli suma F+G+J wynosi dwa, to J = 2 − 1 − 0 = 1. Podane wyniki pochodzą z rekonstrukcji arytmetycznej przy dodatkowym założeniu, nie z odczytania brakujących kartek.

Można zapisać „G: 0, obliczone pod warunkiem potwierdzonej kompletności sumy” i „J: 1, odtworzone warunkowo”. W przypadku niedostępnego potwierdzenia, że suma B była sumą dokładnie F, G, J, nie wolno wnioskować, że J wynosi jeden. Mogły istnieć inne pola lub inna reguła operacji. Sam fakt, że wyliczona liczba mieści się w dopuszczalnym zbiorze 0 i 1, nie potwierdza założenia.

Ustalenie warunków ma tutaj znaczenie dla statusu wiedzy. Właściwa osoba w fikcyjnym archiwum mogłaby w przyszłości odnaleźć brakujące kartki lub opis reguły, ale w zadaniu nie zakładamy, że to się już wydarzyło. Raport nie powinien przedstawiać hipotetycznego uzupełnienia jako pierwotnego wpisu. Nie da się zastąpić dowodu o konstrukcji arkusza samą ortograficzną zgodnością jego nazwy.

## Stacja 6. Raport o danych

**Ustalone dane.** W A wpisano profil (1,1,1,0) dla tytułu, podpisu, formatu, numeru magazynu. W B wpisano (1,0,1,1) dla tytułu, podpisu, zgodności numeru z aktualnym wykazem i widoczności ilustracji. Obie sumy mają wartość trzy. Każdą sumę trzeba opisywać razem z wykazem jej składowych.

**Zakres możliwego porównania.** Definicje tytułu i podpisu określono jako identyczne. W tych polach w A odnotowano dwie jedynki, w B jedną jedynkę i jedno zero. Porównanie odpowiadających sobie zapisów jest możliwe, ale interpretacja różnicy wymaga potwierdzenia, że stosowano tę samą regułę. Ostatnie dwa pola nie mają identycznego zakresu. W szczególności „numer magazynu” może oznaczać obecność numeru, natomiast nowe pole wyraźnie odnosi się do zgodności z aktualnym wykazem. Nie utożsamiamy ich bez udokumentowanej definicji.

**Brakująca podstawa.** Należy znać regułę sprawdzania wspólnych pól, tożsamość opisywanego obiektu, wersje dokumentacji i cel, w związku z którym ktoś chce porównać całe arkusze. Zdanie „tak samo dobra” jest wieloznaczne. Może odnosić się do równości sumy, profilu wspólnych części albo innej właściwości, której nie uwzględniono. Sama suma trzy nie określa, które znaczenie jest zamierzone. W fikcyjnym dialogu można poprosić o doprecyzowanie: „Czy porównujemy całe zestawy różnych pól, czy wspólną część przy tych samych warunkach?”. Nie przedstawiamy jako ustalonego twierdzenia, którego nie potwierdzają podane kartki.

## 🔎 Rubryka samokontroli bez oceny formalnej

| Stacja | Potrafię wykonać | Do czego wrócę |
|---|---|---|
| 1 | porównać wspólny fragment | profil i suma |
| 2 | znaleźć zmianę definicji | obecność a zgodność |
| 3 | oddzielić profil od wagi | dwa wyniki z tej samej karty |
| 4 | podać kontrprzykład | suma ukrywa składowe |
| 5 | oznaczyć rachunek warunkowy | założenie o pełnej sumie |
| 6 | napisać trzyczęściowy raport | zakres i brakująca podstawa |

Oznacz „samodzielnie”, „po wskazówce” albo „do powtórki”. Nie twórz sumy ani progu zaliczenia; to nie jest narzędzie oceny osoby. Powtórz stację z innymi fikcyjnymi polami i zapisz zakres, którego dotyczy porównanie. Źródła i trzy odnośniki multimedialne opisano w [instrukcji](3_9_praktyka_wspolny_fragment.md), a H5P stanowi statycznie sprawdzony szkic treści, nie potwierdzenie renderu.