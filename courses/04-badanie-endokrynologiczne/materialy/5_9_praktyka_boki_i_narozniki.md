# 5.9. Boki i narożniki – dwa sposoby rozumienia spójności 🧩

Samodzielne ćwiczenie formujące, powiązane z tematem 5.9 kursu badania endokrynologicznego wyłącznie przez umiejętność określania reguły interpretacji reprezentacji przestrzennej. Wszystkie rysunki to wymyślone papierowe mozaiki znaków X i kropki. Nie przedstawiają ludzi, anatomii, struktur biologicznych, obrazów medycznych ani rezultatów badań. Nie wykorzystujemy programu, algorytmu segmentacji, rzeczywistego obrazowania, parametrów lub sprzętu. Zadanie nie służy wykrywaniu zmian, diagnozie, leczeniu ani żadnej praktyce klinicznej.

## Cel
Rozróżnisz sąsiedztwo czterech i ośmiu pól na planszy, połączenie bezpośrednie i spójność pośrednią, liczbę zajętych pól i liczbę składowych, a także konwencję dotyczącą wzoru i tła. Nauczysz się wyjaśniać, dlaczego dwie osoby mogą poprawnie policzyć odmienną liczbę składowych tej samej papierowej mozaiki, jeżeli stosują różne definicje. Nie zmieniamy skali, obwodu, powierzchni ani jednostki pola; zmieniamy tylko relację sąsiedztwa na ustalonej planszy.

Każde zadanie rozwiąż na kartce, przyjmując numerację wierszy i kolumn od jedynki, o ile nie podano inaczej. Pole X oznacza znak wzoru, kropka oznacza znany znak tła, znak zapytania oznacza brak wiedzy o rodzaju pola. Nie traktuj pytajnika jako kropki. Wymieniaj przykładowy łańcuch sąsiadujących pól lub uzasadnienie braku połączenia. Nie przechodź przez pole innego rodzaju, chyba że konkretny warunek zadania na to pozwala. Najpierw przygotuj własne odpowiedzi, potem skorzystaj z [klucza](5_9_praktyka_boki_i_narozniki_klucz.md). [Samosprawdzenie](5_9_praktyka_boki_i_narozniki_samosprawdzenie.md) jest dobrowolne i nieoceniane.

## Teoria: relacja poprzedza liczenie
Na kwadratowej papierowej planszy dwa pola mogą stykać się wspólnym bokiem. Mogą też stykać się jedynie narożnikiem. Dla centralnego pola planszy trzy na trzy istnieją cztery pola o wspólnym boku oraz cztery dodatkowe pola po skosie. Czterosąsiedztwo uwzględnia wyłącznie pierwszą grupę. Ośmiosąsiedztwo dodaje drugą. Na obrzeżu małej planszy możliwych sąsiadów jest mniej, bo nie wprowadzamy pól spoza zadanej domeny.

Spójność jest szersza od bezpośredniego sąsiedztwa: dwa pola należą do jednej składowej, jeśli łączy je ciąg pól tego samego rodzaju, przy czym każde dwie kolejne pozycje spełniają wybraną regułę. Pierwsze i ostatnie pole nie muszą stykać się bezpośrednio. Jeżeli nie ma takiego ciągu w zadanej mozaice, należą do różnych składowych. Składowa jest maksymalnym zbiorem wzajemnie spójnych pól według danej konwencji, nie dowolnym fragmentem tego zbioru. Każde pole wzoru należy do jednej składowej po ustaleniu reguły i kompletnej mozaiki.

Zmiana z czterech na ośmiu sąsiadów dodaje nowe dopuszczalne styki, a nie usuwa wcześniejszych. Dlatego liczba składowych ustalonego rodzaju na tej samej planszy nie może wzrosnąć przy takiej zmianie. Może pozostać taka sama lub zmaleć. Zmiana liczby składowych nie oznacza zmiany liczby znaków, ich wartości lub położenia. To wniosek o definicji, a nie o zmianie treści.

Istotny jest również sposób określenia tła. Dla naprzemiennej planszy dwa na dwa oba pola X stykają się tylko narożnikiem. Tak samo dwie kropki. Jeśli dla obu rodzajów przyjmiemy ośmiosąsiedztwo, uznamy spójność obu par. Przy czterosąsiedztwie dla obu rodzajów uznamy obie pary za rozłączne przestrzennie. W topologii cyfrowej często przyjmuje się komplementarne reguły dla wzoru i tła, czyli cztery dla jednego i osiem dla drugiego. Pomaga to jednoznacznie opisywać narożne styki w określonym modelu. Nie przedstawiamy tej konwencji jako jedynej prawdy o przestrzeni: należy podać ją jawnie, a dobór zależy od celu reprezentacji.

## Przykład rozwiązany
Plansza P zawiera cztery pola X:
```text
X . .
. X X
. . X
```
Zapis współrzędnych: (1,1), (2,2), (2,3), (3,3). W czterosąsiedztwie tworzą dwie składowe: osobne (1,1) oraz grupę (2,2), (2,3), (3,3). Pole (1,1) nie dzieli boku z pozostałymi X. Pozostałe trzy są spójne poprzez (2,3), chociaż (2,2) i (3,3) stykają się tylko narożnikiem. W ośmiosąsiedztwie pierwszy znak dołącza do grupy, ponieważ dzieli narożnik z (2,2). Otrzymujemy jedną składową. W obu wariantach liczba X to cztery.

| Reguła | Liczba X | Składowe wzoru | Uzasadnienie |
|---|---:|---:|---|
| 4 | 4 | 2 | Brak styku bokiem między pierwszym X i grupą |
| 8 | 4 | 1 | Narożnik łączy pierwszy X z grupą |

Poprawne sprawozdanie brzmi: „Na tej samej papierowej planszy czterosąsiedztwo wyznacza dwie składowe X, a ośmiosąsiedztwo jedną”. Nie ma podstaw twierdzić, że dodano nowe pole X lub fizycznie zmieniono mozaikę.

![Cztery karty: plansza, boki, narożniki i liczba składowych](5_9_praktyka_boki_i_narozniki.svg)

[H5P: cztery etapy spójności](../h5p/5_9_praktyka_boki_i_narozniki.h5p) przewiduje odkrywanie kolejnych kart i pytania z feedback. Tekstowy odpowiednik: jedna plansza z czterema X; dwa X na skos nie łączą się przez bok; reguła ośmiu sąsiadów uznaje połączenie; liczba składowych maleje z dwóch do jednej mimo tej samej liczby pól. Odczyt tekstu wystarcza do zrozumienia animacji. Nie potwierdzono renderu w Moodle.

```mermaid
flowchart TD
 A["Ustal domenę i rodzaj znaku"] --> B["Reguła sąsiedztwa: 4 lub 8"]
 B --> C["Wskazanie ciągów znaków"]
 C --> D["Maksymalne składowe"]
 D --> E["Wniosek z podaniem reguły oraz domeny"]
```
Alternatywa: najpierw ustal planszę, rodzaj znaku i regułę, następnie wyznacz spójne grupy i zapisz wynik z jawną definicją. To opis rozumowania na małej planszy, nie algorytm przetwarzania obrazów.

## Sześć stacji papierowych

### 1. Przekątna i łamana
Porównaj mozaiki A i B:
```text
A          B
X . .      X X .
. X .      . X .
. . X      . X .
```
Podaj liczbę pól X w każdej. W A policz składowe przy czterech i ośmiu sąsiadach; powtórz dla B. W B wskaż ciąg łączący pole z pierwszego wiersza i pierwszej kolumny z ostatnim polem X, bez skoku po skosie. Czy te dwa skrajne pola są bezpośrednimi sąsiadami? Dlaczego mimo to mogą być spójne? W A wskaż, w której regule środkowy znak łączy pozostałe. Wyjaśnij różnicę między liczbą symboli i liczbą składowych. Czy plansza z większą liczbą X musi mieć większą liczbę składowych? Podaj konkretną odpowiedź dla obu reguł, zamiast uogólniać jedną z nich.

### 2. Wzór i tło na narożniku
Rozważ planszę C:
```text
X .
. X
```
Dla czterech zestawień konwencji policz oddzielnie składowe X i kropek: (4,4), (8,8), (4,8), (8,4). Pierwsza liczba dotyczy wzoru, druga tła. Zapisz tabelę wyników. Każdy rodzaj pola analizuj wyłącznie w granicach tych czterech istniejących pól, bez domyślnych zewnętrznych kropek. Uzasadnij, gdy dwie pary są spójne jednocześnie, mimo że żadne dwa X nie dzielą boku i żadne dwie kropki nie dzielą boku. 

Napisz dwie poprawne, ale różniące się treścią notatki: jedna niech opisuje planszę z czterosąsiedztwem wzoru i ośmiosąsiedztwem tła, druga odwrotnie. Co pozostaje niezmienne między obu notatkami? Nie nazywaj jednej interpretacji nieprawdziwą bez podania reguły. Rozdziel opis liczby grup od geometrii narożnika.

### 3. Zmiana reguły bez zmiany tożsamości pól
Mozaika D:
```text
X . X X
. X . X
. . . .
X X . X
```
Zapisz listę składowych X w czterosąsiedztwie. Następnie ustal, które z tych grup łączą się po dopuszczeniu narożników. Wypisz po jednej parze pól, która uzasadnia każde nowe połączenie. Nie musisz wyliczać wszystkich możliwych ciągów. Ustal, czy ostatnie dwa zespoły w czwartym wierszu zmieniają przynależność do składowych. 

Przygotuj zdanie porównawcze: liczba X jest ..., liczba składowych wynosi ... przy czterech sąsiadach i ... przy ośmiu. Jeśli jeden zespół nadal jest odrębny, wyjaśnij, dlaczego sama nowa możliwość przechodzenia po skosie nie łączy dowolnie odległych pól. Zapisz też ogólną własność: składowe powstałe przy czterosąsiedztwie nie mogą zostać rozbite przez samą zmianę na ośmiosąsiedztwo przy niezmienionej planszy. Podaj uzasadnienie w jednym lub dwóch zdaniach.

### 4. Pole niewiadome
Mozaika E:
```text
X ? X
. . .
```
Znak zapytania oznacza nieznaną etykietę: może być X albo kropką. Pozostałe pola są ustalone. Podaj dla każdej z dwóch możliwych kompletnych plansz liczbę składowych X przy czterech sąsiadach. Następnie powtórz dla ośmiu sąsiadów. Czy można podać jedną pewną liczbę składowych bez poznania środkowego pola? Wskaż natomiast zakres dopuszczalnych wartości oraz liczbę znanych X. Jeżeli przy ośmiosąsiedztwie nie wolno przeskakiwać przez kropkę, uzasadnij, dlaczego nawet ta konwencja nie łączy automatycznie lewego i prawego X. 

Przygotuj notatkę dla fikcyjnego katalogu: „Przy regule ... widzimy ...; kompletna liczba składowych może być ...”. Nie zapisuj pytajnika jako tła i nie utożsamiaj pewności znanych pól z pewnością struktury całej planszy.

### 5. Dwa wycinki a pełna plansza
Pełna plansza F:
```text
X X X
. . X
X X X
```
Wycinek G obejmuje tylko pierwsze dwie kolumny F. Przepisz ten wycinek, policz składowe X przy czterech sąsiadach i porównaj z pełną planszą F. Ustal liczbę X w obu domenach. Czy grupa pozioma w pierwszym wierszu i grupa w ostatnim są połączone w wycinku? Czy są połączone w całej planszy? Wskaż konkretny ciąg przez trzecią kolumnę, który wyjaśnia odmienny wynik. Powtórz dla ośmiu sąsiadów. 
Powiedz, czy zmieniła się reguła między dwoma wynikami, czy domena. Sporządź dwie notatki z nazwą planszy i zakresem. Jeżeli dostarczono Ci tylko G i nie wiadomo nic o polach poza nim, czy da się dowieść, że górna i dolna grupa są rozłączne w nieznanej pełnej domenie? Nie rekonstruuj niewidocznych fragmentów.

### 6. Porównanie dwóch opisów
Raport R dla mozaiki H zawiera zapis „trzy składowe X, reguła cztery, plansza trzy na trzy”. Raport S zawiera „jedna składowa X, reguła osiem, plansza trzy na trzy”. Nie ma samych mozaik ani identyfikatorów wersji. Narysuj jedną papierową mozaikę, która jest zgodna z oboma opisami. Następnie narysuj dwie różne mozaiki, z których pierwsza spełnia opis R, druga opis S. Pokaż, że zgodność takich liczb nie dowodzi identyczności mozaiki. 
Wypisz, jakich informacji potrzeba, aby sprawdzić, czy oba raporty odnoszą się do dokładnie tego samego układu. Uzasadnij, dlaczego przy niezmienionej pełnej planszy przejście od reguły cztery do osiem nie może zwiększyć liczby składowych wzoru, ale analogiczne porównanie dwóch nieznanych plansz nie daje gwarancji tego kierunku. Nie wnioskuj o faktycznych obiektach, anatomii, zjawiskach klinicznych ani działaniu algorytmu; chodzi o ścisłość definicji i własności papierowych zapisów.

## Źródła
- [Rutgers University, CS 534, Binary Image Analysis](https://people.cs.rutgers.edu/~elgammal/classes/cs534/old_lectures/lecture8_binaryImageAnalysis.pdf), definicja 4- i 8-sąsiedztwa oraz spójności; stosujemy jedynie pojęcia matematyczne.
- [Oregon State University, Edwards i Lang, Digital Topology: Graph-Theoretical vs. Topological, 1990](https://sites.science.oregonstate.edu/math_reu/proceedings/REU_Proceedings/Proceedings1990/1990EdwardsLang.pdf), kontekst komplementarnych konwencji.
- [Universidad Nacional Autónoma de México, Relaciones entre píxeles: Conectividad](https://lapi.fi-p.unam.mx/assets/img/materias/RP/materialesPracticas/Distancias.pdf), ES, dodatkowy kontekst terminologiczny, nie kopiujemy grafiki ani metod.

Publiczne multimedia, metadane zweryfikowane 27.12.2026; język i afiliacja tylko tam, gdzie potwierdzone. Nie odtwarzano materiałów ani nie potwierdzono prawa kopiowania. Oglądanie jest dobrowolne, korzystamy wyłącznie z ogólnych definicji, nie metod przetwarzania obrazów.
- [NPTEL, Relationship of Adjacency and Connected Components Labeling](https://www.nptel.ac.in/courses/117105135/lesson/299546), P. K. Biswas, IIT Kharagpur, Indie, EN według metadanych, data wykładu niepotwierdzona.
- [Pixel Relations & Connectivity in Digital Image Processing](https://www.youtube.com/watch?v=AjFURMXJTbw), EC ACADEMY, metadane 2020, EN według tytułu, region niepotwierdzony.
- [What is a Component of a Graph? | Connected Components, Graph Theory](https://www.youtube.com/watch?v=q6pKCP1W0dk), Wrath of Math, 13.07.2019, EN, region niepotwierdzony; ogólna definicja składowej, bez analizy obrazów.

Grafika i animacja w pakiecie są autorskie, bez muzyki, materiałów chronionych i danych rzeczywistych.