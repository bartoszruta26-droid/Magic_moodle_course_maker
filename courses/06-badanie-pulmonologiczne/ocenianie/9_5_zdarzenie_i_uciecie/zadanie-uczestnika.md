# 9.5 — Pierwsze zdarzenie i zakończenie obserwacji bez zdarzenia 🗓️

**Zadanie oceniane z teorii i praktyki interpretowania informacji.** Powiązanie z lekcją 9.5 „Antybiotykoterapia w chorobach układu oddechowego” dotyczy wyłącznie ogólnego czytania opisów czasu do zdarzenia i niepełnego zakresu obserwacji. Wiedza ta jest elementem krytycznego czytania publikacji, ale ćwiczenie nie dotyczy wyników terapii, skuteczności leków, działania substancji, chorób, metod biologicznych ani zaleceń. Wszystkie dane to fikcyjne papierowe karty katalogu wystawy. Nie wykonujemy badań ani rzeczywistych obserwacji, nie interpretujemy wyników medycznych, nie tworzymy krzywych przeżycia, nie planujemy leczenia i nie wyznaczamy parametrów klinicznych.

## Cel i organizacja

Po pracy uczestnik powinien potrafić:

- określić początek, koniec znanej obserwacji oraz dokładnie zdefiniowane pierwsze zdarzenie;
- odróżnić czas, w którym zdarzenie zostało odnotowane, od czasu zakończenia obserwacji bez zdarzenia;
- zachować informację częściową w wierszu, w którym rzeczywisty moment zdarzenia pozostaje nieznany;
- odróżnić prawostronne ucięcie od braku jakiegokolwiek zapisu, przedziału wystąpienia lub zmiany definicji;
- opisać granicę możliwości porównania dwóch zbiorów o odmiennym czasie obserwacji;
- przygotować ograniczone do dostępnych podstaw podsumowanie, bez nadawania zdarzeń tam, gdzie ich nie odnotowano.

Pracuj na wydrukowanych tabelach i użyj własnego notatnika. Wszystkie „dni” są umownymi, całkowitymi indeksami kart papierowego katalogu, nie rzeczywistymi okresami dotyczącymi osób. Nie wykonuj rzeczywistych działań. Sześć stacji ma po dwa kryteria oceny, łącznie 12 punktów. Bank 12 pytań GIFT służy do odrębnego sprawdzania teorii, bez automatycznego sumowania jego wyniku z rubryką praktyczną. Nie ma podanego progu zaliczenia.

## Cztery pola dokumentacji

W statystyce zdarzeń może zaistnieć sytuacja, w której obserwowano dany obiekt przez określony czas, lecz nie odnotowano w tym czasie interesującego zdarzenia. Wówczas informacja o jego dokładnym momencie jest niedostępna, ale zachowujemy informację, że zdarzenie nie wystąpiło do końca udokumentowanego okresu. Taką sytuację w odpowiednim modelu określa się jako prawostronne ucięcie (ang. *right censoring*, cenzorowanie prawostronne). Nie oznacza ono, że zdarzenie nigdy nie nastąpiło, ani że nastąpiło w dniu ostatniego zapisu. Nie jest to automatycznie całkowity brak informacji.

Ustalmy fikcyjny katalog rysunków. Zdarzenie E stanowi pierwsze pojawienie się pieczątki „opis zakończony” na papierowej karcie w umownym rejestrze. Zdarzenie dotyczy wyłącznie stanu dokumentu, nie jakości opisu, nie osoby, nie zdrowia. Wszystkie karty rozpoczynają się bez pieczątki E, chyba że w zadaniu określono inaczej. W modelu, w którym potwierdzono brak E we wszystkich dniach do dnia C włącznie, możemy zapisać „nie było E do C; dalszy czas nieznany”. W modelu, w którym wiadomo, że pierwsze E pojawiło się w dniu D, zapisujemy „D, E zaobserwowane”. Te dwa rodzaje wierszy należy rozróżnić nawet wtedy, gdy D i C są równe liczbowo. Umowny dzień jest indeksem, a nie rzeczywistą długością obserwacji.

Jeżeli znamy tylko dwa stany: brak E w dniu 2 i obecność E w dniu 5, a status jest nieodwracalny w naszym papierowym modelu, to pierwsze E nastąpiło w przedziale po dniu 2 i do dnia 5. Nie znamy dokładnego dnia i nie mamy prawostronnego ucięcia, ponieważ wiemy, że zdarzenie wystąpiło. Jeżeli nie ma żadnej karty obserwacji, nie możemy zapisać dowolnego czasu ucięcia. Wreszcie zmiana definicji zdarzenia z „opis zakończony” na „opis rozpoczęty” tworzy inne zdarzenie. Nie łączymy czasów do tych dwóch zdarzeń bez jawnego rozróżnienia.

![Autorska mapa: początek, zdarzenie, ucięcie, zakres](../../materialy/9_5_ocena_zdarzenie_i_uciecie.svg)

[Mapa interaktywna H5P](../../h5p/9_5_ocena_zdarzenie_i_uciecie.h5p) — cztery hotspoty, cztery fazy animacji i trzy pytania z feedback. Dostępny odpowiednik tekstowy pozwala całkowicie pominąć ruchomy obraz. Nie sprawdzono renderu ani importu Moodle.

```mermaid
flowchart TD
A["Zdefiniowane E i początek"] --> B{"Co wiemy?"}
B -->|Dokładne E| C["Moment zdarzenia"]
B -->|Brak E do C| D["Prawostronne ucięcie"]
B -->|E w przedziale| F["Przedział niepewności"]
B -->|Brak zapisu| G["Nieustalone"]
```

Alternatywa: najpierw ustal definicję zdarzenia i początek. Dokładny zapis E pozwala określić moment; udokumentowany brak E do końca obserwacji oznacza ucięcie; znane wystąpienie pomiędzy zapisami oznacza przedział niepewności; brak kart pozostaje nieustalony.

## Rozwiązany przykład

Katalog F obejmuje trzy karty. F1: E w dniu 3. F2: brak E we wszystkich dniach do dnia 3 włącznie, potem koniec rejestracji. F3: brak E we wszystkich dniach do dnia 5 włącznie, potem koniec rejestracji. Wspólny start to dzień 0. 

| Karta | Ostatni znany indeks | Status | Co wynika |
|---|---:|---|---|
| F1 | 3 | pierwsze E | moment 3 |
| F2 | 3 | ucięcie | E później niż 3 lub nie nastąpi |
| F3 | 5 | ucięcie | E później niż 5 lub nie nastąpi |

Zapis F1 i F2 ma tę samą liczbę 3, ale inny status. Średnia tych trzech liczb, tj. (3+3+5)/3, opisuje wyłącznie średnią ostatnich znanych indeksów; nie jest średnim czasem do E. Nie zastępujemy nieznanych czasów zdarzenia przez czas zakończenia obserwacji. Gdy odbiorca zapyta, ile kart miało E do dnia 3, wiemy, że dokładnie jedna z trzech: F1, a F2 i F3 nie miały E do tego dnia. Gdy zapyta o dzień 5, F2 pozostaje nieustalona. Opisujemy zakres wiedzy, a nie domniemane dalsze zdarzenia.

## Stacje oceniane

### A. Ten sam dzień, różny status

Katalog A: A1 ma pierwsze E w dniu 2; A2 jest obserwowana bez E do dnia 2; A3 ma pierwsze E w dniu 6; A4 jest obserwowana bez E do dnia 6. Każdy zapis obejmuje dzień końcowy, po nim obserwację zakończono.

Zbuduj tabelę z osobnymi kolumnami „indeks ostatniej informacji” i „rodzaj informacji”. Podaj dwie pary kart, które mają ten sam indeks, ale różny status. Rozstrzygnij, co wiemy o występowaniu E do dnia 2, a co do dnia 6. Wpisz „nieustalone” tam, gdzie brak dalszego zapisu. Zakończ krótkim komentarzem, dlaczego proste przepisanie czterech liczb bez statusu traci istotną informację.

### B. Czas obserwacji a czas do E

Katalog B: B1 ma E w dniu 1, B2 w dniu 3, B3 bez E do dnia 4, B4 bez E do dnia 6. Redaktor obliczył średnią (1+3+4+6)/4 i nazwał ją „czasem do E w całej kolekcji”.

Oblicz wartość rachunku redaktora i nazwij poprawnie zakres tej średniej. Oblicz średnią obserwowanych dokładnych czasów E, wyłącznie dla B1 oraz B2. Wyjaśnij, dlaczego ta druga średnia również nie reprezentuje wszystkich kart. Zbuduj dwa hipotetyczne kompletne katalogi zgodne z zadaniem, o odmiennych dalszych momentach E dla B3 oraz B4. Porównaj ich średnie czasów do E, zaznaczając, że to kontrprzykłady, nie ustalone czasy.

### C. Brak zapisu i przedział

C1: brak E do dnia 2, E obecne w dniu 5, bez zapisów pośrednich. C2: brak E do dnia 5 i koniec obserwacji. C3: brak jakiejkolwiek karty obserwacyjnej. C4: E pierwszy raz udokumentowane dokładnie w dniu 5 z pełną historią braku E wcześniej. E w modelu jest nieodwracalne.

Dla każdej karty określ rodzaj dostępnej informacji i wskaż, czy moment E jest znany dokładnie, ograniczony przedziałem, ucięty prawostronnie, czy całkowicie nieustalony. Następnie dla C1 wypisz wszystkie dopuszczalne pierwsze indeksy E. Wskaż, czym różni się dzień pierwszego wykrycia zapisu od dnia zdarzenia, kiedy brakuje informacji pośredniej. Przygotuj osobne notatki dla C2 i C3; nie utożsamiaj ich.

### D. Nierówny czas obserwacji

Dwa fikcyjne katalogi D i W mają po cztery karty. D: E w dniach 2 i 3, dwie karty bez E do dnia 6. W: E w dniach 2 i 3, dwie karty bez E do dnia 3. Wszystkie rozpoczynają się w dniu 0, definicja E jest wspólna.

Ustal, ile zdarzeń E na pewno wystąpiło do dnia 3 w każdym katalogu. Zrób to samo dla dnia 6, rozdzielając liczbę potwierdzoną i liczbę kart o nieustalonym statusie. Następnie wskaż, dlaczego wspólna liczba odnotowanych E nie dowodzi jednakowej pełnej historii. Zbuduj jeden dopuszczalny dalszy przebieg W i pokaż, jak zmienia podsumowanie dla dnia 6. Nie twórz estymatora statystycznego ani krzywej; jest to prosta demonstracja zakresu wiedzy o czterech kartach.

### E. Inne zdarzenie

Katalog P opisuje pierwszą pieczątkę „opis zakończony” w dniu 4. Katalog Q opisuje pierwszą pieczątkę „opis rozpoczęty” w dniu 4. Katalog R nie miał pieczątki „opis zakończony” do dnia 4. W tabeli zbiorczej wpisano wyłącznie liczby 4,4,4 i nagłówek „czasy do zdarzenia”. 

Skoryguj tabelę, zachowując definicję zdarzenia i status. Określ, które wpisy dotyczą porównywalnego zdarzenia E i które mają ten sam indeks, lecz inną interpretację. Wyjaśnij, czy należy z tego wnioskować, że pierwszy moment rozpoczęcia w P lub R był w dniu 4. Przygotuj własny kontrprzykład dwóch zgodnych historii z odmiennymi momentami rozpoczęcia, zachowując podane fakty. Nie zakładaj tożsamości początku rejestracji i rozpoczęcia opisu.

### F. Odbiorca skrótu

Raport S mówi: „Pięć kart, E odnotowano na trzech, dwie pozostałe bez E”. Pełna tabela zawiera S1 E w dniu 1, S2 E w dniu 5, S3 E w dniu 6, S4 ucięta w dniu 2, S5 ucięta w dniu 6. Ustal, do którego dnia znamy status każdej karty. Dla dnia 3 odróżnij liczbę potwierdzonych E, liczbę potwierdzonych kart bez E i liczbę nieustaloną. Zrób to dla dnia 6. Napisz trzyzdaniową notatkę, która oddziela liczbę odnotowanych zdarzeń od statusu na wspólnym dniu, a koniec obserwacji od założenia „nigdy”. Wyjaśnij, co należy dopisać do nagłówka skrótu.

## Źródła i materiały uzupełniające

- NIST, [Engineering Statistics Handbook: Censoring](https://itl.nist.gov/div898/handbook/apr/section1/apr131.htm), USA, EN; ogólne rozróżnienie danych o zdarzeniach i ucięciu, nie metody medyczne.
- [CPSC 330 Lecture 18: survival analysis](https://www.youtube.com/watch?v=9EnlN-yFtIg), Mike Gelbart, University of British Columbia, 30.11.2020, Kanada, EN, fragment 12:47 pojęciowo o ucięciu.
- [Why do we need special methods for time-to-event data?](https://www.youtube.com/watch?v=0GhVFSHH4qg), DataCamp, 16.03.2020, EN, region platformy niepotwierdzony; opis zawiera przykład oczekiwania na taksówkę.
- [Tree-based imputations in the presence of right-censored data](https://www.youtube.com/watch?v=hra3AB5oX8g), NITheCS i Stellenbosch University, James Grove, Republika Południowej Afryki, EN, 13.03.2026, jedynie ogólny kontekst częściowej informacji.

Metadane sprawdzono 27.12.2026. Nagrania nie zostały odtworzone, nie ustalono praw do kopiowania ani dostępności regionalnej. Nie stosujemy metod obliczeniowych pokazanych w materiałach, nie wykorzystujemy realnych danych. Grafika i animacja w pakiecie autorskie.
