# 4.2. Klucz: różnica dyskretna i suma teleskopowa

## 🧭 Jak korzystać z klucza

Przed odsłonięciem odpowiedzi rozwiąż stacje samodzielnie. Poniższe liczby są wyłącznie elementami fikcyjnego katalogu; klucz nie zawiera danych, oceny ani instrukcji rzeczywistych badań. Korzystaj z tabeli, znaków i opisów niezależnie od animacji. Nie oceniamy osoby ani jej kompetencji klinicznych. Porównujemy jedynie poprawność rachunku oraz jego uzasadnienie. 

### Stacja 1. Dwie zgodne listy różnic

W obu wydrukach przejścia A→B, B→C, C→D, D→E, E→F mają odpowiednio różnice +6, −3, 0, −8, +7. W pierwszej wersji obliczamy je jako 21−15, 18−21, 18−18, 10−18, 17−10. W drugiej wersji rachunki są 24−18, 21−24, 21−21, 13−21, 20−13. Każdy wydruk ma sześć wartości, ale pięć różnic. Suma różnic jest 6−3+0−8+7=2. Z końców pierwszej wersji otrzymamy 17−15=2, z drugiej 20−18=2. Pierwsze oraz ostatnie wartości są różne. Zgodność całej listy D nie jest zatem identycznością listy C.

Trzeci wydruk z początkiem 4 to 4,10,7,7,−1,6. Ujemny indeks jest w tej fikcyjnej umowie dopuszczalny: nic nie opisuje rzeczywistej ilości, nie wymaga korygowania znaku. Czytelnik może sprawdzić, że różnica wspólnego przesunięcia każdej sąsiedniej pary jest zerowa. W trzecim wydruku również suma różnic wynosi 2. Każda lista powstała przez przesunięcie pierwotnej o stałą, ale różnice nie pozwalają tej stałej określić. 

Jeżeli uczestnik napisał, że równy początek wynika z równych różnic, powinien zauważyć, że zachowane początki 15 i 18 stanowią bezpośredni kontrprzykład. Jeżeli obliczył sześć różnic, prawdopodobnie dopisał nieistniejący poprzednik A. Zdefiniowanie zewnętrznego poprzednika byłoby innym zadaniem z dodatkowymi założeniami. Poprawna odpowiedź wymaga pilnowania identyfikatorów i zakresu zapisu, nie tylko arytmetyki.

### Stacja 2. Kotwica wewnętrzna

Prawidłowa tabela to:

| Pozycja | G | H | I | J | K |
|---|---:|---:|---:|---:|---:|
| Indeks | 10 | 7 | 12 | 12 | 10 |

W lewo od I odejmujemy różnicę H→I równą 5, co daje H=7. Następnie od H odejmujemy różnicę G→H równą −3, uzyskując G=10. Cofając się nie zmieniamy arbitralnie konwencji znaków; rozwiązujemy równanie C(prawa)=C(lewa)+D. W prawo od I dodajemy różnicę I→J równą zero i otrzymujemy J=12. Od J dodajemy −2 i otrzymujemy K=10. Ponowne odjęcie sąsiadów potwierdza cztery wartości −3, 5, 0, −2. Suma jest zerowa, podobnie jak 10−10. Brak różnicy netto nie oznacza, że wszystkie różnice są zerowe.

Innym poprawnym przykładem z kotwicą I=12 i sumą zero jest 8,9,12,11,8. Jego różnice wynoszą +1,+3,−1,−3. Nie jest to pierwotna lista i nie zgadza się z pełną informacją D. Pokazuje, dlaczego samo I oraz suma nie wystarczą. W oryginalnym zadaniu wszystkie cztery łącza są znane, dzięki czemu jedna kotwica zapewnia jednoznaczność. Jeżeli choć jedna różnica byłaby nieznana i nie byłoby dodatkowych warunków, część po drugiej stronie tej luki mogłaby mieć niezależne przesunięcie. 

Przedstawiając wynik innej osobie, warto opisać skąd pochodzi dokładna kotwica oraz czy odtworzenie jest wymuszone przez zapis, czy jedynie przykładem możliwej listy. To rozróżnienie jest ważniejsze niż wybór kartki lub koloru i nie wymaga dodatkowego pomiaru.

### Stacja 3. To samo skrócenie, nie ta sama lista

Lista M daje różnice +7,−5,+8,−4. Lista N: +1,+2,+2,+1. Lista O: +7,−5,+8,−4. Wszystkie trzy sumy są równe 6. M i O mają identyczne pełne różnice, ponieważ O jest przesunięta o 3. N ma całkowicie inny zapis różnic, mimo równych końców z M. N i O mają tę samą sumę, ale inne wartości, inne skrajne indeksy i inne różnice.

Wartości R są kolejno 4,5,7. R nie jest możliwe do odzyskania z samych końców, ponieważ różne wewnętrzne wartości nie wpływają na sumę teleskopową. Różnice M i O wyznaczają położenie R względem P: po dwóch krokach mamy +7−5=2. W N po dwóch krokach jest +1+2=3. Tak więc pełna lista różnic daje odległość algebraiczną między dowolną parą, jeśli zachowamy znaki i granice.

Jedna z wielu nowych list to 2,2,6,6,8. Różnice 0,+4,0,+2 sumują się do 6. Rozpisanie: (2−2)+(6−2)+(6−6)+(8−6). Wewnętrzne składniki 2,6,6 pojawiają się zarówno dodatnio jak i ujemnie, pozostaje 8−2. Nie trzeba, aby lista była rosnąca; nie zakładaliśmy monotoniczności. Uczestnik może wybrać dowolne inne wnętrze spełniające dodatkowe warunki zadania.

W raporcie można uczciwie napisać „zmiana od P do T wynosi 6 w każdej z trzech wersji”. Nie można twierdzić, że taki sam jest każdy wpis lub każde przejście. Użyteczność opisu zależy od tego, jakie pytanie postawiono. Jeśli pytanie dotyczy tylko zmiany skrajnej, suma jest wystarczająca. Jeśli dotyczy środkowego wpisu, potrzebujemy więcej danych.

### Stacja 4. Niewidoczne wnętrze

U→V ma różnicę +5, Y→Z ma +3, a Z→AA ma −5. Dla V→W, W→X i X→Y nie można obliczyć indywidualnych różnic. Znamy jednak sumę tych trzech, czyli Y−V = 11−8=3. Nie jest ona pojedynczym krokiem. Oznaczenie V–Y powinno wyraźnie wskazywać trzy przejścia.

Przykład pierwszy: W=9, X=10, co daje trzy różnice 1,1,1. Drugi przykład: W=13, X=6, co daje 5,−7,5. Obie sumy równe 3. Wszystkie wartości widoczne na oryginalnej karcie pozostają zachowane; nic nie dowodzi, że wybrany przykład rzeczywiście pochodzi z katalogu. Zapis z pytajnikami obejmuje prawdziwą treść dostarczonego papierowego zadania, natomiast oba uzupełnienia mają status hipotetyczny.

Minimalny raport może brzmieć: „U=3, V=8, W i X nieznane, Y=11, Z=14, AA=9. Różnica V–Y wynosi +3 i obejmuje trzy przejścia; poszczególne przyrosty w tym fragmencie są nieznane”. Takie sformułowanie jest lepsze od wstawienia średnich wartości albo zer, nawet gdyby arbitralne uzupełnienie zachowało poprawną sumę. Nie dokonujemy estymacji, lecz wykazujemy matematyczną niejednoznaczność. 

Dodatkowe pytanie dla osoby prowadzącej: jeśli W=9 zostanie odnalezione, lecz X nadal nieznane, jakie informacje odzyskamy? V→W stanie się znane (+1), a pozostałe dwa przejścia W→X i X→Y nadal będą mieć znaną jedynie wspólną sumę +2. Jedna odnaleziona karta zawęża zakres niewiedzy, ale nie musi go całkowicie usunąć.

### Stacja 5. Orientacja listy

Oryginał A→B→C→D daje −3,+6,−4, sumę −1. Wersja D→C→B→A daje +4,−6,+3 i sumę +1. Jest odwrotnością kolejności pierwszego zapisu z jednoczesną zmianą każdego znaku. Nie wystarczy samo odwrócenie listy wartości różnic: bez zamiany znaków opis nie odpowiadałby odwróconemu sąsiedztwu.

Pracownik trzeci zachowuje kolejność A,B,C,D, ale odwraca konwencję odjęcia. Otrzymuje +3,−6,+4 i sumę +1. Drugi oraz trzeci wydruk mają tę samą globalną liczbę, lecz ich pierwsze i ostatnie pozycje są różne. Drugi opisuje przejścia D→C, C→B, B→A, a trzeci nadal A→B, B→C, C→D. Przepisanie obu list jako tabeli pod wspólnym nagłówkiem „zmiana” bez konwencji byłoby mylące. Warto przy każdej liczbie wskazać identyfikator pary oraz sposób obliczenia.

Proponowana legenda: „Wersja, uporządkowana lista identyfikatorów, orientacja prawa minus lewa, numer przejścia. Jeżeli orientacja została zmieniona, oznacz zmianę znaku oraz kolejności osobno”. Wersja może być prawidłowa według własnej konwencji, ale nieporównywalna bez jej jawnego przeliczenia. Nie oznacza to, że trzeba wybierać tylko jeden możliwy kierunek; trzeba go po prostu określić. Dla czytelnika z tekstowym odpowiednikiem wykresu znaczniki identyfikatorów są ważne, ponieważ sama strzałka lub pozycja elementu na diagramie nie jest wystarczającym objaśnieniem.

### Stacja 6. Kontrola końców nie kontroluje wnętrza

Suma kopii wynosi 2−1+4+3=8. Różnica O−K=13−5=8. Globalna kontrola jest zgodna. Oryginał daje jednak +2,−3,+6,+3. W kopii błędny jest krok L→M (−1 zamiast −3, różnica +2 względem oryginału) oraz M→N (4 zamiast 6, różnica −2 względem oryginału). Oba błędy znoszą się w sumie. Odzysk z kopii i K=5 daje 5,7,6,10,13; pozycja M jest inna. Pozostałe wartości są zgodne.

Ujmij to jako rozróżnienie testu koniecznego i wystarczającego dla porównania reprezentacji. Jeśli pełne listy różnic są identyczne, ich sumy muszą być identyczne. Odwrotność nie zachodzi. Zgodność skrajnych wartości nie potwierdza prawidłowości żadnego konkretnego kroku środkowego, nawet jeśli pozostałe kroki są faktycznie poprawne. Aby porównać całe listy, sprawdzamy poszczególne różnice oraz kotwicę i konwencję.

Raport: „Suma czterech różnic kopii odpowiada różnicy między K i O. Porównanie indywidualnych kroków wykazuje jednak dwa kompensujące się odchylenia, a z kopii odtwarza się M=6 zamiast M=4”. Oddzielnie od rachunku zachowujemy pochodzenie obu dokumentów. Matematyczna zgodność z oryginałem w zadaniu mówi, która kopia powtarza dane podane na tej kartce, nie stanowi dowodu jakości dowolnego systemu lub procesu poza modelem.

## ✅ Samoocena bez ocen

Dla każdej stacji sprawdź dwa kryteria. Oznacz każde jako „samodzielnie”, „po wskazówce” albo „do ponownego ćwiczenia”. Nie sumuj odpowiedzi do wyniku zaliczenia.

| Stacja | Kryterium rachunkowe | Kryterium wyjaśnienia |
|---|---|---|
| 1 | pięć poprawnych różnic i sumy | stała znika, liczby nie muszą być identyczne |
| 2 | pełny odzysk w obu kierunkach | kotwica i komplet różnic zamiast samej sumy |
| 3 | poprawne trzy porównania | wnętrze nie wynika z końców |
| 4 | poprawne znane przejścia i dwa warianty | łączna różnica nie jest pojedynczym krokiem |
| 5 | orientacje i znaki poprawne | zachowana legenda i identyfikatory |
| 6 | wykazane kompensujące się błędy | kontrola całkowita nie wystarcza do kontroli lokalnej |

Wróć do stacji, w której uzyskałeś wynik, lecz nie potrafiłeś wyjaśnić przesłanek. Wybierz nowe cztery fikcyjne liczby, odtwórz je z każdej możliwej kotwicy, a następnie zmień dwie różnice o przeciwne wartości. Zobacz, który wpis wewnętrzny ulegnie zmianie. Sprawdź zeszyt rachunkowo, nie na rzeczywistej obserwacji. Przykład dyskretny nie jest modelem fizycznym ani procedurą do interpretowania wyników badań: pokazuje tylko, że opis relacji jest zależny od zachowania informacji o początku, końcu, zakresie i kolejności. 

[Powrót do ćwiczeń i źródeł](4_2_praktyka_roznica_teleskopowa.md). Źródło matematyczne klucza: [OpenStax, Calculus Volume 2, Key Equations, rozdział 1](https://openstax.org/books/calculus-volume-2/pages/1-key-equations); wyprowadzenie skończonych różnic jest autorskim rachunkiem. Multimedia: [UPV, 2019, ES](https://www.youtube.com/watch?v=y5uGmF_8vQk), [Lorenzo Sadun, 2012, EN](https://www.youtube.com/watch?v=lD0ST5ta3_Q), [Khan Academy, EN](https://en.khanacademy.org/v/fundamental-theorem-of-calculus), publiczne metadane zweryfikowane, odtwarzanie i licencja niepotwierdzone.