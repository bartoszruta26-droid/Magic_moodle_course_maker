# 3.1 🔑 Klucz i rubryka: cel i zakres widocznej karty

Klucz do [praktyki formującej](3_1_praktyka_cel_i_zakres_karty.md), nie jest ocenianiem Moodle ani poradą prawną. Wszystkie karty odnoszą się do przedmiotów papierowych. W ramach umowy nie ma danych osób, wymagań rzeczywistych placówek ani decyzji klinicznych. Oceniaj związek informacji z określonym celem, a nie samą liczbę pól.

## A. Macierz celu

| rola | konieczne informacje | przykład zbędnego pola |
|---|---|---|
| B | liczba figur według ich rodzaju, agregaty wystarczą | kolor okładki |
| C | numer zestawu i półki | rodzaj figury |
| D | sumaryczna liczba potwierdzonych kontroli | numer półki |

Rola B przygotowuje zestawienie typów, nie przydziela figur do poszczególnych zestawów, więc można przedstawić agregaty liczby według rodzaju. Nie ma podstawy do dopisywania numerów zestawów tylko dlatego, że istnieją w źródle. Rola C łączy zestaw z półką i nie musi znać rodzaju figury. Rola D dokonuje liczenia potwierdzonych kontroli; może otrzymać wynik liczbowy zamiast listy kart. W modelu D nie potrzebuje szczegółowych opisów pojedynczej kontroli.

Dzień wersji byłby potrzebny w nowym zadaniu „porównaj informacje według wskazanego dnia rewizji”. To nowe pytanie o historię dokumentu. Z faktu, że wersja bywa przydatna, nie wynika, iż zawsze musi zostać pokazana każdej roli. Podaj precyzyjnie, jaki dodatkowy cel uzasadnia jej pojawienie się.

## B. Agregaty

| widok R | wartość |
|---|---|
| wszystkie zestawy | 6 |
| status T | 3 |

| widok S | potwierdzone T |
|---|---:|
| X | 2 |
| Y | 1 |

X: Q1 i Q4 mają status T, Q3 N. Y: Q2 T, Q5 B, Q6 N. R nie potrzebuje podziału według typu; S potrzebuje rozróżnienia rodzajów, ale wystarczy liczebność dla każdego z nich, nie indywidualne identyfikatory. W raporcie rozszerzonym o kompletność informacji pojawią się T 3, N 2, B 1. Przy rodzaju X nie ma B, przy Y jest jeden brak informacji. Tego nie należy włączać do N. Obie kolumny T i N wyrażają rozstrzygnięte statusy umowne, natomiast B wskazuje brak rozstrzygnięcia. Przy szerszym celu warto też określić, że wszystkie sześć zestawów zostało uwzględnionych w mianowniku. Jeżeli pytanie dotyczy tylko rozstrzygniętych kart, liczba ta wynosi pięć, nie sześć. Nie zamieniaj tych mianowników bez wyjaśnienia.

## C. Wystarczalność i nadmiar

| widok | czy wystarcza | czy ma nadmiar |
|---|---|---|
| W1 | tak | tak, trzy pola dodatkowe |
| W2 | tak | nie |
| W3 | nie | nie |
| W4 | nie | tak, liczba stron |

W2 jest właściwym widokiem, ponieważ zawiera obie potrzebne informacje: folder i numer arkusza. W3 nie pozwala rozróżnić poszczególnych arkuszy wewnątrz folderu. W4 nie podaje folderu, a liczba stron nie jest w podanym zadaniu istotna. W1 pokazuje za dużo; to osobny problem od niewystarczalności. Po zmianie celu, gdy trzeba rozróżniać też wersje, W2 rozszerzamy o oznaczenie wersji. Nadal nie potrzeba liczby stron lub opisu papieru, jeśli zadanie nie zostało inaczej sformułowane. To przykład sytuacji, w której odpowiednio zwiększony zakres informacji jest potrzebny, a nie naruszeniem zasady minimalizacji w obrębie hipotetycznej definicji zadania. Nie jest to podstawa prawna rzeczywistego przetwarzania.

## D. Czas i zmiana zakresu celu

| etap | widok A | widok B |
|---|---|---|
| D1 | zestaw i sala | agregat liczby statusów T |
| D2 | zestaw i sala | agregat T oraz liczby kartek według rodzaju i sali |

W D2 B nadal sporządza poprzednie podsumowanie i dodatkowo raport przekrojowy. Jeżeli cel nowego raportu można osiągnąć przez zagregowaną tabelę liczebności sal i rodzajów papieru, nie wymaga on indywidualnych identyfikatorów zestawów. Samo nazwanie A i B nie mówi niczego o prawnym zakresie ich uprawnień. Przykładowy wpis do fikcyjnego protokołu: „Od D2 do zadania B dodano podsumowanie kartek według rodzaju i sali. Wprowadzono drugi agregat, bez identyfikatorów zestawów. Zadanie A pozostaje bez zmian”. Nie należy ukrywać historii D1, ponieważ pozwala rozróżnić, czy różne widoki odpowiadały odmiennym celom. Nie twierdzimy, że nowy cel automatycznie stanowi dopuszczalny w realnym kontekście cel przetwarzania danych.

## E. Identyfikator złożony

X-1, X-2, Y-1, Y-2. Sam numer arkusza powtarza się w dwóch folderach, a znak folderu powtarza się dla dwóch arkuszy. Dopiero para pozwala jednoznacznie opisać cztery przedmioty w zadanej talii. Rodzaj papieru i sala nie są potrzebne do tego celu. Jeśli innym zadaniem jest wyłącznie określenie liczby arkuszy w talii, adekwatny widok może podawać „cztery”; nie potrzeba listy złożonych identyfikatorów. Oba widoki są poprawne dla własnych pytań. Minimalizacja nie jest mechanicznym skracaniem wszystkich widoków do jednej liczby. W rzeczywistej ochronie danych identyfikatory mogą mieć konsekwencje inne niż fikcyjne nazwy przedmiotów; ćwiczenie nie potwierdza anonimowości ani właściwości technicznych pseudonimizacji.

## F. Przykładowy model

Trzy zestawy:

| numer | półka | rodzaj | liczba | status |
|---|---|---|---:|---|
| P1 | A | K | 3 | T |
| P2 | B | L | 5 | N |
| P3 | A | L | 2 | T |

R1 ma wskazać półkę każdego zestawu, więc widok to P1-A, P2-B, P3-A. R2 ma poznać łączne zapotrzebowanie na rodzaj papieru; widok K=3, L=7, nie potrzeba oznaczenia półki. R3 ma policzyć kompletne zestawy; widok T=2. W każdym przypadku sprawdzamy, czy odbiorca może wykonać zadanie bez pozostałych pól. Partner może wskazać, że R1 bez numeru zestawu nie potrafi przypisać konkretnej półki. Jeżeli przez pomyłkę pokazano także status T/N, pole jest dodatkowe i nie ma w tym celu uzasadnienia. Poprawiona karta R1 zawiera więc dwa pola; to niekoniecznie najmniejsza liczba pól wśród trzech widoków, ale najmniejsza wystarczająca dla jej zadania. Inna konstrukcja jest poprawna, jeżeli spełnia warunki i wszystkie widoki zostały sprawdzone. Nie przypisujemy tych ról prawdziwym osobom ani nie sprawdzamy faktycznego systemu.

## Rubryka samooceny (12 punktów, nieoceniane)

| Zadanie | 1 punkt za | 1 punkt za |
|---|---|---|
| A | trzy właściwe zakresy | uzasadniony nowy cel wersji |
| B | dwa poprawne agregaty | zachowanie statusu B |
| C | tabela wystarczalności i nadmiaru | właściwa rewizja W2 |
| D | dwa etapy widoków | cel dodatkowy bez nadmiaru |
| E | cztery identyfikatory złożone | odrębny cel agregatu |
| F | trzy własne widoki | kontrola wystarczalności i nadmiaru |

Wskaż jeden własny błąd do przepracowania na nowej kartce. Wynik nie dowodzi prawnej zgodności, bezpieczeństwa rzeczywistego systemu ani kwalifikacji klinicznych. Źródła: [EROD wytyczne 4/2019](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_201904_dataprotection_by_design_and_by_default_v2.0_en.pdf), [EROD PL przewodnik](https://www.edpb.europa.eu/sme/learn-the-basics/data-protection-basics_pl), [EDPS film 2024](https://www.youtube.com/watch?v=6gteQEZ-IZY) EN, [EDPS wykład 2017](https://www.youtube.com/watch?v=elzi_-rtd6I) EN, [DfE 2025](https://www.youtube.com/watch?v=2v6o6ArBi3s) EN, [UODO konferencje](https://sdt.uodo.gov.pl/pl/531/3654) PL. Metadane publiczne, bez odtwarzania i kopiowania, brak potwierdzonej licencji nagrań.
