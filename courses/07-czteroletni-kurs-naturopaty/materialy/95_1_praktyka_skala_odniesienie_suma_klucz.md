# 95.1. 🔑 Klucz i rubryka samooceny: skala, odniesienie, suma

Materiał wyłącznie do nauki pojęć matematycznych związanych z akustyką. Nieoceniane zadania, bez progu zaliczenia; nie zawierają realnych dźwięków ani danych ludzi. Nie służą ocenie słuchu, aparatury lub decyzjom medycznym. Rozwiązania odnoszą się do umownych żetonów, nie wartości pomiarowych. Porównaj z [kartą uczestnika](95_1_praktyka_skala_odniesienie_suma.md).

## 1. Przyrost i skala

| karta | X/X0 | L w punktach |
|---|---:|---:|
| A | 0,5 | -3,01 |
| B | 1 | 0 |
| C | 2 | 3,01 |
| D | 4 | 6,02 |
| E | 10 | 10 |
| F | 11 | 10,41 |
| G | 0 | brak skończonego L |

A ma pięć żetonów, mniej niż odniesienie dziesięć. Nie oznacza ilości ujemnej. B ma dokładnie tyle, ile wartość odniesienia; zero odnosi się do logarytmu ilorazu jeden. G nie ma żetonów w modelu. Logarytm zera nie osiąga skończonej liczby rzeczywistej; nie należy przypisywać tej karcie L=0 ani traktować jej jak nieodczytanej etykiety. To trzy odrębne sytuacje: odczyt ilości dodatniej poniżej odniesienia, odczyt ilości równej odniesieniu oraz znane zero ilości. Czwarta sytuacja, nieodczytana ilość, nie występuje w tym zestawie.

B→C daje iloraz 2 i przyrost poziomu ≈3,01. E→F daje iloraz 1,1 i przyrost ≈0,41. W obu przypadkach przyrost bezwzględny wynosi 10 żetonów, ale pierwszy iloraz jest większy, zatem większy jest jego przyrost L. C→D daje iloraz 2 i przyrost 3,01, mimo że przyrost liczbowy wynosi 20 żetonów. Wniosek: przy ustalonym odniesieniu takie same przyrosty poziomu odpowiadają takim samym proporcjom, nie takim samym zmianom ilości.

Przykład prostego komunikatu: „Jeden przyrost oznacza podwojenie liczby żetonów, drugi dodanie jednej dziesiątej dotychczasowej liczby. Obie zmiany są po dziesięć żetonów, lecz w stosunku do wartości wcześniejszej są różne.” Nie sformułujemy na tej podstawie komunikatu o subiektywnym odczuwaniu dźwięku.

## 2. Odniesienie

| pojemnik | R1 (10) | R2 (20) | R3 (5) |
|---|---:|---:|---:|
| P | 0 | -3,01 | 3,01 |
| Q | 3,01 | 0 | 6,02 |
| R | 6,02 | 3,01 | 9,03 |

Przejście R1→R2 odejmuje 10·log10(20/10)≈3,01 od każdej etykiety. Iloraz z tym samym X został podzielony przez dwa. R1→R3 dodaje około 3,01, ponieważ odniesienie zmniejszyło się dwukrotnie. Gdy porównujemy Q/R1 i Q/R2, wynik różni się, choć X jest identyczne. Najpierw należy wskazać, czy interesuje nas zmiana X, czy zmiana opisu X.

P/R1 i Q/R2 mają zero, lecz odpowiednio 10 i 20 żetonów. R/R1 oraz Q/R3 mają ten sam poziom 6,02, ponieważ oba ilorazy wynoszą 4, mimo różnych ilości. To bezpośrednio wykazuje, że określony poziom nie identyfikuje dodatniej ilości, gdy odniesienie nie jest podane. Z przyjętym założeniem, że 3,01 oznacza iloraz 2 i wybór ogranicza się do R1/R2/R3, Z może mieć odpowiednio 20,40 lub 10 żetonów. Czwarty nieznany katalog rozszerzyłby zbiór możliwości. Nie można uczciwie wskazać jednej z tych ilości bez dodatkowej informacji.

Przykładowa etykieta: „wielkość: liczba żetonów; iloraz: 2; odniesienie: 10 żetonów; wersja: R1; L≈3,01”. Na Z brak odniesienia i wersji. Możemy warunkowo odtworzyć iloraz z poziomu, ale nie rzeczywistą ilość. Pamiętaj, że zaokrąglona etykieta jest aproksymacją, a nie dokładnym równaniem. Przy dokładnej liczbie 3,01 iloraz wyniósłby około 1,99986; w zadaniu celowo przyjęto uproszczone założenie o zapisie ilorazu dwa.

## 3. Suma a iloczyn

| zestaw | suma X | iloraz sumy | L sumy |
|---|---:|---:|---:|
| J | 20 | 2 | 3,01 |
| K | 40 | 4 | 6,02 |
| M | 70 | 7 | 8,45 |
| N | 120 | 12 | 10,79 |

W J dwa woreczki po 10 mają indywidualnie L=0, lecz razem L≈3,01. W K dwa woreczki po 20 mają indywidualnie L≈3,01, razem L≈6,02. Różnica sumy i jednej równej części wynosi około 3,01 w obu przypadkach. Trzeci pusty woreczek nie zmienia sumy ilości, ale nie ma skończonego poziomu. Nie dodajemy do niego sztucznego poziomu zero, ponieważ zero odpowiada X=X0. Przy wspólnym odniesieniu podwojenie wszystkich ilości podwaja sumę i dodaje około 3,01 do poziomu sumy.

Dla M indywidualne poziomy wynoszą 0;3,01;6,02. Ich suma to ≈9,03, odpowiadająca iloczynowi ilorazów 1·2·4=8. Poziom sumy 70 żetonów odpowiada ilorazowi 7 i wynosi ≈8,45. W ogólności logarytm iloczynu to suma logarytmów; nie istnieje analogiczne proste równanie dla logarytmu sumy. W szczególnych konfiguracjach dwie różne metody mogą dać ten sam wynik, co nie utożsamia działań. W K akurat iloczyn ilorazów 2·2=4 i ich suma 2+2=4; identyczny wynik stanowi tu przypadek szczególny, nie regułę.

Trzy przykładowe rozkłady 60 żetonów to (10,50),(20,40),(30,30). Indywidualne L wynoszą odpowiednio około (0;6,99), (3,01;6,02), (4,77;4,77), ale wspólny poziom sumy dla wszystkich wynosi około 7,78. Z pojedynczej sumy nie wyznaczymy rozkładu. Założenie: woreczki są rozłączne, wszystkie ilości podano w tej samej jednostce i mają być dodane. Jeśli rozłączność jest nieustalona, notatka brzmi „suma jest obliczeniem pod warunkiem rozłączności składników”. Powyższej relacji nie stosuje się jako instrukcji łączenia rzeczywistych fal lub ustawiania urządzeń.

## 4. Kwadrat i pole

| kwadrat | a | X | X/X0 | L | B |
|---|---:|---:|---:|---:|---:|
| S | 1 | 1 | 0,25 | -6,02 | -6,02 |
| T | 2 | 4 | 1 | 0 | 0 |
| U | 4 | 16 | 4 | 6,02 | 6,02 |
| W | 6 | 36 | 9 | 9,54 | 9,54 |

X/X0=(a/a0)². Właściwość logarytmu potęgi prowadzi do 10·log10((a/a0)²)=20·log10(a/a0). Błędne zastosowanie współczynnika 10 do ilorazu boków U daje ≈3,01, czyli połowę poprawnego poziomu. Można to wykryć przez powrót do modelu geometrycznego: cztery razy większe pole i dwa razy większy bok są różnymi ilorazami, nie zamiennymi pojęciami.

Gdy X=3a² oraz X0=3a0², iloraz nie zmienia się, ponieważ ten sam czynnik trzy skraca się w liczniku i mianowniku. Gdy X=a², ale X0=10, dla U otrzymujemy 16/10=1,6 i L≈2,04. Wciąż a/a0=2, więc B≈6,02. Formuły przestały być równe, gdyż niezależne odniesienie X0 nie jest kwadratem podanego a0. Niedookreślony współczynnik i niezgodne odniesienia są istotne przy matematycznej interpretacji etykiet. Nie wystarczy wybrać większego współczynnika, by „dopasować” wynik.

Podwojenie boku powiększa pole cztery razy i poziom o około 6,02. Podwojenie pola odpowiada pomnożeniu boku przez pierwiastek z 2, około 1,414. Poziom pola wzrasta wtedy o około 3,01. Wniosek dotyczy zależności geometrycznej; nie przedstawia zaleceń technicznych albo klinicznych.

## 5. Od etykiety do ilości

Dla X0=5 etykietom 0,10,20 odpowiadają 5,50,500 żetonów. Pierwsze przejście dodaje 45, drugie 450; oba mnożą ilość przez dziesięć, dlatego odpowiadają takiej samej różnicy poziomu, równej dziesięć. Dla X0=20 etykieta 10 odpowiada 200 żetonom, nie 50. Oznaczenie poziomu bez odniesienia jest niepełne.

Przy zadanym zaokrągleniu 9,5≤L<10,5: 10^0,95≤X/X0<10^1,05, czyli około 8,913≤X/X0<11,220. Dla X0=5 ilość mieści się od około 44,56 do mniej niż 56,10. Ten przedział opisuje wyłącznie konsekwencję przyjętej reguły zapisu matematycznego. Nie jest wyznaczoną doświadczalnie niepewnością i nie uprawnia do ustalenia parametru fizycznego ani klinicznego. Granice przybliżone: dolna włączona, górna wyłączona zgodnie z konwencją zadania.

Przykład komunikatu prostym językiem: „Ilość mówi, ile żetonów jest w pojemniku, a poziom przedstawia stosunek ilości do określonej wartości odniesienia na skali logarytmicznej. Poziom zerowy oznacza równość z odniesieniem, nie brak żetonów. Jeśli porównujemy różne odniesienia, trzeba najpierw ustalić ich wartości; sumujemy ilości, jeśli zadany model pozwala je dodać. Opis matematyczny wielkości fizycznej nie określa sam przez się indywidualnej percepcji.” 

## 🪞 Rubryka samooceny (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawna tabela poziomów i wyjaśnienie dwóch znaczeń zera.
- **2 pkt:** obliczenie przyrostów i porównanie wzrostów względnych.
- **2 pkt:** uzupełnione wersje odniesień oraz niejednoznaczność etykiety Z.
- **2 pkt:** poprawne sumy, wyjaśnienie iloczynu i przykład rozkładów.
- **2 pkt:** wykazanie zależności kwadratowej i zgodności odniesień.
- **2 pkt:** odtworzony przedział zaokrąglonego zapisu oraz jasna notatka z granicami zastosowania.

Nie ustala się ocen, zaliczeń czy uprawnień. Zaznacz, gdzie rozumiesz wynik, ale gubisz uzasadnienie. Powtórz tylko odpowiedni typ kart, zamiast mechanicznego powtarzania wszystkich obliczeń.

## 🎬 Interaktywna infografika

Rzeczywisty pakiet treści [95.1 H5P](../h5p/95_1_praktyka_cztery_warstwy_skali.h5p) bazuje na zweryfikowanym lokalnym wzorcu kursu, z czterema hotspotami, czterema kolejno dostępnymi fazami, trzema pytaniami i indywidualnym feedbackiem; oryginalny GIF bez audio, cztery fazy po 0,8 s, jednokrotne odtworzenie, alternatywa tekstowa. Odtwarzanie animacji nie jest wymagane. Wariant tekstowy: 1. ilość X, 2. odniesienie X0, 3. poziom z ilorazu, 4. suma ilości z ponownym przeliczeniem poziomu. Ćwiczenie końcowe: dwie karty z L=0, odniesienia 10 i 20, podaj różne ilości i uzasadnij. Dalsza praktyka: stacje i [samotest](95_1_praktyka_skala_odniesienie_suma.gift). Własna [grafika SVG](../assets/95_1_praktyka_skala_odniesienie_suma.svg) obejmuje wszystkie fazy również bez animacji.

Zgodność biblioteki i struktury zweryfikowano statycznie, nie importowano do Moodle i nie testowano renderu w Moodle. Źródła oraz cztery publiczne odsyłacze multimedialne opisane w [karcie uczestnika](95_1_praktyka_skala_odniesienie_suma.md). Podstawy matematyczne: [NIST §4](https://www.nist.gov/pml/special-publication-330/sp-330-section-4) i [OpenStax PL](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/17-3-natezenie-dzwieku). Nie reprodukowano obrazów, nagrań, muzyki ani dźwięku. Autorska grafika i animacja bez zapożyczonych zasobów.
