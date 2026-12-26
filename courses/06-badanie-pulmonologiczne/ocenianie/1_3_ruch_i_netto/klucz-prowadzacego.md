# 1.3 — Klucz prowadzącego: ruch w obu kierunkach i zmiana netto

## Zakres oceniania

Wszystkie liczby odnoszą się do abstrakcyjnych znaczników na papierowych kartkach. Nie są danymi fizjologicznymi, wartościami referencyjnymi ani wskaźnikami diagnostycznymi. Nie ma potrzeby przeprowadzania rzeczywistych doświadczeń z ciałem, substancjami, aparatami medycznymi ani gazami. Prowadzący ocenia wyjaśnienie zależności w danym modelu, a nie rzeczywiste funkcjonowanie organizmu. Właściwe rozwiązanie zachowuje granice modelu i odróżnia obserwowany stan od historii zdarzeń.

Uczestnik może wykonać zadanie bez animacji, każdą kartę przeliczyć samodzielnie lub odtworzyć podaną historię prostymi kreskami na papierze. Nie premiujemy szybkości ani użycia określonej aplikacji. Jeśli odpowiedź została sformułowana inaczej niż w kluczu, należy sprawdzić, czy zachowuje poprawną orientację znaku i granicę układu. Uczestnik ma prawo użyć własnej legendy pod warunkiem, że poda jej znaczenie. Przy pomyłce najpierw ustal, czy dotyczy rachunku, identyfikacji kierunku, rodzaju wielkości czy założenia fizycznego, którego w modelu nie podano.

## ✅ Rozwiązanie 1. Bilans zamknięty

| Karta | Koniec A | Koniec B | Suma start/koniec | Wszystkie przejścia | Netto A→B |
|---|---:|---:|---|---:|---:|
| A1 | 9 | 11 | 20/20 | 7 | 3 |
| A2 | 10 | 10 | 20/20 | 8 | 0 |
| A3 | 11 | 9 | 20/20 | 5 | −3 |
| A4 | 10 | 10 | 20/20 | 0 | 0 |

Każdy wiersz zachowuje sumę 20, ponieważ model wyraźnie określono jako zamknięty. Przejście z A do B zdejmuje jeden znacznik z A i kładzie go na B. Przejście w przeciwnym kierunku ma skutek odwrotny. Gdy policzymy obie kartki razem, te zmiany się znoszą. Nie znaczy to, że każdy stan osobno pozostaje taki sam. W A1 kartka A traci netto trzy znaczniki, kartka B zyskuje trzy. W A3 występuje przewaga ruchu w stronę A, więc netto A→B ma wartość ujemną.

A2 i A4 kończą się stanem 10/10. W A2 odnotowano osiem przejść, po cztery w każdym kierunku, natomiast w A4 żadnego. Identyczny stan i identyczny wynik netto nie dowodzą identycznej historii. W A2 można stwierdzić ruch w obu kierunkach, ponieważ podano go w rejestrze. W A4 można stwierdzić brak zdarzeń tego modelu, ponieważ rejestr jawnie podaje zera. Nie należy rozciągać tego wniosku na ruch mikroskopowy w rzeczywistym układzie fizycznym. Modele papierowe nie obejmują tego poziomu opisu.

Przy błędzie znaku poproś o zapisanie strzałki A→B i pionowej kreski na A odpowiadającej utracie kartonika. Zapis po stronie B powinien być przeciwny. Jeżeli uczestnik dodaje obydwie liczby i nazywa wynik „netto”, niech porówna A2 i A4, ponieważ tam różnica jest widoczna bez dodatkowych obliczeń.

## ✅ Rozwiązanie 2. Ta sama wartość netto

| Karta | Netto A→B | Wszystkie przejścia | Koniec A/B |
|---|---:|---:|---|
| B1 | 3 | 5 | 11/9 |
| B2 | 3 | 13 | 11/9 |
| B3 | 3 | 3 | 11/9 |
| B4 | 0 | 10 | 14/6 |

B1, B2 i B3 kończą się tym samym stanem 11/9, ale z różną liczbą przejść. W B1 i B2 występują obydwa kierunki, w B3 tylko przejścia A→B. Wnioskowanie ze stanu końcowego o obecności obydwu kierunków jest więc nieuzasadnione. B4 ma więcej zdarzeń niż B1, jednak mniejszy wynik netto. Konkretny mechanizm tego wynika z różnicy dwóch liczb: pięć przejść w każdym kierunku daje różnicę zero. Nie jest to dowód, że nie zaszły żadne zdarzenia.

Gdyby jakiś znacznik pojawił się po stronie B, potem wrócił do A, a następnie ponownie przeszedł do B, rejestr zawierałby trzy zdarzenia dotyczące jednego obiektu. Nie wiadomo, czy to wystąpiło w przedstawionych wierszach. Brak identyfikatorów znaczników uniemożliwia ustalenie liczby różnych obiektów. Odpowiedni dopisek: „Każde zdarzenie powinno w tym modelu mieć identyfikator obiektu, kolejność i kierunek”. Z takim rejestrem można zliczać osobno wiersze zdarzeń oraz unikalne identyfikatory. To fikcyjny model archiwum, a nie propozycja śledzenia rzeczywistych cząsteczek albo osób.

Jeśli uczestnik uważa, że trzynaście przejść wymaga trzynastu różnych obiektów, pokaż jeden kartonik przesuwany tam i z powrotem. W dzienniku kolejne zdarzenia mogą otrzymać numery 1, 2, 3 przy zachowaniu tego samego identyfikatora obiektu. Następnie zapytaj, ile jest kartek i ile zdarzeń. Pozwala to odróżnić dwa poziomy liczenia bez formalnych wzorów.

## ✅ Rozwiązanie 3. Granica układu

| Karta | Koniec A | Koniec B | Suma | Netto A→B | Zmiana A+B |
|---|---:|---:|---:|---:|---:|
| C1 | 8 | 12 | 20 | 2 | 0 |
| C2 | 12 | 12 | 24 | 2 | +4 |
| C3 | 8 | 8 | 16 | 2 | −4 |
| C4 | 12 | 8 | 20 | 2 | 0 |

We wszystkich czterech kartach różnica wewnętrznych przejść wynosi 3−1=2. W C2 dodano cztery znaczniki spoza granicy do A; w C3 usunięto cztery z B poza granicę. W C4 wystąpiło jedno i drugie. Dlatego C1 i C4 zachowują łączny stan dwudziestu znaczników, ale C4 jest układem otwartym w przyjętym przedziale. Twierdzenie „suma przetrwała, więc nic nie przeszło przez granicę” nie jest uzasadnione. Zachowanie stanu może być wynikiem zrównoważonych zdarzeń zewnętrznych. Stan końcowy A/B w C4 różni się od C1, bowiem dodanie do A i usunięcie z B nie są tym samym co wewnętrzny transfer.

Bilans słowny dla C2: „Z początkowych 20 znaczników 3 przeszły A→B, 1 wrócił B→A; zdarzenia wewnętrzne nie zmieniają łącznej sumy. Z zewnętrznego pudełka dodano cztery znaczniki do A, bez usuwania z B. Suma wzrosła do 24”. Bilans ten jest zamknięty tylko względem zdefiniowanych operacji. Jeżeli uczestnik przypisał wejście i wyjście do procesów rzeczywistego oddychania, poproś, aby usunął to dopowiedzenie. Zadanie nie określa odpowiednika fizjologicznego pudełka zewnętrznego.

Rozróżnienie między zmianą netto A→B a zmianą sumy A+B jest najważniejszą kompetencją tej stacji. Pierwsza opisuje relację dwóch części układu. Druga opisuje zmianę wielkości zbioru obejmującego obydwie części. Obie mogą przyjmować inne wartości, mimo że dotyczą tych samych papierowych obiektów w tym samym przebiegu.

## ✅ Rozwiązanie 4. Umowny wskaźnik W

| Karta | Obliczenie w modelu | W |
|---|---|---:|
| D1 | 2 razy 6 podzielone przez 3 | 4 |
| D2 | 4 razy 6 podzielone przez 3 | 8 |
| D3 | 2 razy 12 podzielone przez 3 | 8 |
| D4 | 2 razy 6 podzielone przez 6 | 2 |
| D5 | 4 razy 6 podzielone przez 6 | 4 |

Porównania ze wspólną kartą D1 pozwalają zmieniać jedną cechę naraz w umownej definicji. D2 różni się od D1 podwojonym A, dlatego W jest podwojone. D3 różni się podwojonym G i ma ten sam wynik co D2. D4 różni się podwojonym L; W spada o połowę. W D5 zwiększono A i L względem D1 równocześnie, więc ich wpływ na W znosi się według podanej definicji. D1 i D5 dają identyczne W, ale A i L mają różne wartości. D2 i D3 dają identyczne W mimo różnych A oraz G. Nie da się na tej podstawie wywnioskować jednego konkretnego zestawu parametrów z samej wartości W.

Należy wyjaśnić, że W to wyłącznie wskaźnik zdefiniowany dla prostego zadania, bez fizycznych jednostek i parametrów rzeczywistego układu. Pominięto m.in. właściwości transportowanej substancji, zmiany warunków w czasie, geometrię przestrzenną bariery, rzeczywiste ciśnienia parcjalne, właściwości tkanek i współdziałanie węzłów transportu. Trzy takie ograniczenia wystarczą. Nie należy podawać rzeczywistych wartości fizjologicznych ani wyprowadzać z W progu postępowania. Model jest ilustracją tego, że relacja algebraiczna może łączyć kilka zmiennych i prowadzić do tego samego wyniku przez odmienne zestawy.

Jeśli uczestnik uznaje identyczne W za dowód identyczności obiektu, poproś o porównanie trzech kolumn D1 i D5 osobno. Wspólna funkcja wyniku może utracić informację, która znajduje się w jej argumentach. Zdolność do rozpoznania tej utraty informacji jest ważniejsza niż zapamiętanie wzoru W, który jest całkowicie umowny.

## ✅ Rozwiązanie 5. Czas obserwacji

| Karta | Suma przejść | Netto | Średnia liczba wszystkich przejść/T | Netto/T |
|---|---:|---:|---:|---:|
| E1 | 6 | 2 | 3 | 1 |
| E2 | 6 | 2 | 1,5 | 0,5 |
| E3 | 12 | 2 | 6 | 1 |
| E4 | 12 | 2 | 3 | 0,5 |

Wszyscy kończą stanem A=8 i B=12. E1 i E2 mają identyczne liczby przejść i netto, jednak różną długość przedziału, więc wskaźniki odniesione do czasu są różne. To samo dotyczy E3 i E4. E1 i E4 mają tę samą średnią liczbę wszystkich przejść na T, ale różne netto/T. Porównanie pojedynczej średniej nie wystarcza do ustalenia całej historii. Wszechstronny opis podaje zarówno jednostkę, zakres czasowy, jak i licznik. Są to umowne jednostki T, nie sekundy ani minuty fizjologiczne.

Dwie możliwe historie E2: w pierwszej połowie 2 przejścia A→B i 1 B→A, w drugiej tyle samo. Inna dopuszczalna historia: w pierwszej połowie wszystkie 4 przejścia A→B i 2 B→A, w drugiej nie występują przejścia. Obie dają tę samą całkowitą liczbę 6 i netto 2. Nie potwierdzono żadnej z nich; to kontrprzykłady pokazujące niedookreślenie historii przez sumę. Uczestnik może podać inne pary z prawidłowymi sumami i wykonalnym bilansem kartek.

## ✅ Rozwiązanie 6. Raport

| Karta | Koniec A/B | Suma A+B | Wszystkie wewnętrzne przejścia | Netto A→B |
|---|---|---:|---:|---:|
| F1 | 8/12 | 20 | 7 | 1 |
| F2 | 8/12 | 20 | 13 | 1 |
| F3 | 10/10 | 20 | 7 | 1 |
| F4 | 9/11 | 20 | 0 | 0 |

F1, F2 i F3 mają tę samą wewnętrzną zmianę netto. F2 ma więcej wewnętrznych zdarzeń niż F1. F3 wykazuje wymianę z pudełkiem C, więc charakter granicy jest odmienny pomimo równej sumy A+B. F4 nie ma zdarzeń. Nie należy utożsamiać sumy stanów F3 i F1 z tym samym rozkładem na A i B: F3 kończy 10/10, F1 kończy 8/12. Równoważące się dopływ i odpływ względem układu A+B mają inne skutki dla poszczególnych części.

Wzorcowy raport: „W modelu A+B wszystkie cztery karty kończą z łącznym stanem dwudziestu znaczników. W F1 i F3 odnotowano siedem przejść wewnętrznych i netto jeden A→B, ale F3 dodatkowo zawiera dwa wejścia C→A oraz dwa wyjścia B→C. F2 ma tę samą zmianę netto i trzynaście przejść, F4 nie ma przejść. Nie opisano położenia fizycznego znaczników między zdarzeniami ani rzeczywistych procesów dyfuzji”. Raport ma przedstawiać fakty i granice, nie ocenę funkcji organizmu.

## 📐 Rubryka, maksymalnie 12 pkt

| Stacja | 2 pkt | 1 pkt | 0 pkt |
|---|---|---|---|
| 1 | poprawne bilanse, rozróżnia A2/A4 | pojedynczy błąd przy właściwej logice | myli sumę i netto |
| 2 | poprawne wszystkie liczby i kontrprzykład | jeden brak wyjaśnienia | uznaje końcowy stan za pełną historię |
| 3 | poprawne bilanse i rozróżnienie granic | jeden błąd, właściwy sens | równość sumy uznaje za dowód zamknięcia |
| 4 | obliczenia oraz ograniczenia modelu | błąd rachunku lub niepełne ograniczenia | stosuje W jako parametr rzeczywisty |
| 5 | poprawne wskaźniki i dwie różne historie | jeden niepełny wniosek | średnią uważa za pełną historię |
| 6 | poprawne stany, netto i zakres | poprawny rdzeń z jednym błędem | dopisuje zdarzenia bez podstawy |

Po pierwszym rozwiązaniu uczestnik może oddać drugi arkusz z udokumentowaną poprawką. Punktacja nie potwierdza kompetencji klinicznych ani kwalifikacji zawodowych. Quiz GIFT jest osobnym utrwaleniem, nie zastępuje indywidualnego uzasadnienia.

## 🌍 Źródła i multimedia

- [OpenStax Anatomy and Physiology 2e, §22.4 Gas Exchange](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange), Rice University, źródło rozróżnienia wentylacji, perfuzji oraz wymiany gazowej.
- [OpenStax Biology, §39.2 Gas Exchange across Respiratory Surfaces](https://openstax.org/books/biology/pages/39-2-gas-exchange-across-respiratory-surfaces), źródło koncepcji powierzchni i dyfuzji. Nie kopiowano ilustracji; papierowe modele oraz przykłady są oryginalne.

Publiczne multimedia do analizy pojęć fizycznych:

1. [Diffusion | Membranes and transport | Biology](https://www.youtube.com/watch?v=a_Y9wBQ610o), Khan Academy, USA, 30.07.2015, opis angielski. Pytanie: jak odróżnić ruch cząsteczki od zmiany całego zbioru?
2. [Equimolar counter diffusion](https://www.youtube.com/watch?v=0HhQhj6HvSk), PLE at Lund University, Szwecja, 18.10.2017, opis angielski. Pytanie: dlaczego umowny znak zależy od konwencji kierunku?
3. [Diffusion](https://www.youtube.com/watch?v=1Rqvks-8s7Q), Ude@ Virtual Education, University of Antioquia, Kolumbia, 29.04.2020; opis angielski, język audio niezweryfikowany. Pytanie: dlaczego model transportu w elektronice i model dyfuzji gazów mają różne zastosowania mimo wspólnego pojęcia?

Sprawdzono publiczne metadane 26.12.2026. Pełnego odtwarzania, napisów, dostępu regionalnego i licencji ponownego użycia nie potwierdzono. Odsyłacze służą wyłącznie do obejrzenia u źródła; bez kopiowania nagrań, muzyki, transkryptów lub ilustracji. Prowadzący może pozostać przy kompletnych materiałach papierowych.

## 🎬 H5P

[Pakiet czterech pól bilansu](../../h5p/1_3_ocena_ruch_i_netto.h5p) przewiduje mapę czterech punktów, cztery stopniowo odsłaniane plansze, oryginalny animowany diagram bez dźwięku i trzy pytania z indywidualnym feedbackiem. Pełna alternatywa tekstowa jest w zadaniu. Pakiet deklaruje biblioteki zgodnego lokalnego wzorca; nie testowano importu, renderowania ani obsługi klawiaturą w konkretnym Moodle.
