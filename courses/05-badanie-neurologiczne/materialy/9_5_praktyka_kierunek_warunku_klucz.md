# 9.5. 🔑 Klucz i rubryka samooceny: kierunek warunku

Rozwiązania dotyczą wyłącznie fikcyjnych etykiet muzealnych. Materiał nieoceniany; nie służy do decyzji medycznej ani walidacji kompetencji klinicznych. Najpierw wykonaj ćwiczenia z [karty uczestnika](9_5_praktyka_kierunek_warunku.md), potem porównaj tok rozumowania. Jeżeli własne rozwiązanie używa innych symboli, lecz zachowuje zakres i warunki, może być równie poprawne.

## 1. Cztery kartoniki

R: P → Q, wszystkie gwiazdy posiadają ramkę. Odwrotność Q → P, każda ramka ma gwiazdę. Przeciwstawna ¬Q → ¬P, brak ramki oznacza brak gwiazdy. Odwrotna przez zanegowanie obu członów ¬P → ¬Q, brak gwiazdy oznacza brak ramki. R i przeciwstawna są prawdziwe w katalogu K, pozostałe fałszywe. K2 i K5 mają P=nie, Q=tak, a więc obalają Q → P i ¬P → ¬Q. K3 i K6 nie mają gwiazdy ani ramki; nie pokazują przypadku P i ¬Q.

Poprawne zdania: „Gwiazda pojawia się tylko na etykiecie z ramką” i „Wystarczy, że karta ma gwiazdę, aby przyjąć, że ma również ramkę”. Zdanie nierównoważne: „Ramka pojawia się tylko na etykiecie z gwiazdą”. Dobra fiszka może zaznaczyć, że ramka jest konieczna dla gwiazdy, ale obecność ramki nie jest wystarczająca dla gwiazdy. K2 i K5 stanowią konkretne dowody przeciw automatycznemu odwróceniu kierunku.

Samosprawdzenie: czy dla każdej fałszywej formuły podano numer karty i obie wartości? Samo stwierdzenie „nie wynika” bez przedstawienia kontrprzykładu jest niepełne, ale nie oznacza, że cała praca wymaga rozpoczęcia od nowa.

## 2. Przyjęta reguła versus sprawdzana hipoteza

Jeżeli umowa jest przyjęta jako prawdziwa w modelu, L3 nie może mieć trójkąta (P=nie, W), bo Q=nie. L4 musi posiadać numer (Q=tak, W), bo P=tak. L5 dopuszcza zarówno P=tak jak i P=nie, ponieważ Q=tak. L6 dopuszcza oba stany Q, bo P=nie. W oznacza wnioskowanie, nigdy odczyt.

Jeśli reguła jest hipotezą, L3 potencjalnie obala ją wtedy, gdy P=tak; L4 obala ją przy Q=nie. L5 i L6 nie mogą jej obalić niezależnie od brakującego pola. Minimum wynosi zero kontrprzykładów, maksimum dwa. Przedział dotyczy logicznie możliwych uzupełnień podanych kart, a nie prawdopodobieństwa ani pomiaru statystycznego. Nie ma informacji, że każde uzupełnienie jest równie prawdopodobne.

Przykład poprawionej notatki: „W pełnych L1 i L2 nie ma kontrprzykładu do hipotezy. L3 oraz L4 mają brakujące pola, które odpowiednio uzupełnione mogą dać kontrprzykład. Z założenia prawdziwości R można wyprowadzić wartości dwóch pól, ale nie są niezależnymi danymi potwierdzającymi R.” Jeżeli odczytamy na L3 P=tak, przy Q=nie mamy kontrprzykład; jeżeli P=nie, karta zgadza się z R. Uwaga: zgodność pojedynczej karty nie udowadnia wszystkich nieprzeczytanych wierszy. Uczestnik, który początkowo wstawił automatycznie „nie” w każde puste pole, powinien wrócić do L4 i zauważyć, że taki zabieg produkuje sztuczne odrzucenie reguły.

## 3. Łańcuch

P → Q i Q → R dają P → R. Na M1 z P=tak otrzymujemy Q=tak, a z Q=tak otrzymujemy R=tak. W M2 z R=nie wynika Q=nie oraz S=nie; z Q=nie wynika P=nie. S było już bezpośrednio odczytane jako nie, więc model jedynie potwierdza zgodność tej wartości z przyjętymi regułami.

M3 stanowi kontrprzykład do odwrotności R → Q i R → P: R=tak, Q=nie, P=nie. Nie obala P → R, ponieważ przesłanka P na M3 nie zachodzi. S=tak pokazuje w modelu inną wystarczającą drogę do R, lecz samo R nie dowodzi S. M4: Q=tak wymaga R=tak; P i S pozostają dowolne. M5: Q=nie wyklucza P; R=tak nie wyznacza S. Dwie zgodne kombinacje M5 to (P=nie,Q=nie,R=tak,S=nie) oraz (P=nie,Q=nie,R=tak,S=tak). Pierwsza nie łamie żadnej reguły, nawet jeżeli nie znamy innego powodu obecności w spisie. Reguła S → R nie mówi, że S jest jedyną drogą.

Graf: P→Q, Q→R, S→R. Tekstowo: P prowadzi do Q; Q prowadzi do R; S niezależnie prowadzi do R. Dodatkowy wniosek P→R jest konsekwencją połączenia dwóch pierwszych. Nie narysujemy R→P ani R→S jako ogólnie obowiązujących strzałek. Zauważ, że przyjęcie R→(Q lub S) byłoby nową, mocniejszą przesłanką, niewymienioną w zadaniu. Brak uzasadnienia źródłowego nie oznacza automatycznie fałszu takiej dodatkowej reguły, lecz brak podstaw do przyjęcia jej w tym modelu.

## 4. Zakres i wersja

A3 łamie V1, B2 łamie V2. A2 jest zgodna z V1, lecz nie z V2. B1 jest zgodna z V2, lecz nie z V1. A1 i B3 są zgodne z obiema wersjami. Zmiana V1 na V2 odwraca kierunek. Liczenie wszystkich kart tak, jakby należały do jednej reguły, nie jest uprawnione.

Przykładowe dzieje A3: (I) ten sam obiekt, ten sam czas, błąd zapisu Q, nowe świadectwo i jawna korekta starego zapisu; (II) dwa różne czasy rzeczywistej obecności koperty, niezmienny pierwszy odczyt, drugi odnosi się do późniejszego stanu. Potrzebne metadane obejmują identyfikator obiektu, czas obserwacji, czas zapisu, numer wersji reguły oraz informację, czy późniejsza karta jest korektą wcześniejszej, czy dodatkowym odczytem. Żadnej z tych historii nie wolno wybrać na podstawie samego dopisania litery b. Aktualizacja nie oznacza automatycznie wymazania wcześniejszej wersji ani faktycznego zdarzenia.

| karta | reguła | P | Q | obserwacja | wynik |
|---|---|---|---|---|---|
| A2 | P→Q | N | T | odczyt | zgodna z V1 |
| A3 | P→Q | T | N | odczyt | sprzeczna z V1 |
| B1 | Q→P | T | N | odczyt | zgodna z V2 |
| B2 | Q→P | N | T | odczyt | sprzeczna z V2 |

Uczciwy komunikat: „W archiwum istnieją dwa odnotowane kontrprzykłady do reguł obowiązujących w ich wersjach. A3b ma inną wartość Q, lecz związek z A3 nie jest udokumentowany. Nawet przy potwierdzonym skorygowaniu A3 pozostaje B2.” Przy narzuceniu równoważności obu wersjom niezgodne byłyby A2,A3,B1,B2; ten wynik odpowiada innemu pytaniu, a nie poprawieniu pierwotnego audytu.

## 5. Komunikat

Poprawne drugie i czwarte twierdzenie, gdy K→D jest założone jako prawdziwe. Pierwsze i trzecie są odrzucone przez O2: D istnieje przy K=nie. O4 ma znaną wartość D=nie. Jeżeli reguła jest przyjęta, z niej wynika K=nie, lecz odczyt K nadal nie nastąpił. Jeżeli celem jest sprawdzenie reguły, O4 pozostaje możliwym kontrprzykładem.

Przykładowy komunikat: „Mamy opisy trzech w pełni odczytanych eksponatów, nie wszystkie opisy pochodzą z podpisów. Zgodnie z przyjętą w tej edycji regułą brak opisu oznacza brak podpisu; nie działa to w odwrotnym kierunku. W O4 podpis pozostaje nieodczytany. Mówimy o tych kartach i założonej regule wystawy.” Własny przykład może wykorzystywać żółtą kropkę P i opaskę Q. Karta bez kropki, ale z opaską obala tylko odwrotność Q→P, a nie P→Q. Wszystkie cztery możliwe kombinacje to T/T,T/N,N/T,N/N. Porównaj swój drugi kontrprzykład, jeśli jest inny: czy naprawdę spełnia przesłankę formuły, którą chcesz obalić, i jednocześnie zaprzecza jej następstwu?

## 🪞 Samoocena (12 punktów informacyjnych, bez zaliczenia)

- **2 pkt:** poprawny kierunek, odróżnienie konieczności i wystarczalności (1 za formuły oraz 1 za słowny przykład).
- **2 pkt:** dokładne kontrprzykłady (1 za identyfikatory oraz 1 za uzasadnienie par wartości).
- **2 pkt:** rozdzielenie hipotezy od przyjętej reguły oraz dwóch możliwych uzupełnień (po 1).
- **2 pkt:** poprawne prześledzenie łańcucha P→Q→R oraz odróżnienie równoległej drogi S (po 1).
- **2 pkt:** tabela wersji i dwie różne historie A3b (po 1).
- **2 pkt:** komunikat prosty, precyzyjny, ograniczony i własny kontrprzykład (po 1).

Wynik jest tylko informacją do powtórki. Nie wyznacza progu, ocen, kompetencji zawodowych ani bezpieczeństwa praktyki. Przy każdej części wskaż jedno zdanie, które chcesz ponownie przeanalizować. Zamiast zapamiętywać poprawną odpowiedź, zmień etykiety, zachowując pary i kierunek.

## 🎬 H5P — NIEOPERACYJNA specyfikacja bogatej prezentacji

W sprawdzonym drzewie tego kursu nie potwierdzono żadnego kompatybilnego lokalnego pakietu bogatych bibliotek H5P. Nie utworzono pliku .h5p, nie uruchamiano Moodle. Poniżej kompletny scenariusz do późniejszego ręcznego wdrożenia po zatwierdzeniu zgodności. Autorski [SVG](../assets/9_5_praktyka_kierunek_warunku.svg) i [GIF](../assets/9_5_praktyka_kierunek_warunku.gif) stanowią rzeczywiste osobne zasoby, nie symulację działającego H5P.

1. Ekran start: pokaz czterech faz, opis celu i przycisk „Rozpocznij bez animacji”. Punkt „Zakres” ujawnia wersję V1.
2. Ekran wyboru kierunku: uczeń zaznacza P→Q lub Q→P. Poprawna odpowiedź ujawnia strzałkę, błędna wyjaśnia różnicę między koniecznością a wystarczalnością.
3. Ekran hotspotów: wybór jednej z czterech kart T/T, T/N, N/T, N/N. T/N pokazuje kontrprzykład do P→Q, pozostałe wskazują, dlaczego nim nie są.
4. Ekran kolejności: ułóż trzy elementy „P”, „Q”, „R” według kierunku dwóch strzałek. Poprawna kolejność ujawnia P→R; inna prosi o sprawdzenie pierwszej strzałki. Tekstowa lista wyboru zastępuje przeciąganie.
5. Ekran wersji: odsłoń V1 i V2 osobno, przypisz A2 i B1. Feedback opisuje, że te same pola mogą zostać ocenione różnie zależnie od reguły.
6. Ekran końcowy: wybierz komunikat rozdzielający fakty, model i nieodczytane pola. Odpowiedź niepoprawna otrzymuje wskazówkę, aby nazwać zakres i nie wypełniać pytajników założeniem. Można wrócić do dowolnej fazy.

GIF przedstawia cztery fazy: zakres, kierunek, kontrprzykład, notatka, jednokrotne odtworzenie 4 × 0,8 s; bez audio, migotania i zewnętrznych zasobów. Bez GIF kolejność jest jawnie opisana tutaj i na SVG. Odpowiednik klawiaturowy wykorzystuje Tab, Enter i przyciski kolejnych ekranów po wdrożeniu; teraz tabela i numerowana lista są pełnym odpowiednikiem. Niezależnie od trybu można rozwiązać pięć pracowni oraz [12 pytań](9_5_praktyka_kierunek_warunku.gift). Wykonanie adaptacji i test renderu pozostają do przyszłej weryfikacji.

Źródła, ograniczenia i licencje: jak w [karcie uczestnika](9_5_praktyka_kierunek_warunku.md), przede wszystkim [OpenStax 5.2](https://openstax.org/books/introduction-philosophy/pages/5-2-logical-statements) oraz [2.7](https://openstax.org/books/contemporary-mathematics/pages/2-7-logical-arguments). Wszystkie przykłady, grafika i GIF są autorskie; żadnego materiału wideo nie kopiowano.
