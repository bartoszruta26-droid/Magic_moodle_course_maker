# 7.11 | 🔑 Klucz samokształceniowy: granice słów i własność prefiksowa

Klucz do [praktyki](7_11_praktyka_granice_slow_i_prefiks.md), wyłącznie fikcyjne papierowe słowa A/B. Bez realizacji klinicznej, rzeczywistych dokumentów i systemów informatycznych. Bez punktów. Inne przykłady są poprawne przy zachowaniu reguł.

## Stacja A

| Słownik | Właściwe relacje prefiksu | Pasek ABA | Własność braku prefiksów |
|---|---|---|---|
| U | brak | A\|BA (P,Q) | tak |
| V | A jest początkiem AB | A\|BA (P,R) albo AB\|A (Q,P) | nie |
| W | brak | nie ma pełnego podziału, AB oraz niepełne A | tak |

**A1–A2.** W U pierwsza litera A stanowi słowo; BA i BB zaczynają się inaczej. W W dwa długie słowa AA, AB rozpoczynają się od A, którego nie ma wśród pełnych słów, zaś B jest innym pierwszym znakiem. V jest dwuznaczny, chociaż wszystkie trzy słowa są różne. W W dla ABA wymuszone pierwsze słowo to AB; pozostaje A, które nie tworzy pełnego słowa. Nie należy jednak redukować tego niekompletnego paska do samej figury Q i udawać, że zapisano kompletną listę.

**A3.** W V dwa podziały mają po dwa słowa. Znajomość liczby figur nie usuwa dwuznaczności. Jawne położenie separatora po pierwszym albo drugim znaku rozstrzyga między podziałami. Informacja o intencji autora musi pochodzić spoza niejednoznacznego paska; nie wolno jej odgadnąć tylko dlatego, że jedna lista wydaje się wygodniejsza.

**A4.** AB w V można odczytać jako Q. Alternatywa A|B nie jest poprawna, ponieważ B nie jest słowem V. Jednoznaczność tego jednego paska nie dowodzi jednoznaczności całego słownika, czego kontrprzykładem jest ABA.

**A5.** W słowniku W: B|AA|AB|B, czyli R,P,Q,R. Przykład innego paska z trzema figurami: B|AB|AA daje BABAA, R,Q,P. Nie może istnieć drugi pełny podział tego samego paska pod W, ponieważ brak relacji prefiksu wymusza identyczność pierwszych słów dowolnych dwóch poprawnych podziałów, a następnie identyczność kolejnych.

**A6.** „V przypisuje figurom P,Q,R trzy różne słowa A,AB,BA. Mimo to słownik nie gwarantuje jednoznaczności sklejonych pełnych pasków, ponieważ ABA ma dwa pełne podziały: A|BA i AB|A”. 

## Stacja B

**B1.** R0: A jest właściwym prefiksem AB i ABB, a AB jest prefiksem ABB. Żadne z trzech słów nie jest właściwym sufiksem innego. A kończy się A, pozostałe kończą się B; AB nie jest sufiksem ABB, bo dwuliterowy koniec ABB to BB. Relacja sufiksu dotyczy całego przypisanego krótszego słowa, nie wyłącznie wspólnej końcowej litery.

**B2.** Od końca ABB (R), następnie AB (Q), następnie A (P). Po odwróceniu kolejności odczytanych nazw otrzymujemy P,Q,R: A|AB|ABB. Sklejenie daje AABABB. Wypisane od początku karty w kolejności R,Q,P dałyby ABBABA, inny pasek. Odczyt od końca rozstrzyga granice, nie zmienia kolejności znaczeniowej.

**B3.** Gdyby dwa pełne podziały tego samego paska miały różne ostatnie słowa, krótsze z nich musiałoby być końcową częścią dłuższego. Brak właściwych sufiksów wyklucza taką sytuację. Po usunięciu identycznych ostatnich słów pozostaje ten sam krótszy pasek, wobec którego argument się powtarza. Ponieważ słowa są niepuste, usuwanie kończy się po skończonej liczbie kroków; nie może pozostać pusty pasek w jednym podziale, lecz niepuste słowa w drugim. To argument dla wszystkich skończonych pełnych pasków, nie tylko sprawdzonych przykładów.

**B4.** R1: A jest prefiksem AB, BB jest prefiksem BBA; A jest sufiksem BBA. ABBA ma dwa kompletne podziały: A|BBA (P,R) oraz A|BB|A (P,S,P). Dopisanie A do obu list daje ten sam pasek ABBAA i nadal dwie listy. AB|BA jest niepoprawne, ponieważ BA nie jest przypisanym słowem R1. To dowód konkretnej dwuznaczności, a nie samo wskazanie relacji prefiksowej.

**B5.** AA=A|A, AB to Q (AB), BA nie ma poprawnego pełnego podziału, BB również nie ma poprawnego pełnego podziału, ponieważ każdy przypisany napis zaczyna się A. Własność jednoznaczności mówi o co najwyżej jednym podziale; istnienie podziału musi być sprawdzone osobno.

**B6.** „Brak właściwych prefiksów wystarcza do jednoznacznego odczytu pełnych zgodnych pasków od początku. Brak właściwych sufiksów również wystarcza, z analogicznym argumentem od końca. R0 ma prefiksy, lecz nie ma właściwych sufiksów, więc jest jednoznaczny bez własności prefiksowej”. Nie wolno mylić warunku wystarczającego z definicją konieczną.

## Stacja C

| Katalog | K | Możliwy słownik prefiksowy? |
|---|---:|---|
| C1 | 1/2+1/4+1/4=1 | tak |
| C2 | 1/2+1/4+1/8+1/8=1 | tak |
| C3 | 1/2+1/2+1/4=5/4 | nie |
| C4 | 1/4+1/4+1/8=5/8 | tak |

**C1–C2.** Dla C2 poziom trzeciej warstwy to AAA,AAB,ABA,ABB,BAA,BAB,BBA,BBB. A zajmuje pierwsze cztery przedłużenia; BA zajmuje BAA i BAB; BBA zajmuje jeden napis i BBB jeden napis. Obszary są rozłączne, razem obejmują osiem, czyli K=8/8. 

**C3.** A zajmuje AA,AB; B zajmuje BA,BB. Wszystkie cztery napisy na poziomie drugim są już zajęte. Trzecie słowo o długości dwa wymaga dodatkowego piątego miejsca, niemożliwego w dwuliterowym alfabecie. Zmiana nazw figur nie usuwa ograniczenia, ponieważ wynika ono wyłącznie z długości i liczby dostępnych znaków.

**C4.** Na przykład AA, AB, BBA. Dwa wybrane krótkie słowa zajmują AAA,AAB,ABA,ABB, a długie słowo BBA zajmuje BBA. Pozostają BAA,BAB,BBB; każdy z tych trzech można dodać osobno bez naruszania własności prefiksowej. Przykładowo dodaj BBB. Inne rozwiązanie poprawne, jeżeli pokazano brak właściwych prefiksów.

**C5.** U i V mają K=1. Twierdzenie gwarantuje możliwość istnienia słownika z tymi długościami, co pokazuje U. Nie twierdzi, że konkretne napisy V są właściwe. Dla V dwa podziały ABA obalają jednoznaczność. W tej sytuacji samo K nie jest testem właściwości konkretnych słów.

**C6.** „K>1 wyklucza słownik prefiksowy, a według warunku Krafta–McMillana także każdy jednoznacznie odczytywalny słownik o tych długościach. K≤1 oznacza, że istnieje pewien słownik prefiksowy o zadanych dodatnich długościach; trzeba odrębnie sprawdzić, czy już zaproponowane słowa są jednoznaczne”. 

## Stacja D

**D1.** AABA=A|A|BA (P,P,Q), długości 1,1,2 i trzy figury; BBAA=BBA|A (R,P). BB nie jest pełnym słowem T, lecz jest początkiem BBA. W pełnym skończonym zapisie nie można go nazywać R, dopóki brak A. Jako fragment od początku dłuższego paska może zostać poprawnie uzupełniony.

**D2.** Po sklejeniu ABA BB powstaje ABABB: A|BA|BB. Dwa pierwsze słowa są pewne, końcowe BB to początek BBA. Dodanie A umożliwia trzecią figurę R. Jeśli jednak pasek został określony jako kompletny, ABABB nie jest pełną poprawną wiadomością w tym słowniku. Odstęp typograficzny nie ustanawia separatora, skoro nie przypisano mu takiej roli.

**D3.** ABBBA zaczyna się od A, po czym pozostaje BBBA. Pierwsze trzy litery pozostałej części to BBB. Nie jest to słowo T ani prefiks żadnego przypisanego słowa. Dłuższym słowem rozpoczynającym się BB jest tylko BBA, a trzecia litera już jest B. Dopisanie znaków po końcu paska nie zmieni błędnej trzeciej litery tego fragmentu; brak pełnego podziału pozostaje. To inny przypadek niż niepełne BB.

**D4.** A|BA oznacza P,R, zaś AB|A oznacza Q,P. Jawna kreska rozróżnia interpretacje. Jeżeli wcześniej kreska nie była podana, jej późniejsze wstawienie może być proponowaną interpretacją, ale nie odczytem pierwotnego paska. W raporcie należy zachować obie możliwości albo jawnie uzyskać dodatkowe założenie o granicy.

**D5.** P oraz Q mają to samo pojedyncze słowo A, więc A|BA pozwala odczytać listę P,R albo Q,R. Granice słów są pewne, ale przypisanie nazwy nie jest jednoznaczne. Naruszono warunek różności słów przypisanych odmiennym figurom. 

**D6.** „AABA ma pełny jednoznaczny podział A|A|BA. BB nie tworzy pełnego słowa, ale może być początkiem BBA i ma potencjalne dokończenie A. BBB od początku nowego słowa nie jest żadnym pełnym słowem ani początkiem pełnego słowa T”. Tekst rozróżnia świadomie elementy kompletne, fragment możliwy do kontynuacji i fragment niezgodny z regułą.

## 🌱 Rubryka samodzielnej nauki

| Umiejętność | Wyjaśniam samodzielnie | Potrzebuję jednego przykładu | Wracam do teorii |
|---|---|---|---|
| Prefiks i granice | Rozpoznaję właściwą relację i dowód | Potrzebuję tabeli A | Mylę pierwszą literę z całym słowem |
| Jednoznaczność | Rozumiem dowód od końca i kontrprzykład | Wracam do R0 i R1 | Wnioskuję o całości z jednego paska |
| Kraft | Odróżniam istnienie pewnego słownika od własności konkretnego | Liczę obszary przedłużeń | Myślę, że K≤1 potwierdza każdy słownik |
| Pełność | Rozróżniam niepełny i sprzeczny fragment, zachowuję status granic | Potrzebuję przykładów BB i BBB | Dopisuję brakujące znaki bez podstawy |

Wybierz stację do ponownego wykonania; informacja zwrotna ma wspierać rozumienie, nie ocenę zawodową. Źródła i materiały multimedialne opisano w [praktyce](7_11_praktyka_granice_slow_i_prefiks.md).
