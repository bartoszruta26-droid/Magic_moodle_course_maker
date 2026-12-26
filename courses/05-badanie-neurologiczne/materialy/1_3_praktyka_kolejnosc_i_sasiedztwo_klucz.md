# 1.3 🔑 Klucz i rubryka: liczebność, kolejność i sąsiedztwo

Klucz do [praktyki formującej](1_3_praktyka_kolejnosc_i_sasiedztwo.md). Wyniki odnoszą się wyłącznie do fikcyjnych papierowych sekwencji. Nie są odczytem aktywności neuronalnej, wynikiem pomiaru lub oceną osoby. Zawsze uzasadnij, którą reprezentację porównujesz i jaki zakres informacji pozostaje nieznany.

## A. Równe liczebności, różny porządek

Wszystkie trzy rzędy zawierają po trzy A oraz trzy B. Parametry rozpisane według konwencji otwartej:

| rząd | lista par | AA | AB | BA | BB |
|---|---|---:|---:|---:|---:|
| K1 | AA, AA, AB, BB, BB | 2 | 1 | 0 | 2 |
| K2 | AB, BA, AB, BA, AB | 0 | 3 | 2 | 0 |
| K3 | BB, BA, AA, AB, BA | 1 | 1 | 2 | 1 |

K1 i K2 rozpoczynają się A, K3 rozpoczyna się B. K1 i K2 nie mają identycznej sekwencji: już druga pozycja jest inna. Mimo zgodności histogramów pojedynczych liter każda z tych trzech sekwencji posiada inny histogram par. Poprawne zdanie: „W obrębie porównywanych trzech rzędów histogram pojedynczych znaków jest identyczny, a histogram uporządkowanych sąsiedztw różny”. Nie należy z tego tworzyć ogólnego wniosku, że dowolny histogram par zawsze odtwarza całą kolejność.

Sprawdzając własne wyniki, upewnij się, że nie zliczono par niebędących sąsiedztwami. Pozycja pierwsza i trzecia nie tworzą tu sąsiedniej pary, choć można zdefiniować inne ćwiczenie o takich relacjach. Konwencja zadania wskazuje jedynie kolejne pozycje, nie rzeczywiste odstępy czasu.

## B. Rozróżnienie dwóch kandydatów

M: AB, BB, BA, a N: BA, AA, AB. M rozpoczyna i kończy A, N rozpoczyna i kończy B. Zatem pierwsza litera wystarcza do rozróżnienia M i N. Wystarczy również ostatnia litera albo informacja o tym, czy występuje AA lub BB. Nie oznacza to, że każda sekwencja o histogramie A2/B2 może być zrekonstruowana z pierwszego znaku. Kontrprzykład: A,A,B,B i A,B,A,B rozpoczęte A, o równych histogramach; różnią się pozycją drugą i trzecią. W przypadku dwóch ustalonych kandydatów dodatkowy pojedynczy warunek może dać rozstrzygnięcie. W przypadku większej przestrzeni możliwości ten sam warunek może pozostawić kilka wyników.

W zadaniu B nie jest istotne, czy wybrano pierwszą, ostatnią literę czy typ pary. Istotne jest to, czy wybrany opis rzeczywiście odróżnia dokładnie te dwie możliwości oraz czy nie rozszerzono go na wszystkie inne sekwencje. Jeżeli ktoś poda drugi znak, także rozróżni M i N; może być inne poprawne rozwiązanie.

## C. Dwa uzupełnienia niewiadomej

Wariant P-A: A,B,A,A,B. Histogram A=3, B=2. Pary AB, BA, AA, AB (AA1, AB2, BA1, BB0). Wariant P-B: A,B,B,A,B. Histogram A=2, B=3. Pary AB, BB, BA, AB (AA0, AB2, BA1, BB1). Znane są na pewno pary pozycji 1–2 oraz 4–5, obie AB. Sąsiedztwa 2–3 i 3–4 są nieustalone w dokładnym przyporządkowaniu: przy A dostaniemy BA i AA, przy B dostaniemy BB i BA. Co ciekawe, liczba BA wynosi jeden w obu wariantach, choć różni się jego pozycja. Przy przyjętym alfabecie A/B i jednym znaku brakującym możemy jednoznacznie ustalić, że AB występuje dokładnie dwa razy w obu możliwych uzupełnieniach, nie tylko „co najmniej dwa”. Nie ustalimy natomiast częstszego znaku A/B, ponieważ oba dopuszczalne ukończenia różnią się tym wynikiem. Nie wstawiamy znaku do oryginalnego rzędu jako potwierdzonego.

Jeżeli zmienimy umowę i dopuścimy inne znaki, przestrzeń możliwych uzupełnień będzie inna. Wniosek należy podpisać: „Przy alfabecie A/B”. Uczestnik odróżnia tu nieznany fakt od faktu wspólnego wszystkim dopuszczalnym wariantom. To rozumowanie na kartach, nie metoda interpretacji klinicznego sygnału.

## D. Otwarta lista i cykl

Dla A,A,B,A,B pary otwarte to AA, AB, BA, AB. Histogram: AA1, AB2, BA1, BB0, razem cztery. Po połączeniu końca z początkiem dodajemy B→A, więc histogram cyklu: AA1, AB2, BA2, BB0, razem pięć. Liczebność pojedynczych znaków jest nadal A=3, B=2. Podpisy: „Lista otwarta pięcioelementowa: cztery pary”; „Cykl pięcioelementowy: pięć par, w tym para zamykająca BA”. Ostatni zapis wymaga jawnego przyjęcia połączenia, którego w pierwszej wersji nie ma. Różne rezultaty mogą być poprawne w swoich konwencjach. Jeśli ktoś uznał pięć par za błędne, zapytaj, czy treść zadania rzeczywiście określiła listę otwartą. W tym ćwiczeniu obie wersje są celowo sprawdzane kolejno.

## E. Rewizja

Po zamianie miejscami pola 2 (A) i 3 (B), V2=A,B,A,B,A,B. Zmieniły się dokładnie pola 2 i 3. V1 ma pary AA, AB, BB, BA, AB, czyli AA1, AB2, BA1, BB1. V2 ma AB, BA, AB, BA, AB, czyli AA0, AB3, BA2, BB0. Histogram liter w obu: A=3, B=3. Protokół „liczebności bez zmian” jest prawdziwy, lecz nie kompletny, jeśli celem jest odtworzenie porządku. Dodatkowy zapis: „W V2 zamieniono pozycję 2 z 3; nowy rząd ABABAB. Histogram znaków niezmieniony; histogram par zmieniony”. Zachowaj pierwotny rząd i oznaczenia dwóch wersji. Nie informujemy o zmianie biologicznej, jedynie o dwóch zapisach kart.

## F. Przykład spełniający warunki

Rząd F1=A,B,B,A,B,A. Rząd F2=A,B,A,B,B,A. Oba mają długość sześć, A=3, B=3, pierwszy i ostatni znak A. F1 ma pary AB, BB, BA, AB, BA; F2 ma AB, BA, AB, BB, BA. W obu histogram par jest AA0, AB2, BA2, BB1. Różnica dotyczy pól 3 i 4: F1 ma B,A, F2 A,B. Możemy odróżnić te dwa rzędy, pytając o znak na pozycji 3. Nie jest to dowód, że znajomość pozycji 3 wystarcza zawsze; w innej przestrzeni możliwych sekwencji może pozostać wiele wariantów. Konstrukcja pokazuje, że równa długość, histogram znaków, histogram par i znaki brzegowe razem nie zawsze pozwalają zrekonstruować kolejność. Inny przykład jest poprawny, jeśli obie sekwencje spełniają wszystkie warunki.

## Rubryka samooceny (12 punktów, nieoceniane)

| Zadanie | 1 punkt za | 1 punkt za |
|---|---|---|
| A | trzy poprawne histogramy par | właściwie ograniczony wniosek |
| B | poprawne pary i pozycje brzegowe | kontrprzykład rekonstrukcji |
| C | oba poprawne uzupełnienia | rozróżnienie pozycji i łącznej liczebności |
| D | dwa poprawne zestawy par | jawna konwencja |
| E | poprawny V2 i pary | zachowanie wersji |
| F | dwa poprawne kontrprzykłady | wyjaśnienie ograniczenia |

Wskaż jedną umiejętność do powtórzenia na kolejnej papierowej talii. Nie interpretuj wyniku jako kwalifikacji lub oceny klinicznej. Źródła i metadane: [OpenStax 12.1](https://openstax.org/books/anatomy-and-physiology/pages/12-1-basic-structure-and-function-of-the-nervous-system), [NCBI Temporal Coding](https://www.ncbi.nlm.nih.gov/sites/books/NBK55968/), [Harvard film 2017](https://www.youtube.com/watch?v=EVMbro2wblU) EN, [Neuroscientifically Challenged 2023](https://www.youtube.com/watch?v=5p9ucgRDie8) EN, [MIT OCW Visual Neuroscience](https://ocw.mit.edu/courses/res-9-003-brains-minds-and-machines-summer-course-summer-2015/resources/tutorial-1-leyla-isik-introduction-to-visual-neuroscience/) EN, [MIT OCW Computational Roles](https://ocw.mit.edu/courses/res-9-003-brains-minds-and-machines-summer-course-summer-2015/resources/lecture-1-1/) EN. Bez oglądania, kopiowania i deklaracji otwartej licencji indywidualnych nagrań. 
