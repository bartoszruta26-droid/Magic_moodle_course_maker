# 96.1 — Zadanie oceniane: stan ewidencyjny, historia przepływu i korekta zapisu

**Projekt pakietu oceniania do recenzji prowadzącego**, semestr VIII czteroletniego kursu naturopaty, temat organizacji zaopatrzenia, bez ingerencji w istniejące lekcje lub banki. Zadanie sprawdza umiejętność czytania i uzgadniania fikcyjnej ewidencji materiałów papierniczych na wystawę edukacyjną. Nie dotyczy rzeczywistych zapasów medycznych, produktów leczniczych, dokumentów farmaceutycznych, osób ani jakości i bezpieczeństwa produktów. Nie ustalamy procedur zaopatrzenia aptecznego, warunków przechowywania, decyzji wydawania, utylizacji ani kwalifikacji zawodowych. Wszystkie miejsca, przedmioty, liczby i czasy są wymyślone. Pakiet nie jest instrukcją wdrożeniową, prawną lub medyczną. Nie zaimportowano go do Moodle.

## Cel i zasady wykonania

Umiejętność odtwarzania historii zapisu jest ważnym składnikiem rzetelnej dokumentacji. Stan ewidencyjny w jednym momencie informuje, ile jednostek figuruje w danym zakresie. Nie odpowiada sam przez się na pytanie o wcześniejsze przepływy. Dwa katalogi mogą mieć identyczny stan końcowy, ale różnić się historią przyjęć i przekazań. Podobnie identyczna liczba przesuniętych kart nie gwarantuje identycznego stanu końcowego, jeśli stan początkowy lub zakres ewidencji są inne. Rzetelny opis odnosi zarówno stan, jak i zmiany do jasno oznaczonego zbioru.

GS1 Global Traceability Standard przedstawia ogólne pojęcia zdarzeń istotnych dla identyfikowalności i elementów danych opisujących te zdarzenia. W omówieniu EPCIS można znaleźć podział na informacje o obiekcie, miejscu, czasie i kontekście zdarzenia. Są to przykłady z rzeczywistej metodologii dokumentacyjnej, ale niniejsze ćwiczenie nie wdraża GS1 ani nie wykorzystuje rzeczywistych identyfikatorów. Nasze lokalne kody T, M, U, R oraz numery kart są arbitralnymi nazwami służącymi wyłącznie do nauki rozumowania. Nie są kluczami GS1 i nie mają znaczenia prawnego.

W fikcyjnej wystawie kartoniki przechowywane są w dwóch szafkach A i B. Niezależne miejsce E oznacza dowolne miejsce spoza obu szafek, nie jest to lokalizacja medyczna. W umownym rejestrze na początku jest 20 kartoników w A i 10 w B. Ruch T oznacza przekazanie wewnętrzne A→B albo B→A; zapis M oznacza wejście z E do jednej z szafek; U oznacza wyjście z jednej szafki do E. R służy wyłącznie do korekty wcześniejszego źródłowo opisanego wiersza, zgodnie z osobno podaną umową zadania. To nie jest rzeczywisty proces magazynowy.

Stan obu szafek razem zmienia się tylko przy wejściu z zewnątrz lub wyjściu poza zakres A+B. Ruch wewnętrzny może zmienić stany pojedynczych szafek, lecz nie ich sumę. Jeśli w rejestrze pojawiają się dwa wiersze z tym samym identyfikatorem zdarzenia, nie oznacza to automatycznie dwóch ruchów. W modelu istnieje jedna potwierdzona reguła kopii: wiersz opatrzony oznaczeniem „kopia” i tym samym identyfikatorem przedstawia ponowny zapis tego samego zdarzenia, nie dodatkowy ruch. Kiedy dwa wpisy mają różne identyfikatory, ale brak dodatkowej informacji, nie możemy uznać ich za kopie tylko na podstawie podobnej treści. Do oceny rozwiązań stosujemy wyłącznie podane reguły.

Odróżniamy też chwilę zdarzenia od chwili pojawienia się informacji w papierowym raporcie. W modelu są to wyłącznie numery kolejności z1,z2,z3 oraz r1,r2,r3, nie daty ani godziny. Raport przygotowany przy r3 może jeszcze nie zawierać informacji o zdarzeniu, które zaszło przy z2, lecz zostało odnotowane dopiero w r4. Wynik obliczony na podstawie dostępnych wierszy należy nazwać stanem odtworzonym z określonej wersji, a nie zawsze pełnym stanem historycznym. To rozróżnienie nie jest wnioskiem o przyczynach opóźnienia.

## Rozwiązany przykład W

Dane przykładowe:

| Identyfikator | Symbol | Kierunek | Kartoniki | Wersja |
|---|---|---|---:|---|
| Q1 | T | A→B | 6 | v1 |
| Q2 | M | E→A | 4 | v1 |
| Q3 | U | B→E | 3 | v1 |
| Q2 | M, kopia | E→A | 4 | v1 |

Stan początkowy A=20, B=10, razem 30. Po Q1 A=14, B=16, suma pozostaje 30. Po Q2 A=18, B=16, suma 34. Po Q3 A=18, B=13, suma 31. Ostatni wiersz jest udokumentowaną kopią Q2, więc nie zmienia stanu. Gdyby go potraktowano jako drugi ruch, otrzymano by błędne A=22, B=13 i sumę 35. Zgodnie z umową poprawny stan końcowy 31 wynika również z kontroli zbiorczej: 30+4−3=31. Sześć kartoników przechodziło wewnątrz zakresu, więc nie wpływa na ten bilans. Liczba zdarzeń jest trzy, liczba wierszy cztery, liczba kartoników zmieniających szafki lub zakres wynika z odpowiednich ilości i jest jeszcze inną wielkością. Nie oznacza liczby niepowtarzających się egzemplarzy.

```mermaid
flowchart LR
 E["Miejsce E"] -->|M: 4| A["📦 A"]
 A -->|T: 6| B["📦 B"]
 B -->|U: 3| E
 A --> S["Stan A+B"]
 B --> S
```

Alternatywa: najpierw A20 i B10; Q1 A→B sześć, Q2 wejście do A cztery, Q3 wyjście z B trzy; kopia Q2 bez nowej zmiany. Stany końcowe A18, B13, razem31.

## Zadania do oddania A–F

Przygotuj dla każdej stacji osobny arkusz odpowiedzi. Każda odpowiedź powinna zawierać rachunek, nazwę jednostki i uzasadnienie. Wartości są wyłącznie kartonikami fikcyjnej wystawy. Nie uzupełniaj danych rzeczywistych, nie proponuj procedur zaopatrzenia i nie podejmuj decyzji dotyczących medycznych zapasów. Jeżeli w danych brakuje informacji, zachowaj status braku.

### A. Bilans wewnętrzny i zewnętrzny

Początek: A=20, B=10. Karta A zawiera pięć następujących zapisów: A1 T A→B 5; A2 M E→B 6; A3 U A→E 3; A4 T B→A 4; A5 U B→E 2. Sporządź tabelę stanu A, B i sumy po każdym z pięciu zdarzeń. Osobno wypisz wielkość wejścia z E, wyjścia do E oraz łączną ilość ruchów wewnętrznych (suma ich ilości, nie liczba unikatowych egzemplarzy). Wykonaj niezależny rachunek kontrolny sumy końcowej. Uzasadnij, dlaczego zarówno pierwsze, jak i czwarte zdarzenie zmienia stan A oraz B, lecz nie zmienia A+B. Przygotuj opis końcowy z rozróżnieniem bilansu netto oraz ilości ruchów. Nie nazywaj ilości ruchów wewnętrznych liczbą nowych nabytych kartoników.

### B. Ten sam stan, inna historia

Karta B1: początek A=20, B=10, ruch M E→A 5, ruch U A→E 5. Karta B2: ten sam początek, T A→B 7, T B→A 7. Karta B3: ten sam początek, brak jakiegokolwiek ruchu. Dla każdej oblicz stan końcowy i sumę końcową, osobno wejścia, wyjścia i wewnętrzne ruchy. Zestaw trzy karty w tabeli. Czy sam stan końcowy pozwala rozpoznać, czy zaszło któreś zdarzenie? Wyjaśnij różnicę między powrotem do tego samego stanu a brakiem historii. Następnie wymyśl czwartą papierową historię o tym samym końcu, która obejmuje zarówno jedno wejście, jedno wyjście, jak i dwa przekazania wewnętrzne. Nie zmieniaj stanu początkowego i zachowaj podane symbole. Uzasadnij, dlaczego nie wolno utożsamiać sumy wszystkich ruchów z liczbą różnych kartoników.

### C. Podwójny wiersz a dwa zdarzenia

Początek: A=12, B=8. M1 M E→A 3, M2 T A→B 4, M1 M E→A 3 (oznaczona kopia), M3 M E→A 3 (osobny potwierdzony ruch), M4 U B→E 2. Sporządź tabelę stanów, wyraźnie oznaczając, który wiersz nie wprowadza dodatkowej zmiany. Porównaj stan końcowy z błędnym wariantem, w którym wszystkie pięć wierszy potraktowano jako ruchy. Następnie oblicz inny błędny wariant, w którym M3 połączono z M1 wyłącznie z powodu tej samej ilości i kierunku. Wypisz liczby ruchów i liczby zapisanych wierszy dla każdego wariantu. Wskaż, czym różni się oznaczenie potwierdzonej kopii od podobieństwa treści.

### D. Dwa momenty raportowania

Początek: A=15, B=5. Zdarzenie D1 T A→B 4, zaszło z1 i zostało zapisane r1. D2 M E→A 6, zaszło z2, zapisane dopiero r4. D3 U B→E 3, zaszło z3, zapisane r2. D4 T B→A 2, zaszło z4, zapisane r3. Odtwórz stan z wersji raportu dostępnej do r3, uwzględniając wyłącznie wiersze obecne w tej wersji, w kolejności z. Następnie odtwórz stan historyczny do z4 z wersji r4 zawierającej wszystkie wiersze. Zapisz oba wyniki z datownikiem umownym (r3, r4), a następnie wskaż, w której szafce występuje różnica i jaka jest jej wielkość. Czy D2 jest nowym ruchem po z4, czy wcześniejszym zdarzeniem ujawnionym później? Zredaguj krótkie zdanie, które daje się zrozumieć bez tabeli. Nie przypisuj przyczyny opóźnienia.

### E. Korekta rekordu a nowy ruch przeciwny

Początek A=14, B=6. W pierwszej wersji zapisano E1 T A→B 5; E2 M E→B 3. Wersja v2 zawiera R1 odnoszący się do E1 i stwierdzający, że poprawna ilość wcześniejszego zdarzenia wynosiła 2, nie 5; zgodnie z umową R1 zastępuje ilość E1 w odtwarzaniu aktualnej wersji, nie jest osobnym ruchem. Zapisz stan v1 oraz stan historyczny przeliczony w v2. Porównaj z odrębnym wariantem F, w którym E1=5 pozostaje prawidłowe, a po E2 następuje rzeczywiste T B→A 3. Czy oba warianty dają ten sam stan końcowy? Czy mają identyczną liczbę ruchów i historię? Wypisz ilości wewnętrznych przepływów w obu poprawnych wariantach. Nie myl wersji dokumentu z opisem nowego zdarzenia. Dodaj krótki podpis wyjaśniający, dlaczego równość stanów nie potwierdza równoważności historii.

### F. Uzgodnienie zakresów i nierozstrzygnięta luka

Początek A=18, B=12. W raporcie dostępne są F1 T A→B 6, F2 M E→A 4 oraz F3 U B→E 3. Otrzymano także osobną kartę stanu końcowego K: A=15, B=15. Oblicz stany z rejestru oraz sumę. Porównaj je z kartą K i określ różnice K minus stan odtworzony. Wskaż, czy można wyjaśnić różnicę jedynie przekazaniem wewnętrznym, zakładając poprawność obu zapisów i wspólny zakres. Nie twórz nieudokumentowanego zdarzenia korygującego. Przedstaw różnicę jako nierozstrzygniętą, a potem zapisz dwa pytania do właściciela fikcyjnego katalogu: o zakres i o kompletność rejestru. W końcowym zdaniu rozdziel dane potwierdzone, różnicę obliczoną oraz przyczynę, której nie znamy.

## Zasoby wizualne i literatura

[Autorski SVG](mapa_stanu_i_historii.svg) przedstawia rozwiązany przykład Q1–Q3 i kopię. [Pakiet H5P](../../h5p/96_1_mapa_stanu_i_historii.h5p) zawiera mapę z punktami opisowymi, cztery fazy, pojedynczy czterosekundowy GIF i dwa pytania formujące z feedbackiem. Jest to pomoc dydaktyczna, nie dodatkowy element punktowanego zadania. Pełny zamiennik bez animacji stanowi tabela Q1–Q3 i opis stanów. [Klucz prowadzącego](klucz-prowadzacego.md) jest osobnym materiałem. [Bank GIFT](../../question-bank/96_1.gift) stanowi odrębny zestaw dwunastu pytań, statycznie zweryfikowany; nie zaimportowano do Moodle.

Źródła pierwotne: [GS1 Global Traceability Standard 2.0](https://ref.gs1.org/standards/global-traceability/2.0.0/), [GS1: What is the GS1 Traceability Standard?](https://support.gs1.org/support/solutions/articles/43000734535-what-is-the-gs1-traceability-standard-), [GS1: What is Electronic Product Code Information Services?](https://support.gs1.org/support/solutions/articles/43000755325). Wykorzystano pojęcia zdarzenia, zakresu i opisu, nie rzeczywiste procedury.

Multimedia (metadane sprawdzone 27.12.2026, nie odtworzono, nie potwierdzono licencji do powielania, same odsyłacze):
1. GS1 Polska, [Rozwiązanie Traceability – dlaczego GS1 ma znaczenie?](https://www.youtube.com/watch?v=uykYQTlG4F4), 29.04.2022, PL. Pytanie: dlaczego historia jest odrębną informacją?
2. GS1 Polska, [Popraw skuteczność i przejrzystość łańcucha dostaw dzięki traceability GS1](https://www.youtube.com/watch?v=6-UInSo4seA), 08.01.2021, PL. Pytanie: czym różni się lokalizacja od zdarzenia?
3. GS1 US, Matt Andrews, [How EPCIS is Revolutionizing Supply Chains](https://www.youtube.com/watch?v=OnEM-nQlYhA), 09.10.2024, EN, USA. Pytanie: jakie metadane pozwalają odtworzyć przepływ?
4. GS1 Polska, Małgorzata Wojdecka, [Podstawy standardów GS1 – Prosto o cyfryzacji #16](https://www.youtube.com/watch?v=5dtZ8wpsHpY), 07.04.2026, PL. Pytanie: po co wspólna terminologia?

Nie potwierdzono odpowiednich filmów CZ/SK/RU/ZH/JA z wystarczającymi metadanymi. Nie dodajemy przypadkowych odsyłaczy. Grafiki są oryginalnymi papierowymi diagramami.
