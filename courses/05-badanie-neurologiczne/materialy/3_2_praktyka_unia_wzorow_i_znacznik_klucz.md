# 3.2 • Klucz, uzasadnienia i samoocena
Dotyczy wyłącznie [papierowej praktyki formującej](3_2_praktyka_unia_wzorow_i_znacznik.md). Wszystkie litery są umownymi znakami, nie opisują realnych zjawisk, osób czy procedur. Nie przeliczaj ćwiczenia na ocenę człowieka.

## A. Złożenie dwóch kart
A1: pusty → ∅, P → ab, Q → bc, R → ac, S → de; PQ, PR, QR → abc; PS → abde, QS → bcde, RS → acde. Wspólna unia abc jest kolizją trzech różnych par. Dla A2 nowe są R → acf, PR i QR → abcf, RS → acdef; pozostałe bez zmian.
1. Wyliczenie pokazuje, że wszystkie cztery karty pojedyncze są rozróżnialne, ale nie wszystkie dozwolone wybory. O własności globalnej rozstrzyga pełna lista lub dowód ogólny.
2. abc ma trzy możliwe pary. Ich przecięcie jako zbiorów kart jest puste; ich unia jako zbiorów kart to {P,Q,R}. Wiemy, że wybrano dokładnie dwie karty. Nie wiemy, której konkretnej karty na pewno użyto.
3. abde wymaga S (jedyna karta ze znakiem d). Druga karta musi zawierać zarazem a i b, co spełnia P, a nie Q lub R.
4. abc w A2 oznacza wyłącznie PQ. abcf odpowiada PR i QR. Dodanie f spowodowało zmianę rozpoznawalności, lecz nadal istnieją co najmniej dwie różne pary z tym samym wydrukiem.
5. acde w A1 to RS; w A2 RS wymaga f, natomiast inne wybory nie dają acde. Zatem A2 z pełnym rejestrem acde nie ma rozwiązania. Rejestr A1 jest jednak prawidłowy pod swoją wersją.
6. Przykład komunikatu: "W A1, przy wyborze do dwóch kart, abc oznacza dokładnie dwie spośród P,Q,R. Nie rozstrzyga które; każdą kartę można pominąć w jednej ze zgodnych par."

## B. Własność globalna i wystarczająca
B1: ∅, ab, ac, bd, abc, abd, abcd odpowiednio dla pustego, X, Y, Z, XY, XZ, YZ.
1. Wszystkie siedem unii różne. X jest pokryta przez Y i Z: a jest na Y, b na Z. To obala niepokrywalność do dwóch, ale nie rozdzielność do dwóch, bo dołączenie X do YZ tworzy niedozwolony w tym zadaniu wybór trzech kart.
2. abcd odpowiada YZ, po rozszerzeniu do trzech także XYZ. Pierwotne ograniczenie dziedziny było niezbędne do jednoznacznego wniosku.
3. B2: X ma e, Y ma c, Z ma d. Są to prywatne znaki w całym katalogu, więc z definicji nie mogą zostać pokryte przez dowolną unię pozostałych.
4. abc w B1 oznacza XY, w B2 nie ma zgodnego wyboru, bo XY zawiera e. abce oznacza XY w B2. Nie da się poprawić starszej obserwacji samą zmianą słownika.
5. Nie: pokrycie X przez YZ nie daje drugiej pary o tym samym obrazie. Daje jednak kolizję YZ i XYZ, gdy dopuszcza się trójki.
6. Przykłady: P={a}, Q={b}, R={c} ma trzech prywatnych świadków. P={a,b}, Q={b,c}, R={a,c} ma kolizję PQ=PR=QR w sensie unii, nie równości samych kart.

## C. Świadek lokalny bez znaku prywatnego
1. Dla A przeciw BC świadkiem jest ad, przeciw BD jest ac, przeciw CD jest ab. Każdy z tych atomowych znaków ma dwie karty, ale druga z nich nie jest aktualnie wybrana.
2. Niech X będzie dowolną kartą, W jedną spośród trzech pozostałych, której nie wybrano. Znak XW występuje tylko na X i W; żadna nie należy do przeciwnego wyboru. Działa to dla przeciwnego wyboru pustego, jednoelementowego i dwuelementowego.
3. AB daje {ab,ac,ad,bc,bd}, bez cd; CD daje {ac,ad,bc,bd,cd}, bez ab. AC daje {ab,ac,ad,bc,cd}, bez bd. Brakuje dokładnie znaku łączącego dwie niewybrane karty, nie znaku łączącego wybrane.
4. Brak bd wymusza, by ani B, ani D nie zostały wybrane; pozostały A i C. Jedna karta ma trzy znaki, a obserwacja pięć. Zatem AC jest jedynym rozwiązaniem.
5. ABC i ABD dają wszystkie sześć atomowych znaków. Własność do trzech zawodzi. A przeciw BCD nie ma żadnego świadka, bo jego trzy znaki mają odpowiednio drugie wystąpienie na B,C,D.
6. Dowód szczególny: pusty wybór ma zero znaków, pojedynczy trzy, para pięć. Pojedyncze karty różnią się nazwami atomów; dla par jedyny brakujący atom określa parę niewybraną, a tym samym wybraną. Dowód ogólny opiera się na odróżnieniu jednego wyboru od drugiego świadkiem niepokrycia, bez liczenia wielkości unii.

## D. Częściowy zapis
W D1 pełne unie: ∅, abe, ac, bd, abce, abde, abcd dla kolejno pustego, X,Y,Z,XY,XZ,YZ.
1. D-A i D-B oznaczają XY: a,b,c obecne i d nieobecne. D-B nie wymaga znajomości e, gdyż inne znane pozycje wystarczają.
2. D-C: X, XY, XZ, YZ. Każda karta jest możliwa; żadna nie jest konieczna ani wykluczona. Mogą być nieznane wartości prywatnych znaków, a nie brak samych znaków.
3. D-D nie ma rozwiązania: a należy do X albo Y, X wymusza b i e, Y wymusza c. Oba warianty sprzeczne z pełnym zapisem.
4. c=1 daje XY,YZ, c=0 daje X,XZ. Samo c nie wystarcza do rozróżnienia. Dodatkowo c=1,d=0 wskazuje XY; c=0,d=1 wskazuje XZ. W tym konkretnym zbiorze czterech kandydatów c,d faktycznie rozróżniają wszystkie cztery, ale nie dowodzi to ogólnej zasady dla innych rejestrów.
5. W D2 żaden skład nie zawiera e, więc D-A nie ma rozwiązania. D-B nadal wskazuje XY, na podstawie znanych a,b,c,d; nieznane e nie oznacza jawnego zera w rejestrze. Wniosek o e wynika z D2, nie z obserwacji.
6. Przykładowy komunikat: "D1, wybór do dwóch, jawne a=b=1, reszta nieznana. Zgodne X, XY, XZ, YZ; nie można potwierdzić żadnej karty bezwarunkowo. Więcej niż jeden wybór jest zgodny, nie zachodzi sprzeczność." D-D ma natomiast zero rozwiązania w modelu.

## Rubryka własnego uczenia
| Konkretna umiejętność | Samodzielnie | Wymaga powrotu do |
|---|---|---|
| Odróżniam kartę od unii | Podaję różne składy z tym samym wydrukiem | W i A |
| Rozdzielność nie oznacza niepokrywalności | B1 uzasadniam pełną tabelą i kontrprzykładem | B |
| Uzasadniam świadków zależnych od wyboru | W C wskazuję znak oraz jego oba wystąpienia | C |
| Rozpoznaję nieznane pozycje | Nie utożsamiam ? z 0; wypisuję wszystkie możliwości | D |
| Ograniczam wniosek do dziedziny i wersji | Podaję właściwy katalog, znaki i granicę liczności | B, D |

Wybierz jedno zadanie, przy którym własne wyjaśnienie było niepełne, i rozwiąż je ponownie z innymi nazwami liter, zachowując dokładnie budowę zbiorów. Porównaj, czy samo przemianowanie znaków zmienia liczbę zgodnych wyborów. Jeżeli nie umiesz rozróżnić pokrycia przez dwie karty od równości unii dwóch dozwolonych wyborów, wróć przede wszystkim do B1. Nie punktujemy samooceny; jest informacją potrzebną do kolejnej próby.
