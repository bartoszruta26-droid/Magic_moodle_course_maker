# 36.1 — Klucz i rubryka: cecha i metoda MTMM

Samodzielny klucz do [nieocenianego materiału ćwiczeniowego](36_1_praktyka_cecha_i_metoda_mtmm.md). Wektory są papierowymi znakami, nie danymi z osób lub rzeczywistych badań. Wynik nie opisuje trafności metody medycznej. Sprawdź najpierw, czy przypisałeś każdemu iloczynowi tę samą oś, a potem, czy nazwa cechy i metody odpowiada rzeczywistemu założeniu konstrukcji. To dwa różne pytania. Nie przyznajemy punktów ani ocen.

## A — Przewaga podobieństwa w tej samej metodzie

**A1.** Wektory:

| Wektor | X | Y | A | B |
|---|---:|---:|---:|---:|
| XA | 3/5 | 0 | 4/5 | 0 |
| YA | 0 | 3/5 | 4/5 | 0 |
| XB | 3/5 | 0 | 0 | 4/5 |
| YB | 0 | 3/5 | 0 | 4/5 |

Każdy wektor ma dokładnie dwa niezerowe składniki. Suma ich kwadratów to 9/25 + 16/25 = 1. Na głównej przekątnej każde podobieństwo wynosi jeden, ponieważ porównujemy daną krotkę z nią samą. Odwrócenie proporcji nie zmienia tej matematycznej własności, choć zmieni powiązania między różnymi krotkami. Jedynka na przekątnej nie jest odczytem powtórnego pomiaru.

**A2.** XA–YA = 16/25 (wspólne A); XA–XB = 9/25 (wspólne X); XA–YB = 0 (brak wspólnej osi); YA–XB = 0; YA–YB = 9/25 (wspólne Y); XB–YB = 16/25 (wspólne B). Każda para jest liczona tylko raz, ponieważ iloczyn skalarny jest symetryczny. Nie mnożymy nieodpowiadających współrzędnych, np. X z A, według ich położenia w tekście; odpowiednie składniki mają tę samą nazwę osi.

**A3.** Pełna macierz:

| s | XA | YA | XB | YB |
|---|---:|---:|---:|---:|
| XA | 1 | 16/25 | 9/25 | 0 |
| YA | 16/25 | 1 | 0 | 9/25 |
| XB | 9/25 | 0 | 1 | 16/25 |
| YB | 0 | 9/25 | 16/25 | 1 |

W tej konstrukcji wzorzec podobieństwa silniej wiąże XA z YA oraz XB z YB niż dwie reprezentacje tej samej cechy. Wynika to z określonych współczynników metody i cechy. Gdybyśmy zmienili kolejność wierszy i kolumn identycznie, macierz wyglądałaby inaczej, ale relacje przypisane poszczególnym parom pozostałyby niezmienione.

**A4.** XA–YA wzrosło z 9/25 (W) do 16/25 (A). Sam wzrost nie pozwala stwierdzić, że przedstawiona cecha X ma lepszy opis; w rzeczywistości porównujemy różne etykiety cechy przy tej samej metodzie. Warto zestawić to pole z XA–XB (ta sama cecha w dwóch metodach), YA–YB oraz z polami różnych cech w różnych metodach. W A podobieństwo tej samej cechy spadło z 16/25 do 9/25. O jakości wnioskowania decyduje wzorzec, a nie pojedyncza największa wartość.

**A5.** W: 16/25 − 9/25 = +7/25. A: 9/25 − 16/25 = −7/25. To różnice wewnątrz umownej konstrukcji, nie statystyczne wielkości efektu, nie test hipotezy i nie próg zaliczenia. Ich znaki pokazują odwrócenie porządku dwóch rodzajów pola. Gdybyśmy użyli modułu różnicy, stracilibyśmy informację o kierunku porządku.

**A6.** Jedynki diagonalne wynikają z normowania, występują nawet gdy dominują wspólne składowe metody. Aby porównać cechę przedstawianą w odrębnych metodach, potrzebujemy pól poza główną przekątną. W tej konstrukcji nie wyliczamy z jedynek rzetelności, więc nie możemy wywnioskować skutecznej metody medycznej z diagonalnego pola.

## B — Kopia wektora i nazwa metody

**B1.** Formalnie XB = XA = (4/5,0,3/5,0), a YB = YA = (0,4/5,3/5,0). Zmieniono składnik, który w W odpowiadał odrębnej osi B. Na kartach B ta oś ma współczynnik zero, zamiast niej występuje wspólna oś A. Etykieta nie wystarcza do ustalenia, z jakich składników składa się wektor.

**B2.** XA–XB i YA–YB dają 1, czyli porównanie kopii z jej źródłem. Jest to większa liczba niż 16/25 w W, ale nie ma drugiego niezależnego źródła, bo treść została powielona. Gdyby celem modelu było osobne uzasadnienie tej samej cechy metodą B, kopia nie wnosiłaby takiego uzasadnienia. Istnienia niezależności nie uznajemy na podstawie samej liczby.

**B3.** XA–YA = 9/25. XB–YB = 9/25, XA–YB = 9/25 oraz YA–XB = 9/25. Wszystkie cztery pary różnią się osią cechy, a współdzielą metodowy składnik A, choć etykiety dwóch par określają różne metody. To nie jest macierz, w której formalnie różne metody są niezależnymi osiami jak w W.

**B4.** Pełna macierz:

| s | XA | YA | XB | YB |
|---|---:|---:|---:|---:|
| XA | 1 | 9/25 | 1 | 9/25 |
| YA | 9/25 | 1 | 9/25 | 1 |
| XB | 1 | 9/25 | 1 | 9/25 |
| YB | 9/25 | 1 | 9/25 | 1 |

Zbieżność liczb tej samej cechy między dwiema etykietami rośnie. Ale jawnie wiemy, że odpis XB jest kopią XA, a YB kopią YA. Nie możemy zwiększyć liczby niezależnych źródeł przez powielenie tych samych krotek. Różne nazwy pól nie rozwiązują tego problemu.

**B5.** Historia H1: XB przepisano dokładnie z XA. Historia H2: dwa niezależnie skonstruowane wektory miały przypadkiem taki sam zapis. Obie mogą dać identyczną liczbę podobieństwa w tej abstrakcji, więc sama jedynka nie rozstrzyga pochodzenia. W stacji B jawnie podano H1, dlatego H2 nie opisuje zadanego przypadku. W innym archiwum sama macierz nie zastąpiłaby informacji o sposobie powstania kart.

**B6.** Przykład poprawnej notatki: „Formalnie różne etykiety tej samej cechy mają identyczne wektory, zatem podobieństwo wynosi 1. Wiemy, że jeden zapis jest kopią drugiego; nie jest to dowód niezależnego potwierdzenia”. Wniosek mówi dokładnie o kartach i ich pochodzeniu, nie o ich zastosowaniu poza ćwiczeniem.

## C — Różne etykiety, wspólna oś cechy

**C1.** XA–XB i YA–YB mają po 16/25, ponieważ wspólne jest X o współczynniku 4/5. Są to wartości zgodne z odpowiednimi polami W. Gdybyśmy odczytali tylko te dwa pola, nie rozpoznalibyśmy, że zmieniła się struktura obu etykiet cechy.

**C2.** XA–YB = 16/25 i YA–XB = 16/25, ponieważ obie pary także mają wspólną oś X. W W analogiczne pola miały zero, gdy cechy X i Y były odrębnymi prostopadłymi osiami. Mimo formalnie różnej cechy i formalnie różnej metody, wektory zachowują wspólny składnik cechy z konstrukcji C.

**C3.** XA–YA = 1 i XB–YB = 1. Obie pary to identyczne wektory; w W odpowiednie pola wynosiły 9/25. Nazwa Y w C nie tworzy nowej osi, tylko powiela zawartość określoną przez X. Metody nie zostały powielone między A i B, bo wciąż mają osobne składowe A oraz B.

**C4.** Pełna macierz:

| s | XA | YA | XB | YB |
|---|---:|---:|---:|---:|
| XA | 1 | 1 | 16/25 | 16/25 |
| YA | 1 | 1 | 16/25 | 16/25 |
| XB | 16/25 | 16/25 | 1 | 1 |
| YB | 16/25 | 16/25 | 1 | 1 |

Nie jest identyczna z macierzą B. W B jedynki poza przekątną wiążą tę samą cechę w dwóch etykietach metody, a tutaj łączą różne etykiety cechy w jednej metodzie. Gdyby ktoś przestawił etykiety niejawnie, mógłby pomylić rodzaje pól. Dlatego nie wolno oceniać relacji bez nazw wierszy i kolumn oraz informacji o tym, co faktycznie konstruują.

**C5.** Zbieżność XA–XB pozostała w C taka sama jak w W, a mimo to Y nie ma własnej osi. Dodatkowe pola pokazują brak rozróżnienia X i Y w zadanym modelu. Sam wysoki iloczyn skalarny dla tej samej etykiety cechy nie odpowiada na pytanie o odrębność drugiej etykiety. To dwa odrębne zadania interpretacyjne.

**C6.** Równość wektorów jest tutaj dowiedziona, bo podano dokładnie wszystkie składniki. Nie obserwowaliśmy cech ludzi, nie testowaliśmy narzędzi, nie oszacowaliśmy powiązań w populacji i nie przeprowadziliśmy żadnej walidacji. Zatem nie wolno przenosić tej konstrukcji na realne twierdzenie o nieistnieniu czy równoważności cechy. Wniosek pozostaje matematyczny.

## D — Znak i niewidoczne pole

**D1.** Nowe YB = (0, −4/5, 0, −3/5). Suma kwadratów nadal wynosi 16/25 + 9/25 = 1. XA–YB = 0 (brak wspólnych niezerowych współrzędnych), YA–YB = −16/25, XB–YB = −9/25. To ostatnie wartości miały w W znaki dodatnie. Pozostałe trzy pary niezawierające YB nie zmieniają się.

**D2.** Macierz:

| s | XA | YA | XB | YB |
|---|---:|---:|---:|---:|
| XA | 1 | 9/25 | 16/25 | 0 |
| YA | 9/25 | 1 | 0 | −16/25 |
| XB | 16/25 | 0 | 1 | −9/25 |
| YB | 0 | −16/25 | −9/25 | 1 |

Moduły wszystkich wpisów są takie same jak w W. Znak jest informacją o kierunku podobieństwa. Właśnie dlatego opublikowanie samych modułów uniemożliwiłoby rozróżnienie tej konkretnej zmiany.

**D3.** W obu liczbach występuje ta sama wielkość modułu, ale jedna odpowiada zgodnemu, druga przeciwnemu kierunkowi w modelu. Gdyby zadanie wymagało odróżnienia kodowania tych samych pojęć w sposób kierunkowy, moduł usuwa tę informację. Wartość ujemna nie jest automatycznie „błędem”, który należy zamienić na dodatnią.

**D4.** Znamy jawną operację: przemnożenie wszystkich współrzędnych YB przez −1. Powtórzenie tej operacji przywraca oryginalny wektor, a więc pola YA–YB i XB–YB odpowiednio +16/25 i +9/25. Nie wolno zakładać, że każde ujemne podobieństwo wynika z odwróconej osi; takie wyjaśnienie zależy od wyraźnej informacji o kodowaniu, którą w modelu podano.

**D5.** Na kopii tabeli pole YA–YB jest nieznane. Ponieważ znamy odrębną receptę na oba wektory, możemy w zadanym modelu obliczyć −16/25. Wynik zapisujemy jako wartość wyprowadzoną z recepty, nie czytaną z zasłoniętego pola. Gdy recepty brak, nie wolno automatycznie odtworzyć wartości z innego pola tej samej etykiety. Jeżeli zasłonięto tylko jeden symetryczny wpis, jego odpowiednik w drugim trójkącie można odczytać pod warunkiem, że jest to ta sama kompletna macierz; w zadaniu rozważamy brak informacji o tej parze.

**D6.** Przykład: „Dwie etykiety cechy i dwie etykiety metody tworzą cztery rodzaje pól. Kierunek kodowania trzeba zachować jawnie, bo przeciwne znaki mają inne znaczenie w iloczynie skalarnym. Wnioski dotyczą wyłącznie określonych z góry wektorów i nie potwierdzają żadnej rzeczywistej trafności klinicznej”.

## Rubryka samosprawdzenia

| Kompetencja | Wyjaśniam samodzielnie | Potrzebuję przykładu | Wracam do teorii |
|---|---|---|---|
| Rodzaje pól MTMM | Oznaczam wszystkie cztery | Myli mnie etykieta cechy z metodą | Powtarzam W |
| Wzorce relacji | Porównuję całą strukturę | Patrzę na jedną wartość | Powtarzam A |
| Niezależność | Odróżniam kopię od nowej treści | Liczę kopię jako nowy dowód | Powtarzam B |
| Różnicowanie cech | Rozpoznaję wspólną oś | Różna nazwa jest dla mnie dowodem | Powtarzam C |
| Znak i brak | Zachowuję znak, oddzielam brak | Uzupełniam bez uzasadnienia | Powtarzam D |

Uzupełnij [12 pytań samosprawdzenia](36_1_praktyka_cecha_i_metoda_mtmm_samosprawdzenie.gift) wyłącznie na podstawie własnych kart. Wyjaśnij jedną różnicę między podobieństwem a niezależnością. Nie formułuj wniosków o metodach medycznych. To nie jest egzamin ani potwierdzenie kompetencji.
