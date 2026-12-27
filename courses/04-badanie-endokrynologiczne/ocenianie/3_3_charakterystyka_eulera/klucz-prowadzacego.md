# 3.3 — Charakterystyka Eulera: klucz prowadzącego

Wszystkie odpowiedzi odnoszą się do abstrakcyjnej papierowej kratki, nie obrazów medycznych. Zachowujemy ustaloną w zadaniu konwencję i nie rozszerzamy wniosków na rzeczywiste osoby ani problemy kliniczne.

## A — porównanie czterech wielkości

| Plansza | Pola X | C | H | χ |
|---|---:|---:|---:|---:|
| A1 | 8 | 1 | 1 | 0 |
| A2 | 8 | 1 | 0 | 1 |
| A3 | 8 | 2 | 0 | 2 |
| A4 | 13 | 1 | 2 | −1 |
| A5 | 0 | 0 | 0 | 0 |

1. Uzasadnienie: A1 jest pierścieniem; środkowa kropka nie ma drogi do pustego marginesu. A2 jest pełnym prostokątem; wszystkie puste pola leżą na zewnątrz. A3 składa się z dwóch rozłącznych bloków pełnych, odstęp między nimi jest połączony z tłem; nie jest otworem. A4 ma jeden połączony prostokąt z dwoma izolowanymi polami tła w środku. W A5 całość tła jest połączona z zewnętrzem, a brak pól X oznacza C=0, nie C=1.
2. A1 i A2 mają osiem X, jednak χ odpowiednio 0 oraz 1. A2 i A3 mają H=0, lecz C różne, odpowiednio 1 i 2, więc χ również różna. Można podać też A3 i A1 jako parę o tej samej liczbie pól, z odmienną różnicą. Sama liczba pól nie opisuje ich uporządkowania. Różnica C−H nie jest miarą powierzchni papierowej figury.
3. A1 i A5 mają χ=0. W A1 C=1 i H=1, w A5 oba wynoszą zero. Nie są równoważne nawet na poziomie tych dwóch liczności. Nie należy interpretować wartości zero jako „brak figury” albo „brak otworów”. Zero oznacza tylko równość liczności C i H, o ile obie są wyznaczone w tym samym modelu.
4. A4: otwór pierwszy to (2,2), drugi (2,4). Po wypełnieniu jednego C=1,H=1,χ=0, liczba X=14. Po wypełnieniu obu C=1,H=0,χ=1, liczba X=15. Obie zmiany usuwają otwór, ale nie rozrywają ani nie łączą żadnych odrębnych składowych. Stąd każdorazowo różnica wzrasta o jeden. Jeżeli uczeń zamieni kolejność wypełniania pól, wnioski liczbowe pozostaną poprawne.
5. A3 po wypełnieniu dwóch kropek w pierwszym wierszu ma zapis XXXXXX / XX..XX. C=1, H=0, χ=1, liczba X=10. Drugi wiersz nadal zawiera dwie kropki połączone z zewnątrz. Zatem połączenie obu bloków nie oznacza wypełnienia pełnego prostokąta. Zmiana wyniku χ to −1, wynikająca z połączenia dwóch składowych. Nie jest to skutek nowego otworu.
6. Przykład: pełne XXX, czyli C1 H0 χ1; druga plansza XXX..X / X.X... / XXX..., czyli pierścień i odrębne X, C2 H1 χ1. Uczeń może wybrać inne rozmieszczenie przy zachowaniu rozłączności i jawnego marginesu. Musi wykazać różne H, a nie tylko różnicę liczby pól. Wniosek: charakterystyka Eulera jest pojedynczym skrótem informacji i nie wyznacza obu składników oddzielnie.

## B — zmiana otworu nie zawsze oznacza zmianę składowej

1. B0: 5+3+5=13 pól X; C=1, H=2, χ=−1. Dwie kropki w polach (2,2) i (2,4) należą do osobnych otworów; pomiędzy nimi znajduje się X. Obydwa otwory są otoczone X, a zewnętrzny margines nie jest częścią żadnego z nich.
2. Po usunięciu (2,3) wiersze brzmią XXXXX / X...X / XXXXX. C=1, H=1, χ=0, pól X jest 12. Trzy kropki w środkowym wierszu tworzą jeden zamknięty obszar. Obie dotychczasowe dziury połączyły się ze sobą, lecz nie z tłem zewnętrznym. Składowa X pozostaje połączona poprzez górny i dolny wiersz i boczne kolumny. Zmiana H wynosi −1 wskutek scalenia dwóch otworów, nie wskutek wypełnienia któregoś z nich.
3. Po usunięciu (1,2) zapis X.XXX / X.X.X / XXXXX. C=1, H=1, χ=0, pól X jest 12. Lewy wewnętrzny obszar tła ma drogę do pustego marginesu przez nową kropkę. Prawy otwór nadal jest zamknięty: sąsiednie pola naokoło (2,4) pozostają X także na przekątnych. Wynik C,H,χ taki sam jak w B.2, lecz geometria i mechanizm zmiany różne. W B.2 zachowano jeden połączony otwór, tutaj jeden otwór został włączony do tła zewnętrznego.
4. Po wypełnieniu (2,2) zapis XXXXX / XXX.X / XXXXX; C=1, H=1, χ=0, pól X=14. B.3 miało X=12. W obu przypadkach H maleje o jeden i C pozostaje, ale liczba pól zmienia się w przeciwnych kierunkach. Informację o dodaniu lub usunięciu można uzyskać przez porównanie liczby pól w tych konkretnych operacjach. Nie należy przy tym utożsamiać samej liczby pól z pełną historią figury.
5. Po usunięciu kolumny środkowej otrzymujemy XX.XX / X...X / XX.XX. C=2, H=0, χ=2, liczba X=10. Lewa i prawa część nie mają połączenia przez boki; obydwa poprzednie otwory stały się połączone z tłem przez środkowy pionowy pas kropek. Różnica χ wzrosła o trzy, ale nie dlatego, że każda pojedynczo usunięta kratka zawsze daje +1. To wynik ΔC=+1 i ΔH=−2 dla całej operacji. Należy sprawdzić końcową strukturę, a nie zgadywać na podstawie liczby zmian.
6. Dodanie odrębnego pola daje C=2, H=2, χ=0 i 14 pól X. B.4 również ma 14 pól i χ=0, lecz C=1,H=1. Dodając samotne pole, zwiększono C; w B.4 zmniejszono H. Obie operacje zwiększają tę samą różnicę o jeden, lecz różnią się matematycznym mechanizmem. Samo χ i liczba X razem nie rozstrzygają, która operacja zaszła.

## C — ta sama χ mimo zmiany struktury

1. C0: pierścień ma osiem X, blok cztery; łącznie 12 pól. C=2,H=1,χ=1. W lewym prostokącie otwór stanowi (2,2), prawy blok jest odrębną składową, oddzieloną kolumnami kropek. Zewnętrzny obszar między obiema częściami nie jest otworem.
2. Po wypełnieniu dwóch kropek w pierwszym wierszu: XXXXXXX / X.X..XX / XXX...., liczba X=14, C=1,H=1,χ=0. Połączenie istnieje w górnym wierszu, ale odstęp między częściami niżej nadal ma drogę do zewnętrznego tła poprzez dolny wiersz. Nie utworzono dodatkowego otworu i nie usunięto pierwotnego. Zmniejszono C o jeden.
3. Po wypełnieniu (2,2) bez dodawania połączenia: XXX..XX / XXX..XX / XXX...., X=13, C=2,H=0,χ=2. W odróżnieniu od C.2 operacja ta pozostawia obie składowe rozłączne, ale usuwa otwór. Wynik różnicy rośnie, choć w obu ćwiczeniach zwiększono liczbę pól X.
4. Wykonanie obu zmian daje XXXXXXX / XXX..XX / XXX...., X=15, C=1,H=0,χ=1. Początkowa χ była również 1, ale początkowe C=2 i H=1. Równość wynika z ΔC=−1 oraz ΔH=−1. Obie zmiany kompensują się w różnicy, a opisane własności topologiczne uległy zmianie. Twierdzenie „χ niezmieniona, więc C i H niezmienione” jest fałszywe.
5. Kolejność połączenie–wypełnienie daje wartości 1→0→1. Kolejność wypełnienie–połączenie daje 1→2→1. Końcowy rysunek i jego wartości są identyczne, bo obie operacje dotyczą rozłącznych pól i prowadzą do tego samego zestawu X. Nie oznacza to identycznego przebiegu różnicy. Gdy archiwum zawiera tylko wynik końcowy, nie można w nim odnaleźć kolejności tych zmian.
6. Przykładowa figura początkowa: X, C1,H0,χ1. Nowy układ: X..XXX / ...X.X / ...XXX. Dodano oddzielny pierścień, C2,H1,χ1. ΔC=+1 i ΔH=+1. Jeżeli wykonawca zaproponuje inną odległość pierścienia, nadal obowiązuje warunek rozłączności oraz jeden zamknięty otwór. W szczególności nie wystarczy dopisać pola obok pierwotnego X, bo może ono zostać częścią tej samej składowej.

## D — kompletność i niejednoznaczność

1. D1 przy ?=X: C1,H0,χ1. Przy ?=kropka: C1,H1,χ0. C jest ustalone; H i χ zależą od nieznanego środkowego pola. Również liczba X nie jest dokładnie znana (8 lub 9). Nie możemy przypisać jednego wyniku przez dowolne wypełnienie brakującej wartości.
2. D2 przy ?=X: pierścień C1,H1,χ0. Przy ?=kropka: otwarty pierścień C1,H0,χ1. Rozpatrywane pary C,H są takie same jak w D1, ale znaczenie statusu X i kropki dla otworu jest odwrotne: w D1 X wypełnia środkowe pole, w D2 X domyka brzeg. Dwa podobne katalogi możliwości nie dowodzą identyczności nieznanych pól.
3. D3 można rozszerzyć pustym marginesem: C1,H1,χ0. Można też dołączyć po prawej odrębne pole oddzielone kolumną kropek (XXX..X / X.X... / XXX...), C2,H1,χ1. Obie kompletacje zawierają dokładnie widoczny prostokąt. Pierwotny otwór jest zamknięty wewnątrz znanych pól, ale nie znamy żadnych dodatkowych składowych ani otworów poza kadrem. Nie mamy też podstaw do założenia ograniczonego rozmiaru rozszerzenia, zatem nie podajemy ogólnej górnej granicy C albo H.
4. Pary (1,0), (2,1), (3,2) wszystkie dają χ=1. Jedna wypełniona wyspa bez pierścieni; jedna wypełniona wyspa i jeden odrębny pierścień; wypełniona wyspa i dwa odrębne pierścienie. W każdej propozycji pierścienie są oddzielone pustym marginesem. Można zmienić ich wzajemne ułożenie bez zmiany C,H. Różnica nie rozstrzyga tej geometrii.
5. D1 i D2 mają skończone warianty zależne od jednego pola, dokładne C i warunkowe H,χ. D3 ma pewien znany fragment, ale brak zakresu całości; nie ma jednej rozstrzygniętej trójki dla całego obiektu. D4 określa dokładnie różnicę χ, lecz nie C ani H, ani liczbę pól, ani geometrię. Nie ma podanej maksymalnej wielkości planszy, więc samej χ nie używamy jako ograniczenia górnego obu liczności.
6. Przykład: „D1, wersja v1, pełny zakres 3×3 z pustym marginesem, liczba X 8 albo 9, C1, H0–1, χ0–1, pole (2,2) nieznane.” W v2 po potwierdzeniu pola możemy ustalić konkretne H,χ. Oddzielny zapis C,H pozwala dostrzec kompensację jak w C.4; wersja, zakres i pole nieznane pozwalają odróżnić zmianę figury od zmiany kompletności dokumentu. Zapis samego χ nie wystarcza.

## Rubryka

Każde polecenie A.1–D.6: 1 punkt za poprawne odpowiedzi z uzasadnieniem; 0,5 punktu za poprawną część wyniku lub rozumowanie z drobnym błędem arytmetycznym; 0 za pominięcie warunku zadania, nieuzasadnione zgadywanie lub przeniesienie wniosku na rzeczywisty przypadek. Maksymalnie 24 punkty, bez ustalania progu zaliczenia. Uznaj równoważne figury w zadaniach konstrukcyjnych, gdy mają właściwe C, H. Najważniejsze kryteria: osobne liczenie C i H, poprawne odróżnienie otworu od tła zewnętrznego, różnica C−H, rozpoznanie kompensacji oraz jawna kompletacja braków. Wskaż uczniowi odpowiednią stację do poprawy. Bank GIFT ma niezależny feedback i nie zastępuje ręcznej kontroli uzasadnień.
