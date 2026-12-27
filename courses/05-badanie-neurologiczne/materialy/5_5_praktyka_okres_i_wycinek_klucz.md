# ✅ 5.5 — Okres wzoru i ślepe miejsca wycinka: klucz

Samodzielna praktyka, bez punktów. Pracujemy na fikcyjnych liczbach i jawnych indeksach. Nie jest to klucz do badania ani interpretacji wyniku osoby. W każdym zadaniu wskazujemy granicę między kompletnym wzorem a jego wycinkiem; nie uznajemy hipotetycznego uzupełnienia za informację źródłową.

## A. Własności niezależne

**A1.** P: 0,2,0,-2,0,2,0,-2. Q: 0,4,0,-4,0,4,0,-4. R: 2,-2,2,-2,2,-2,2,-2. Okresy P i Q wynoszą 4, R wynosi 2. Dla P przesunięcie o 2 łączy wprawdzie oba zera, ale 2 oraz -2 nie są sobie równe. Podobnie Q. Przesunięcie o 1 albo 3 również nie odtwarza całego bloku. Dla R przesunięcie o 1 zmienia znak. Liczba ośmiu wypisanych pól to długość prezentowanego fragmentu, nie minimalny okres powtarzanego paska.

**A2.** P: A=2, rozstęp=4; Q: A=4, rozstęp=8; R: A=2, rozstęp=4. P i Q mają ten sam okres. P i R mają równą amplitudę oraz rozstęp. W żadnym z tych zestawień nie należy wpisywać równości samych pasków; każda relacja dotyczy odpowiedniej kolumny. Można narysować trzy osobne pary nawiasów na tabeli i podpisać wielkości.

**A3.** Pierwsze zdanie jest fałszywe: 2 oraz 4 różnią się, ale okres wynosi w obu przypadkach 4. Drugie zdanie też jest fałszywe: amplituda P i R jest równa 2, lecz P ma przy indeksie 0 wartość 0, a R wartość 2, oraz oba mają różne okresy. Poprawne podpisy: „P i Q różnią się A przy tym samym T” oraz „P i R mają to samo A, ale różne T i wartości na części wspólnych indeksów”.

**A4.** Przykład bloku [2,0,-2,0]. A=2 względem zera, rozstęp=4. Przesunięcie o 1 lub 3 porównuje 2 z zerem, przesunięcie o 2 porównuje 2 z -2. Okres minimalny wynosi 4. Wszystkie trzy parametry są zgodne z parametrami P, lecz przy ustalonym indeksie 0 wartości P oraz tego bloku są różne. Same parametry nie kodują całej kolejności. Inne rozwiązania też są poprawne, jeżeli spełniają warunki zadania.

## B. Selekcja i utrata informacji

**B1.** Parzyste M,N,O: [0,0,0,0]. Nieparzyste M: [5,-5,5,-5]; N: [0,0,0,0]; O: [5,5,5,5]. Minimalne okresy pełnych bloków: M=4, N=1, O=2. W O blok czteropolowy składa się z dwukrotnego powtórzenia [0,5]. Pamiętaj, że deklaracja powtarzanego bloku daje tu informację o kontynuacji, której sam wycinek nie zawiera.

**B2.** Wszystkie trzy pary M/N, M/O, N/O są zgodne na indeksach parzystych. Pierwsze indeksy rozróżniające w wycinku nieparzystym: M/N indeks 1 (5 wobec 0), M/O indeks 3 (-5 wobec 5), N/O indeks 1 (0 wobec 5). Nie ma żadnych dwóch równych pełnych list z nieparzystych indeksów, ale pierwszy wspólny punkt 1 sam nie rozdziela M od O.

**B3.** Pełne bloki: M A=5, rozstęp=10; N A=0, rozstęp=0; O A=5, rozstęp=5. Wszystkie wycinki parzyste mają A=0 i rozstęp=0, lecz to nie zachowuje właściwości pełnych M i O. Nieparzyste: M A=5, rozstęp=10; N A=0, rozstęp=0; O A=5, rozstęp=0. O daje stale 5 na wybranych polach, więc największa wartość bezwzględna wynosi 5, ale maksimum i minimum są identyczne. Nie utożsamiamy odległości od zera z zakresem zmian.

**B4.** Po pierwszym wycinku zgodne są wszystkie trzy hipotezy. Indeks 3 jest -5 dla M, 0 dla N, 5 dla O. Zatem dodatkowy zapis 5 pozwala wybrać O spośród trzech wymienionych bloków. Uczciwa odpowiedź brzmi „O jest jedynym zgodnym kandydatem z jawnej trójki”, a nie „z tej próbki ustalono cały dowolny przebieg”. Inny niewymieniony blok może też mieć zero na parzystych polach i 5 pod indeksem 3.

## C. Tożsamość indeksów

**C1.** Po wstawieniu liczb na rzeczywiste pozycje otrzymujemy [1,3,2,-1,1,3,2,-1]. Porównanie odpowiadających pól 0 z 4, 1 z 5, 2 z 6, 3 z 7 daje tę samą liczbę w każdej parze. Złączenie nie wymaga zgadywania ani przesuwania wartości.

**C2.** Błędne sklejenie: [1,2,1,2,3,-1,3,-1]. Niezgodności na indeksach 1,2,3,4,5,6. Obie listy składają się z tego samego zestawu liczb wraz z powtórzeniami, więc maksimum wynosi 3 i minimum -1, rozstęp 4. Sam rozstęp nie wykrywa zamiany uporządkowania. Poprawność należy sprawdzić w poszczególnych pozycjach, nie tylko przez porównanie wskaźników zbiorczych.

**C3.** Pierwszy wariant z listą [1,2,1,2] na parzystych indeksach daje [1,3,2,-1,1,3,2,-1]. Drugi wariant z [3,-1,3,-1] na parzystych daje [3,1,-1,2,3,1,-1,2]. Każdy zachowuje kolejność liczb wewnątrz listy oraz przypisuje ją do innej grupy indeksów. Bez niezależnej informacji, która grupa jest która, oba warianty są możliwe. To odrębna trudność od samego liczenia A.

**C4.** Model nagłówka: „C; zakres 0–7, indeks początkowy 0; A: kopia katalogu C, 0/2/4/6; B: kopia katalogu C, 1/3/5/7; wartości uporządkowane według podanych indeksów”. Gdy brakuje identyfikatora grupy, istnieje więcej niż jedno przypisanie list. Gdy identyfikator jest znany, lecz rozstęp błędny, można sprawdzić maksimum i minimum. Metadane pomagają odtworzyć sposób zapisu, ale nie są same w sobie weryfikacją arytmetyczną.

## D. Dwa kompletne uzupełnienia

**D1.** Znane minimum -2, maksimum 0, A=2, rozstęp=2 na znanych indeksach. Są to dolne ograniczenia odpowiednich wielkości dla pełnych ośmiu pól: dodatkowe liczby nie zmniejszą dotychczasowego zbioru wartości. Nie znamy górnego ograniczenia bez dodatkowych założeń o dopuszczalnych liczbach w brakujących miejscach. Wynik należy podpisać „wyłącznie znane pola”. 

**D2.** Pierwsze uzupełnienie D(1)=2, D(5)=2; [0,2,0,-2,0,2,0,-2] ma A=2 i bloki 0–3 oraz 4–7 identyczne. Drugie D(1)=7, D(5)=1; [0,7,0,-2,0,1,0,-2] ma A=7, a przy porównaniu indeksów 1 i 5 widoczną różnicę. Wszystkie pozostałe indeksy są nietknięte. Rozstęp pierwszego uzupełnienia wynosi 4, drugiego 9. Obie kompletne propozycje spełniają ograniczenia zapisanych pól, zatem same znane pola nie rozstrzygają między nimi.

**D3.** Zero nie jest wartością znaną w indeksach 1 i 5. Można przetestować scenariusz z zerami, ale oznacz kolumnę kopii jako „hipoteza H0”, a pola 1,5 jako dopisane, pozostawiając znak zapytania w źródłowej tabeli. Wynik policzony dla H0 nie jest odczytem brakujących danych. Jedno możliwe uzupełnienie nie oznacza, że wszystkie inne są sprzeczne.

**D4.** Przykłady: powtarzany [0,0] ma minimalny okres 1; powtarzany [0,3] ma minimalny okres 2; powtarzany [0,3,0,-3] ma okres 4. Każdy może utworzyć osiem pól z zerami na parzystych pozycjach. Wnioski o całym nieograniczonym wzorze wymagają deklaracji powtarzania odpowiedniego bloku. Obserwacja skończonych ośmiu pól sama nie gwarantuje, jak będą wyglądały pola późniejsze.

## E. Projekt i nowe hipotezy

**E1.** J1: A=2, rozstęp=4. J2: A=6, rozstęp=8 (6 minus -2). J3: A=4, rozstęp=6. Wspólny wycinek parzysty ma maksimum 2, minimum -2, A=2, rozstęp=4. Nie zmieniaj znaku -2 w tabeli, żeby otrzymać wyłącznie wartości dodatnie.
**E2.** Indeks 1: J1=0, J2=6, J3=0, zatem J1 i J3 są nierozróżnialne. Indeks 3: J1=0, J2=6, J3=4, więc każda hipoteza ma inną wartość. Ten wniosek jest ograniczony do zadanego katalogu. Nie mówi, jakie indeksy są potrzebne w innych problemach.
**E3.** Przykład J4=[2,8,-2,0]. A=8 i rozstęp=10, okres 4 (już przy przesunięciu o 2 porównujemy 2 i -2; przesunięcia o 1 i 3 również nie zachowują wszystkich pozycji). Na indeksie 3 J4 daje 0 jak J1. Wśród czterech hipotez poprzedni wybór nie rozróżnia ich wszystkich. Indeks 1 dodatkowo rozdziela J1 i J4 w tej jawnej tabeli.
**E4.** „Wycinek zachowuje liczby na jawnych indeksach. Nie dowodzi równości pełnych bloków ani ich amplitud. Wnioski odnoszą się wyłącznie do zamkniętego katalogu fikcyjnych plansz.” Odpowiednik tekstowy powinien zawierać wszystkie wartości oraz indeksy; animacja nie może być jedynym źródłem żadnej odpowiedzi.

## 🔁 Rubryka samooceny

Oznacz „samodzielnie”, „po podpowiedzi”, „wracam do zadania” przy każdym celu, bez sumowania.
| cel | oznaka opanowania | następna próba |
|---|---|---|
| Okres | sprawdzasz cały powtarzany blok | porównaj przesunięcia o 1,2,3 |
| Amplituda | odróżniasz A od rozstępu przy stałej liczbie 5 | oblicz O na obu wycinkach |
| Selekcja | podajesz indeks i liczbę | wypisz B1 ponownie w tabeli |
| Rozróżnienie | podajesz kontrprzykład dla wspólnego wycinka | porównaj J1 i J4 |
| Nieznane | oddzielasz dolne ograniczenie i hipotezę | uzupełnij D alternatywnie |

Źródło ogólne: [MIT OCW, Sampling](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/), EN, 2011; [OpenStax – Fale biegnące](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/16-1-fale-biegnace), PL. [Pi-stacja – Amplituda i okres](https://www.youtube.com/watch?v=ng99_oZ3AHY), PL, 2021; metadane sprawdzone, prawa i odtwarzanie niezweryfikowane.