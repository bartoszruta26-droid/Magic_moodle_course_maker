# 61.1 – Klucz i rubryka samokontroli

Nie jest to formalne ocenianie, pomiar zdolności ani zadanie z rozpoznawania prawdziwych gatunków. Wszystkie węzły i liście są umownymi znakami, a drzewa są jawnie podane. Zdolność do rozpoznania zbioru w fikcyjnej tablicy nie potwierdza wiedzy o jakiejkolwiek rzeczywistej relacji biologicznej. Dopuszczamy równoważne zapisy zbiorów i inne kolejności ich wymieniania przy zachowaniu tego samego członkostwa. W odpowiedziach nazwę przodka i potomków odnosimy zawsze do wskazanego drzewa.

## A. Zbiory i ich zawartość

| Grupa | Najbliższy wspólny węzeł | Cała gałąź | Typ w modelu |
|---|---|---|---|
| G1 | V | V,A,X,B,C | mono |
| G2 | V | V,A,X,B,C | para |
| G3 | U | U,V,A,X,B,C,W,D,E | poli |
| G4 | X | X,B,C | mono |
| G5 | U | wszystkie węzły i końce | mono |

G1 zawiera węzeł V oraz wszystkich jego potomków, także pośredni X i jego końce B,C. G2 zawiera V i A, lecz wyłącza całą linię X→B,C. Zatem nie obejmuje całego kladu V. G3 łączy A i D z dwóch linii; ich wspólnym przodkiem jest U, który został jawnie pominięty. W G4 MR jest X, grupa zawiera X i obie końcowe linie. Możemy wyróżnić klad X wewnątrz większego kladu V. Mniejsza liczba członków nie jest błędem, jeśli tworzą pełne poddrzewo. G5 obejmuje całą strukturę, razem z korzeniem. 

Poprawiony podpis: G1 jest kladem V, a G2 jest grupą zawierającą V i A, ale pomijającą X i całą potomną linię B,C. Nie opisujemy nakładających się nazw jako sprzecznych tylko dlatego, że klad G4 jest częścią G1. Samokontrola: czy wskazano pięć węzłów i prawidłowe typy? Czy wymieniono pominiętą linię G2 i relację zagnieżdżenia G4?

## B. Lista samych końców

Najbliższy wspólny przodek C,D,E to M, którego pełny zbiór liści wynosi C,D,E. Rejestr 1 dokładnie odpowiada liściom kladu M, jednak pełne członkostwo wewnętrznych węzłów nie jest opisane. Można nazwać zbiór końców zgodnym z pełnym poddrzewem, ale zgodnie z konwencją tego ćwiczenia nie dopisujemy brakujących węzłów jako jawnie należących do zbioru. 

Dla C,D przodkiem jest M; pełny zbiór jego końców to C,D,E. Rejestr 2 daje niepełną listę. Możliwa grupa {M,C,N,D} zawiera M, lecz pomija E, czyli jest parafiletyczna. Możliwa grupa {C,D} nie zawiera M, łącząc końce z różnych potomnych linii, i w ustalonej tu konwencji jest polifiletyczna. Oba zbiory mają ten sam wykaz końców. Bez dodatkowej informacji o członkostwie węzłów rejestr 2 nie rozstrzyga, który typ ma miejsce. Rejestr 3 jawnie zawiera M i wyłącza E. Rejestr 4 jawnie nie zawiera M; jest grupą z różnych linii. Nie należy traktować faktu istnienia węzła M w drzewie jako automatycznego włączenia go do dowolnej grupy.

Samokontrola: czy rozpoznano pełny zbiór końców dla rejestru 1 i dwa warianty rejestru 2? Czy rozróżniono brak informacji od jawnego wyłączenia przodka?

## C. Obrót a inna krawędź

| Para | Rysunek 1 | Rysunek 2 | Rysunek 3 |
|---|---|---|---|
| A,B | I | I | I |
| C,D | J | J | J |
| D,E | K | K | J |

Rysunki 1 i 2 mają ten sam zbiór skierowanych krawędzi. Kolejność dzieci zmieniono przy H, J, K oraz I, ale każda relacja bezpośredniego rodzica i dziecka jest identyczna. Stąd niezmienna pozostaje też relacja potomności. W rysunku 3 K prowadzi teraz do C i E, a D jest bezpośrednim dzieckiem J. MR(D,E) to J, nie K. Dla tej struktury pełny klad K ma skład {K,C,E}. Grupa {K,D,E} jest pełnym kladem w pierwszym rysunku, ale w trzecim nie jest nawet podzbiorem potomnej gałęzi K, ponieważ D pochodzi z innej gałęzi J. Zawarty w grupie K nie jest najbliższym wspólnym przodkiem wszystkich jej elementów. Wspólny węzeł J nie jest częścią grupy, stąd przy jawnie zadanym członkostwie w trzecim modelu grupa nie jest monofiletyczna.

Obrót zmienia wyłącznie rozmieszczenie graficzne. Zmiana krawędzi zmienia strukturę zadanego modelu; nie pozwala wnioskować o zmianach faktycznych organizmów. Samokontrola: czy tabela zawiera poprawne MR dla trzech rysunków? Czy wymieniono C zamiast D w kladzie K w rysunku 3?

## D. Wspólny nadruk

MR(A,D) to Z; MR(B,E) również Z. Pełny zbiór końców Z to A,B,C,D,E. Ani Gwiazda, ani Kwadrat nie obejmują całej gałęzi Z, a ich jawne zbiory nie zawierają Z. W konwencji modelu są grupami polifiletycznymi określonymi przez etykietę drukarską. Wszystkie końce mają jedynie wspólną fikcyjną strukturę opisaną listą krawędzi. Nie wiemy, skąd pochodzi sam nadruk i czy miałby być dziedziczony: nie jest to podana właściwość modelu. 

Klad P zawiera {P,A,B}; jego dwa końce mają różne znaczniki, ale to nie zmienia faktu, że pod P podano dokładnie A i B i nie wprowadzono dalszych gałęzi. Potomność zależy w tym zadaniu od zadanych krawędzi, a nie od podobieństwa znaków. Poprawna notatka w katalogu powinna zaznaczyć, czy nazwa grupy odnosi się do nadruku, czy do kompletnej gałęzi. Nie próbujemy rekonstruować przodków z etykiet. Samokontrola: czy podano MR Z dla obu grup? Czy odróżniono nadruk od członkostwa i nie przypisano mu nieudokumentowanej historii?

## E. Zakres wersji

W T4a potomkowie Y to A,B. U obejmuje Y i obydwa końce; jest pełnym kladem Y. W T4b potomkowie Y to A,B,E. U wciąż zawiera Y,A,B, lecz jawnie pomija E; jest grupą parafiletyczną względem Y w drugim szkicu. W T4c E należy do gałęzi Z, więc potomkowie Y znów są dokładnie A,B i U pozostaje pełnym kladem. Nie każde ujawnienie dodatkowego końca zmienia zakres danej grupy: decyduje miejsce jego powiązania w podanym modelu. 

Dobra adnotacja: „U jest pełną gałęzią Y w T4a i T4c, ale w T4b nie obejmuje dodatkowego jawnego potomka E. Stary podpis jest prawidłowy tylko w odpowiedniej wersji drzewa”. Nie przyjmujemy, że dodatkowy węzeł jest faktycznym odkryciem ani że historycznie nastąpiła zmiana: T4a–c są wariantami zadania, nie danymi. Gdyby nie określono miejsca E, nie moglibyśmy rozstrzygnąć, czy zmienił się zbiór potomków Y. Samokontrola: czy sprawdzono trzy zestawy potomków? Czy wskazano T4c jako kontrprzykład dla twierdzenia, że każdy nowy koniec zmienia klad Y?

## F. Przykładowa poprawka

A i D z T1 mają przodka U, ale nie są pełną gałęzią U. Rysunki 1 i 2 z C różnią się kolejnością i nie różnią listą krawędzi. Gwiazdy A,D z T3 mają ten sam nadruk, lecz nie obejmują całej gałęzi Z. W B lista końców C,D odpowiada zarówno grupie zawierającej M i pomijającej E, jak i grupie jawnie pozbawionej M. Właściwe zdania: pełny klad zawiera węzeł przodka i wszystkich jego potomków; obrót zachowujący krawędzie nie zmienia relacji w drzewie; znacznik drukarski nie stanowi dowodu kompletnej wspólnej gałęzi; przy liście niepełnych końców dodatkowo ustalamy członkostwo najbliższego wspólnego przodka. Drzewo zadano wprost, nie wnioskowano go z danych biologicznych. Nie oznaczono skali krawędzi, dlatego nie pozwalają one porównywać okresów ani liczby zmian. Samokontrola: czy każdy z czterech kontrprzykładów występuje w poprzednich zadaniach? Czy poprawiona notatka zachowuje ograniczenia modelu?

## Rubryka samokontroli

Zaznacz po dwa pola dla każdej stacji: pierwszy element dotyczy poprawnego odczytu struktury, drugi właściwego ograniczenia interpretacji. Razem dwanaście pól, bez punktów formalnych i bez progu kwalifikacyjnego. A: klasyfikacja i pominięta linia; B: końce i członkostwo MR; C: tabela i niezmienniki; D: MR i nadruk; E: wersje i zakres; F: kontrprzykłady i granice. Jeśli któreś pole wymaga powtórki, wróć do jawnej listy krawędzi i wyjaśnij różnicę w jednym zdaniu. Samodzielne 12 pytań GIFT z informacją zwrotną służy wyłącznie nieocenianej powtórce. Nie importowano go do Moodle ani do istniejącego banku oceniania.
