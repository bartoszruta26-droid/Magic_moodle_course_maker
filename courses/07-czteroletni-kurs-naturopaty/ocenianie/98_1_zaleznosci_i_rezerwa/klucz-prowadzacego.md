# 98.1. Zależności i rezerwa czasu — klucz prowadzącego

Wyłącznie model papierowego planowania projektu edukacyjnego. Nie jest planem opieki zdrowotnej, nie nadaje uprawnień, nie ocenia pilności ani nie proponuje żadnej procedury. Wszystkie wartości umowne. Na każdej stacji oceniamy rachunek oraz poprawne opisanie założeń i ograniczeń. Samo tempo pracy w modelu nie świadczy o jakości materiałów.

## A. Zależności i rezerwy

| Karta | ES | EF | LS | LF | Rezerwa |
|---|---:|---:|---:|---:|---:|
| A | 0 | 2 | 0 | 2 | 0 |
| B | 2 | 6 | 3 | 7 | 1 |
| C | 2 | 5 | 2 | 5 | 0 |
| D | 6 | 8 | 7 | 9 | 1 |
| E | 5 | 9 | 5 | 9 | 0 |
| F | 9 | 10 | 9 | 10 | 0 |
| X | 10 | 10 | 10 | 10 | 0 |

A1: poprawny graf A→B→D→F→X i A→C→E→F→X. Karta X nie ma czasu wykonania, ponieważ jest oznaczeniem momentu odbioru. Nie oznacza to, że każdy rzeczywisty odbiór jest natychmiastowy; to założenie danej planszy. A2: przy F maksymalizujemy EF D i E, odpowiednio 8 i 9. Obie gałęzie mają obowiązkowo doprowadzić do F, zatem 9 jest najwcześniejszym wspólnym momentem. Sumowanie 8+9 dałoby podwójną część wspólną A i myliłoby równoległość z kolejnością.

A3: długości dróg A–B–D–F–X=2+4+2+1=9, A–C–E–F–X=2+3+4+1=10. Druga droga jest krytyczna, termin odbioru to 10τ. Ścieżka krytyczna jest cechą struktury czasowej, nie hierarchią znaczenia materiałów. A4: od X w 10 ustalamy LF F=10, LS F=9. Obie poprzednie karty mają LF=9; D potrzebuje 2τ, więc LS D=7, E potrzebuje 4τ, LS E=5. B ma LF=7 i LS=3, C ma LF=5 i LS=2. LF A to minimum z LS B=3 i LS C=2, zatem 2. Najpóźniejszy start A wynosi zero. Rezerwa B i D wynosi po 1 względem ich indywidualnego najwcześniejszego rozpoczęcia, ale dotyczy tej samej drogi. Nie jest sumą 2.

A5: gdy B rozpoczyna się w 3, kończy w 7, D trwa od 7 do 9. F rozpoczyna się w 9, bez zmiany końca 10. Jedna jednostka rezerwy została zużyta, nie pozostała kolejna identyczna jednostka dla D. Gdy B rozpocznie się w 4, kończy w 8, D kończy w 10, F kończy w 11. Opóźnienie wynosi 1 mimo przesunięcia B o 2, ponieważ pierwsza jednostka mieściła się w rezerwie.

A6: przykładowa nota „Najwcześniejszy modelowy odbiór X wypada po 10τ; droga krytyczna prowadzi przez A,C,E,F. Rezultat zakłada dostępność zasobów, stałe czasy i wykonanie każdej kontroli, nie potwierdza samodzielnie jakości opracowania”.

## B. Dwie drogi i wykorzystanie rezerw

| Wersja | G–H–K–M | G–J–L–M | Termin |
|---|---:|---:|---:|
| B0 pierwotna | 10 | 10 | 10 |
| B1 H krótsze o 1 | 9 | 10 | 10 |
| B2 H i L krótsze o 1 | 9 | 9 | 9 |
| B3 L dłuższe o 2 względem B0 | 10 | 12 | 12 |

B1 (podpunkt pierwszy): G od 0 do 1, H od 1 do 6, J od 1 do 4, K od 6 do 8, L od 4 do 8, M od 8 do 10, Z=10. Obie drogi mają po 10τ. Wszystkie aktywne zadania znajdują się na przynajmniej jednej drodze krytycznej, całkowita rezerwa wynosi zero.

B2: w wersji B1 H kończy w 5, K w 7. Druga gałąź nadal kończy w 8, M od 8 do 10. Pierwsza droga ma jednostkę zapasu, druga nadal jest krytyczna. Skrócenie H dało krótszą drogę, ale nie wcześniejszy odbiór. B3: skrócenie L również o 1 zmienia koniec L z 8 na 7, M od 7 do 9. Obie drogi mają długość 9, obie znów są krytyczne. Skrócono projekt o 1 względem B0, choć łączna suma skróceń zadań wynosi 2. W projekcie równoległym oszczędności czasu pracy czynności i oszczędność czasu całego projektu to odmienne wielkości.

B4: w wariancie B3 L trwa 6, a J kończy w 4. L kończy więc w 10, M od 10 do 12. Droga przez J i L jest krytyczna, druga ma rezerwę całkowitą po 2 dla H i K przy pierwotnych startach. B5: jeśli H zacznie dwie jednostki później (3 zamiast 1), kończy w 8, K może zacząć w 8 i skończyć w 10, co nie opóźnia M. Gdy dodatkowo K opóźni się względem tego momentu o 2, zacznie w 10 i skończy w 12, M kończy w 14. Nie można zsumować rezerw H i K do czterech niezależnych jednostek zapasu. Przesunięcie pierwszej karty już wpływa na następną. 

B6: poprawne zestawienie 10,10,9,12 w oddzielnych wierszach B0–B3. Wersja B3 jest wariantem równoległym względem B0, nie kolejnym po B2. Za pełny punkt uznajemy odpowiedź z wartościami i wyjaśnieniem, że nie wolno liczyć B3 od już skróconego L.

## C. Ograniczony zasób

| Warunki | Koniec A | Koniec obydwu B/C | Start D | Koniec |
|---|---:|---:|---:|---:|
| 2 wykonawców, D dostępne | 2 | 6 | 6 | 8 |
| 1 wykonawca, B potem C | 2 | 9 | 9 | 11 |
| 1 wykonawca, C potem B | 2 | 9 | 9 | 11 |
| 2 wykonawców, D od 10 | 2 | 6 | 10 | 12 |
| 1 wykonawca, D od 10 | 2 | 9 | 10 | 12 |

C1: A trwa 2, B od 2 do 6, C od 2 do 5, D od 6 do 8. Krytyczna droga A–B–D, C ma rezerwę 1. C2: w pierwszym wariancie B od 2 do 6, C od 6 do 9; w drugim C od 2 do 5 i B od 5 do 9. D od 9 do 11 w obu. Łączna potrzeba wykonawcy 7τ musi zostać umieszczona po czasie 2.

C3: logiczne zależności pozostają A→B, A→C, B→D, C→D. Dodatkowy zapis kolejności pracy B→C jest jedynie decyzją o użytkowaniu wspólnego zasobu, a nie wymaganiem treści. Po przywróceniu dwóch wykonawców ten wymuszony porządek może przestać obowiązywać; nie zmienia to podstawowych zależności. Jeśli oznaczono go na grafie jako dodatkową strzałkę, potrzebna osobna etykieta „ograniczenie zasobu, wariant 1 wykonawca”.

C4: dla dwóch wykonawców obie karty gotowe w 6, oczekiwanie na D trwa 4. Dla jednego wykonawcy gotowe w 9, oczekiwanie trwa 1. Obie wersje kończą się w 12. Nie sumujemy rezerw i ograniczeń automatycznie, lecz porównujemy ich wpływ na faktyczny najwcześniejszy start D. C5: dodatkowy wykonawca poprawia czas przygotowania materiałów z 9 na 6, ale przy dostępności D od 10 nie zmienia terminu odbioru projektu. Oczekiwanie to w tym wariancie 4 zamiast 1. Można wykorzystać ten czas organizacyjnie, ale nie można stwierdzić, że jego istnienie świadczy o stratach lub błędzie bez danych o pozostałych zadaniach.

C6: metryka ma wskazywać oba rodzaje zależności, identyfikator wariantu, czas i warunki. Przykład „C4: graf logiczny nie zmienił się; dwóch wykonawców B i C; D dostępne od 10; odbiór modelowo 12; sprawdzenie dotyczy tylko przygotowania kart przy stałych czasach”. Nie uznajemy czasu z obliczeń za potwierdzenie wykonania.

## D. Warunek odbioru

| Wersja | B koniec | C koniec | E koniec | D koniec = X |
|---|---:|---:|---:|---:|
| P1 | 5 | 4 | nie dotyczy | 7 |
| P2 | 5 | 4 | 7 | 9 |
| P2, B krótsze o 1 | 4 | 4 | 7 | 9 |
| P2, E krótsze o 1 | 5 | 4 | 6 | 8 |

D1: P1 droga przez B ma 2+3+2=7, przez C 2+2+2=6. P2 droga przez C,E ma 2+2+3+2=9. Dwie z trzech jednostek E zwiększyły termin, ponieważ gałąź C miała poprzednio jednostkę rezerwy. W P2 krytyczna A→C→E→D→X. D2: skrócenie B nie skraca projektu, bo dostarczenie E nadal wyznacza najwcześniejszy start D=7. Skrócenie E o 1 umożliwia rozpoczęcie D=6, koniec 8. Nie oznacza to, że E można pominąć; w modelu przyjęto inną długość, nie inny zakres zadania.

D3: jeśli liczymy wszystkie karty łącznie z X, P1=4/5=80%, P2=4/6≈66,7%. To odsetki wpisów rejestru dla odmiennych wersji. Jeśli pytanie dotyczy prac, X jest punktem odbioru o zerowym czasie. P1 ma cztery czynności, P2 pięć; ocena ukończenia prac może zatem być liczona na wykazie samych czynności z oddzielnym statusem odbioru. Bez listy ukończonych kart nie wiemy, czy X był jedną z czterech. Uczestnik może liczyć faktycznie zapisane czynności i oddzielnie odbiór, jeśli jawnie stwierdzi założenie.

D4: przy wpisach A,B,C,D oraz braku E i X nie ma dowodu wykonania całego grafu P2. Mamy zapis oznaczony jako ukończone D, lecz zgodność D z jego obowiązkowymi poprzednikami nieustalona. Możliwy jest niewprowadzony wpis E albo użycie wersji P1 przy tworzeniu D. Nie może tego rozstrzygnąć sam rachunek.

D5: przykład metryki: „opracowane A,B,C,D według rejestru; E – brak wpisu; X – niepotwierdzony odbiór; kompletność wpisów 4/6 z wliczonym X; zgodność kolejności z P2 – nieustalona”. Status „gotowe do przeglądu” opisuje przekazanie materiału do kolejnego etapu, „przegląd zakończony” potwierdzony wynik kontroli, a X potwierdzony odbiór. D6: raport nie może sugerować, że brak E jest tylko formalnością lub że cztery karty gwarantują ukończenie. Poprawna nota zawiera odrębne warunki grafu, aktualną wersję P2, modelowy czas 9τ i brak potwierdzonego E/X.

## Rubryka

Każdy z sześciu podpunktów na stacji wart jest jeden punkt, razem 24. Pełny punkt za odpowiedź z rachunkiem lub uzasadnieniem wymaganym w poleceniu; pół za częściowo poprawny wniosek z jednym istotnym brakiem, zero za brak albo sprzeczność z modelem. Przy kolejnym rachunku wykorzystującym błędną liczbę nie odejmujemy punktów wielokrotnie, jeśli dalszy tok jest konsekwentny.

| Stacja | Kryterium | Informacja zwrotna |
|---|---|---|
| A | prawdziwe poprzedniki, poprawne maksimum/minimum | „Sprawdź dołączenie obu gałęzi”. |
| B | zmiana czasu pojedynczej drogi i całego projektu | „Przelicz wszystkie najdłuższe drogi”. |
| C | ograniczenie zasobu odrębne od logiki | „Kto może pracować równolegle?”. |
| D | status, wersja, odbiór oraz mianownik | „Wpis w rejestrze nie kończy kontroli”. |

Dopuszczamy równoważne tekstowe listy zależności zamiast rysunku. Zaliczenie nie jest potwierdzeniem zdolności prowadzenia świadczeń zdrowotnych. Uczestnik po otrzymaniu klucza porównuje własny sposób zapisu wersji, poprawia jeden błąd z uzasadnieniem i przedstawia wspólną definicję rezerwy. Bank GIFT i H5P stanowią uzupełnienie dydaktyczne, bez potwierdzenia importu do konkretnej instalacji Moodle.
