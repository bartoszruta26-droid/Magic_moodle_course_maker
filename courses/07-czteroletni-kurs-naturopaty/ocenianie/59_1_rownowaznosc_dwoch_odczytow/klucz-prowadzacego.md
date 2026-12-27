# 59.1 | 🔑 Klucz prowadzącego i rubryka: równoważność dwóch odczytów

Materiał wyłącznie do recenzji odpowiedzi pisemnych na [zadanie](zadanie-uczestnika.md). Nie ocenia się osób w obszarze zdrowia, kolorów, wzroku, kosmetyków czy praktyki zawodowej. Jedyny oceniany obiekt to rozumowanie na symbolicznie podanych kartach. Rozwiązanie odmienne od wzorcowego jest prawidłowe, jeśli zachowuje ustalone reguły i uzasadnia wniosek. Po jednym punkcie dydaktycznym za każde polecenie; 24 punkty łącznie, bez progu kwalifikacyjnego lub zawodowego.

## Stacja A — 6 pkt

| Karta | L | M | N |
|---|---|---|---|
| X | (6,8) | (5,9) | (2,5) |
| Y | (6,8) | (5,9) | (3,6) |
| Z | (6,8) | (7,7) | (4,5) |
| W | (6,8) | (6,8) | (2,4) |
| T | (7,7) | (5,9) | (2,4) |

**A1.** Tabela powinna zachować kolejność składników odpowiadającą operatorom. Szczególnie W ma przypadkowo numerycznie takie same pary L i M; nie znaczy to, że dwa operatory są identyczną regułą. Przyznaj punkt za pełne poprawne zestawienie.

**A2.** L(X): X,Y,Z,W; M(X): X,Y,T; oba naraz X,Y. X i Y są różnymi kartami, lecz ich dwa odczyty są identyczne. Uczestnik powinien pokazać oba zakresy i ich część wspólną, a nie tylko wskazać Y. To rozróżnia zgodność przy jednej i przy dwóch regułach.

**A3.** Z−X=(2,−2,0,0); L(Δ)=(0,0), M(Δ)=(2,−2). Liczby w pierwszej i drugiej kolumnie zmieniają się przeciwnie. Jest to przykład wektora, który należy do jądra L, lecz nie należy do jądra M. Przy przeciwnym kierunku odejmowania M(Δ) ma znaki przeciwne, wniosek o różnicy pozostaje poprawny.

**A4.** T−X=(0,1,0,−1). M(Δ)=(0,0); L(Δ)=(1,−1). Druga kolumna obejmuje zmianę b=+1 i d=−1, które znoszą się w sumie kolumnowej. Wiersze zmieniają się jednak przeciwnie. Uczestnik, który mylnie przypisał zmianę pierwszej kolumnie, nie przedstawił poprawnych współrzędnych różnicy.

**A5.** Przykład U=(0,6,5,3), L=(6,8), M=(5,9), N=(0,3). N(X)=(2,5), więc ten odczyt rozróżnia U od X. Inne dopuszczalne nowe karty obejmują (1,5,4,4), (4,2,1,7) lub (5,1,0,8). Przyznaj punkt za nieidentyczny pełny kod, zachowane dwa odczyty i poprawnie wykazaną różnicę w N.

**A6.** „Karty X i Y mają identyczne L=(6,8) i M=(5,9), a ich cztery pola są różne. Przy dodatkowym N otrzymujemy odpowiednio (2,5) i (3,6), co je rozróżnia”. Sformułowanie nie sugeruje tożsamości mimo zgodności opisów oraz nie wyciąga wniosków o realnym obiekcie.

## Stacja B — 6 pkt

**B1.** a=t, b=6−t, c=5−t, d=8−c=3+t. Drugi składnik M wynosi (6−t)+(3+t)=9 dla każdego t; nie wprowadza ograniczenia wartości t. Zatem cztery zapisane liczby nie dają czterech niezależnych równań.

**B2.** Warunki a≥0, b≥0, c≥0 i d≥0 przekładają się kolejno na t≥0, t≤6, t≤5 oraz t≥−3. Wspólny przedział w dziedzinie rzeczywistej to 0≤t≤5. Dla całkowitej karty t należy do zbioru 0,1,2,3,4,5. Pełna lista:
| t | (a,b,c,d) |
|---:|---|
| 0 | (0,6,5,3) |
| 1 | (1,5,4,4) |
| 2 | (2,4,3,5) |
| 3 | (3,3,2,6) |
| 4 | (4,2,1,7) |
| 5 | (5,1,0,8) |

Na każdym wierszu sumy są 6,8 oraz 5,9. W odpowiedzi wystarczą trzy przykłady, w tym 0 i 5, lecz uczestnik ma podać cały dozwolony zakres t. Przyznanie punktu wymaga oddzielenia przedziału rzeczywistego od dyskretnych wartości całkowitych.

**B3.** Karta dla t=4 minus karta dla t=1 daje (3,−3,−3,3), czyli r=3 razy wektor (1,−1,−1,1). Z ogólnej parametryzacji wynika, że zmiana t o r zmienia wszystkie cztery współrzędne w ten sposób. Wspólne jądro jest tutaj jednowymiarowe; nie oznacza to, że ma tylko jedną niezerową kartę. Wektor różnic jest podpisany, może mieć wartości ujemne.

**B4.** N=(3,6) daje t=3, a więc (3,3,2,6). L=(6,8), M=(5,9), N=(3,6); wszystkie pola są dozwolone. N=(3,7) wymagałoby jednocześnie t=3 i 3+t=7, czyli t=4. Warunki są sprzeczne. Nie ma rozwiązania, nie „niewystarczająca liczba danych”.

**B5.** Suma pól z L to 14, z M=(5,10) to 15. To sprzeczność nawet bez nieujemności lub całkowitości, ponieważ obie pary mają dawać tę samą całkowitą sumę. Nie próbujemy odzyskać rozwiązania przez dowolną zmianę wydruku.

**B6.** Cztery liczby w odczycie tworzą zależny układ, co wykazują zarówno tożsamość sum, jak i niezerowy wektor wspólnego jądra. B2 daje sześć odrębnych kart. Podanie a lub d usuwa parametr t; każdy z tych dodatkowych odczytów powinien być zgodny z pozostałymi warunkami, inaczej rozwiązanie nie istnieje.

## Stacja C — 6 pkt

**C1.** Jeżeli L=(l_1,l_2), R=(r_1,r_2), to a=(l_1+r_1)/2, b=(l_1−r_1)/2, c=(l_2+r_2)/2, d=(l_2−r_2)/2. Każdy wzór wynika z odpowiedniego dodania lub odjęcia dwóch równań, nie z dowolnej decyzji o rozdziale sumy.

**C2.** Kod (5,2,4,5). Kontrola L=(7,9), R=(3,−1), wszystkie pola są całkowite nieujemne. M=(9,7), wyprowadzone z kodu, nie odrębnie zaobserwowane. Uczestnik powinien nazwać tę różnicę; zgodny wynik z dedukcji nie dowodzi niezależności źródeł.

**C3.** Kod rzeczywisty (4,5; 2,5; 4; 5), gdzie średniki rozdzielają pola. Pierwsze dwa nie są całkowite, ponieważ 7 i 2 mają różną parzystość. Zaokrąglenie zmieni co najmniej jedno równanie sumy lub różnicy. Nie istnieje karta dopuszczona w zadaniu, choć istnieje jedno rozwiązanie rzeczywiste.

**C4.** Kod (8,−1,4,5), poprawnie daje L=(7,9) oraz R=(9,−1). Wszystkie pola są całkowite, ale b jest ujemne. C3 naruszał całkowitość, C4 nieujemność. Oba pokazują, że istnienie rozwiązania rzeczywistego nie gwarantuje istnienia dopuszczonego kodu papierowego.

**C5.** Z L(Δ)=(0,0) wynika Δa=−Δb i Δc=−Δd. R(Δ)=(0,0) dodatkowo mówi Δa=Δb i Δc=Δd. Oba warunki wymuszają wszystkie cztery zera. Wektor (1,−1,−1,1) pod działaniem R daje (2,−2), a zatem nie jest wspólną niewidoczną zmianą L i R.

**C6.** L+M ma wspólne jądro niezerowe, o postaci (t,−t,−t,t), natomiast L+R ma jądro trywialne. W pełnym czteropolowym modelu rzeczywistym L+R jednoznacznie odtwarza kod z dowolnych czterech wartości odczytów; w dziedzinie kart pozostaje kontrola parzystości oraz nieujemności. L i M mogą być wystarczające, jeśli celem są tylko sumy wierszy i kolumn. Nie deklarujemy wyższości operatora poza określonym celem.

## Stacja D — 6 pkt

**D1.** a=4,b=2; c dowolne całkowite od 0 do 8, d=8−c. Przykładowe karty (4,2,0,8) oraz (4,2,5,3); ich R_2 wynosi odpowiednio −8 i 2. Żadna wartość R_2 nie była ujawniona przez pierwotny wydruk D1.

**D2.** c=5,d=3; a od 0 do 6, b=6−a. Karty (0,6,5,3), (6,0,5,3) dają M=(5,9), (11,3). Obie spełniają D2 mimo różnych M. Pełny M nie jest wtedy wyznaczony.

**D3.** Siedem możliwych wartości a i dziewięć wartości c, bez dodatkowych ograniczeń na ich pary, daje 7·9=63 różnych pełnych kart. To liczba możliwości, nie rozkład prawdopodobieństwa: nie zadano żadnego losowania ani częstości. Wybory współrzędnych są niezależne w sensie kombinatorycznej konstrukcji zbioru.

**D4.** N=(4,3) potwierdza a=4, ustala d=3, a c=8−3=5. Karta (4,2,5,3); R_2=2 to dedukcja z jawnych reguł. R_2 w oryginalnym wydruku nadal jest oznaczone jako brak; nie podajemy wyprowadzonej liczby jako dokumentu źródłowego.

**D5.** Gdy R=(0,0), karta z D3 to (3,3,4,4). Inna karta (4,2,5,3) ma L=(6,8) i R=(2,2). Obie spełniają oryginalne odczyty, lecz narzucone zera wykluczają drugą. Wypełnienie luk przez zero nie jest neutralnym przeniesieniem danych.

**D6.** „Ujawniony odczyt: L=(6,8), R_1=2. Warunkowa rekonstrukcja: a=4,b=2, c od 0 do 8 i d=8−c; przy N=(4,3) pełny kod wynosi (4,2,5,3). Nierozstrzygnięte pole oryginalnego wydruku: R_2, wyprowadzone warunkowo jako 2 po dodaniu N”. Zapis nie miesza informacji obserwowanej i wyprowadzonej.

## Rubryka i informacja zwrotna

| Obszar | Kryterium pełnej odpowiedzi | Punkty |
|---|---|---:|
| A: odczyty i różnica | sześć poprawnych rozwiązań z rozróżnieniem operatorów, pełnego kodu i przykładów | 0–6 |
| B: rodzina i zgodność | parametryzacja, zakres, niezerowe wspólne jądro, istnienie i przykład dodatkowego pola | 0–6 |
| C: odtwarzanie i dziedzina | wyprowadzenie wzorów, obliczenia, parzystość, nieujemność, jądro trywialne | 0–6 |
| D: brak odczytu | częściowa rekonstrukcja, 63 możliwości, dedukcja zamiast odczytu, notatka | 0–6 |

Po jednym punkcie za polecenie w przypadku poprawnej treści i zgodnego z nią uzasadnienia; jeżeli polecenie zawiera kilka kroków, niewielki błąd arytmetyczny można wskazać do poprawy zamiast uznawać trafną metodę za błędną, ale w pierwszej ocenie pełny punkt wymaga kompletnego uzasadnienia. Uczestnik otrzymuje konkretną informację, którą różnicę i który operator pomylił, wraz z możliwością ponownego rozwiązania. Nie wyznaczamy progu zawodowego, nie oceniamy zdrowia ani kompetencji klinicznych. Dopiero recenzja prowadzącego może określić sposób wykorzystania tego materiału w kursie.

Źródła pojęć i multimediów podano w [zadaniu](zadanie-uczestnika.md#h5p-i-źródła), m.in. CIE e-ILV, MIT OCW, UG i UJ. Klucz dotyczy autorskich papierowych danych, nie rzeczywistego pomiaru.
