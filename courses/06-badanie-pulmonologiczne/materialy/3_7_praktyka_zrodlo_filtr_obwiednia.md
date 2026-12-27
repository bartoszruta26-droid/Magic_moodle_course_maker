# 3.7. Górne drogi oddechowe — ćwiczenie formujące: źródło, filtr i obwiednia

**Nauka samodzielna, nieoceniana.** Wszystkie dane to sztuczne wektory kart papierowych, nie nagrania ludzkiego głosu, badania, dane medyczne ani techniczne parametry urządzeń. Nie wykonujemy żadnych prób oddechowych, głosowych, odsłuchowych ani klinicznych. Nie tworzymy dźwięku, melodii, nut, MIDI ani pliku audio. Nie rozpoznajemy stanu zdrowia z wykresów. Materiał tylko edukacyjnie przedstawia rozróżnienie między źródłem a modyfikacją jego składowych, związane z ogólną akustyką mowy.

## 🎯 Cel ucznia

Potrafisz odczytać z karty zestaw pozycji składowych i odrębne współczynniki modelowego filtra. Umiesz wyjaśnić, że zmiana względnej wysokości słupków nie oznacza automatycznie przesunięcia ich położenia. Rozróżniasz zmianę źródła od zmiany sposobu przekształcenia, a z samego efektu nie wyprowadzasz jednoznacznego wyjaśnienia. Umiesz wskazać, kiedy składowa wyniku równa zero nie identyfikuje osobno źródła i filtra. Nie interpretujesz tych wielkości jako parametrów głosu ani wskaźników jakiegokolwiek stanu zdrowia. 

## 📖 Pojęcia

W ramach uproszczonego modelu akustycznego źródło–filtr opisuje się głos jako wynik źródła i dalszego kształtowania jego widma. Materiały akustyków z University of New South Wales (UNSW) przedstawiają osobno częstotliwości składowych źródła i rezonanse, które zmieniają rozkład składowych na wyjściu. Przybliżenie jest użyteczne pojęciowo, ale nie opisuje wszystkich cech rzeczywistej mowy; istnieją także interakcje źródła i filtra. Nie uczymy stosowania tej idei w ocenie realnego głosu, nie podajemy wartości częstotliwości czy amplitud właściwych dla ludzi. Nie przypisujemy etykiet samogłosek do syntetycznych tablic ani nie odtwarzamy żadnego widma czy nagrania ze źródeł.

Poniższy model jest własnym, abstrakcyjnym przykładem matematycznym. Karta wejścia S ma cztery oznaczone pozycje a,b,c,d, na każdej znajduje się umowna liczba żetonów. Karta G ma współczynniki, które mnożą liczbę żetonów wyłącznie w odpowiadającej pozycji. Wyjście Y ma wartości Y_i = S_i × G_i. Położenie a,b,c,d pozostaje bez zmian. Najwyższy słupek oznacza tylko największą liczbę w tym fikcyjnym rzędzie, a nie rzeczywistą częstotliwość rezonansową czy formant. Nie stosujemy jednostek fizycznych, logarytmów, skali decybelowej, herców ani zapisu dźwięku. Model pomija fazę, szum, interakcje, zjawiska przejściowe i przesunięcia. Pozwala skupić się na podstawowej różnicy między miejscem składowej a jej względną wielkością.

| Pole | Znaczenie modelowe | Uwaga |
|---|---|---|
| S | początkowe liczby żetonów w pozycjach | nie opisują ludzkiego źródła głosu |
| G | współczynniki przekształcenia w danych pozycjach | nie są parametrami klinicznymi |
| Y | wynik mnożenia pozycja po pozycji | nie identyfikuje obu wejść osobno |
| pozycja | etykieta a,b,c,d | etykieta nie przesuwa się w tym modelu |
| maksimum | największa wartość na karcie | nie jest cechą diagnostyczną |

Zapis S ze stałą listą nie oznacza stałego wyniku. Jeśli S się nie zmienia, a G ma różne wartości, Y może ulec znacznej zmianie. Jeżeli zmienia się S, a G pozostaje ustalone, Y również może się zmienić. Przy jednoczesnych zmianach źródła i filtra mogą one się skompensować. To właśnie powód, dla którego nie należy utożsamiać obserwowanego efektu z pojedynczą przyczyną. W tej lekcji spójność rachunkowa nie stanowi dowodu, że któryś z hipotetycznych mechanizmów rzeczywiście opisuje głos. 

```mermaid
flowchart LR
 S["S: żetony w pozycjach a b c d"] --> M["Mnożenie pozycji"]
 G["G: współczynniki dla a b c d"] --> M
 M --> Y["Y: wynik w tych samych pozycjach"]
 Y --> R["Porównaj profil i jego maksimum"]
 R --> B["Nie odtwarzaj przyczyny bez dodatkowych danych"]
```

Alternatywa: wejście S i karta G dostarczają oddzielnych liczb dla tych samych pozycji. Po mnożeniu otrzymujemy Y. Porównujemy wartości i ich miejsca, lecz nie zakładamy, że znamy jednoznaczną historię wejścia.

## 🔎 Przykład rozwiązany krok po kroku

W fikcyjnej tablicy S=(6,4,2,1). Przy G1=(1,1,1,1) uzyskujemy Y1=(6,4,2,1). Przy G2=(1,1,4,2) Y2=(6,4,8,2). W obu kartach źródło S pozostaje identyczne. W pierwszej maksimum znajduje się w a, w drugiej w c. Czy składowa a przeniosła się do c? Nie. W a nadal znajduje się 6, w c liczba zmieniła się z 2 do 8. Zmieniono względne wielkości i miejsce największego słupka, nie układ etykiet.

| Pozycja | a | b | c | d |
|---|---:|---:|---:|---:|
| S | 6 | 4 | 2 | 1 |
| G1 | 1 | 1 | 1 | 1 |
| Y1 | 6 | 4 | 2 | 1 |
| G2 | 1 | 1 | 4 | 2 |
| Y2 | 6 | 4 | 8 | 2 |

Wróćmy do Y2. Gdy nie znamy S i G, można także uzyskać Y2 z S'=(3,2,4,1) i G'=(2,2,2,2). Są to dwie różne historie i ta sama końcowa karta: (6,4,8,2). Sam wynik nie wskazuje wyłącznego źródła lub sposobu modyfikacji. Jeśli znamy G2 i wszystkie jego współczynniki są niezerowe, można w ściśle zadanym modelu obliczyć S przez podzielenie odpowiednich pól. Nie znaczy to, że analogiczny wniosek można wyprowadzić z rzeczywistej sytuacji, w której relacja, wartości i dodatkowe czynniki nie są znane.

Dodajmy G3=(1,0,4,2). Przy oryginalnym S daje Y3=(6,0,8,2). Przy S''=(6,7,2,1) i tym samym G3 również otrzymamy Y3. W pozycji b zero współczynnika usuwa informację o wejściowej liczbie żetonów; wynik zero może też powstać z zerowego wejścia i niezerowego współczynnika. Trzeba odróżnić znane zero od braku zapisu. Brak zapisu w pozycji b nie jest automatycznie liczbą 0. 

## 📝 Stacje A–F — własne ćwiczenia

### A. Położenie a wysokość słupka

Dane karty A: S=(2,5,3,1), G1=(1,1,1,1), G2=(4,1,1,2). Oblicz wyniki i wskaż miejsca największych wartości. Narysuj tabelę czterech pozycji ze słupkiem oznaczonym liczbą albo zastąp go samą liczbą. Odpowiedz, czy zmieniło się położenie pozycji b, czy wartość w tej pozycji. Wskaż wartość pozycji a przed i po zastosowaniu G2. Ułóż zdanie, które poprawnie opisuje zmianę maksimum bez stwierdzenia, że pozycje się przeniosły. Następnie zaproponuj kartę G3, która zmienia tylko wartość pozycji d, tak by d stała się największą wartością. Nie zmieniaj pozostałych pozycji. Wyjaśnij różnicę między takim działaniem a przesunięciem etykiety, którego nasz model nie przewiduje.

### B. Dwie różne historie

W fikcyjnym archiwum B znajdują się dwie pary S/G:
- B1: S=(3,4,2,1), G=(2,1,3,4).
- B2: S=(6,2,3,2), G=(1,2,2,2).

Oblicz Y obu par. Czy można zidentyfikować, którą z dwóch kart źródła wykorzystano, widząc jedynie wynik? Zapisz dwie możliwe historie ze wskazaniem odmiennych S i G. Następnie zbuduj trzecią historię dla tego samego wyniku, używając G=(1,1,1,1). Czy trzeci model jest arytmetycznie zgodny? Czy to wystarczy, by uznać, że trzecia historia faktycznie wystąpiła w archiwum? Wyjaśnij, jakiego dodatkowego zapisu potrzebowałby czytelnik do odróżnienia B1 i B2. Nie przypisuj historii do prawdziwego głosu.

### C. Gdy współczynnik wynosi zero

Są trzy fikcyjne wiersze z tą samą kartą G=(2,0,1,3): C1 S=(2,1,4,2), C2 S=(2,9,4,2), C3 S=(2,?,4,2). Oblicz Y w C1 i C2. W C3 znak zapytania oznacza nieznaną, lecz skończoną liczbę żetonów. Co można powiedzieć o wyniku w b przy założonej regule? Czy można odtworzyć wartość wejściową b, jeżeli w archiwum widzimy jedynie Y i G? Następnie rozważ kartę C4: S=(2,?,4,2), G=(2,1,1,3). Którego elementu wyniku nie można teraz podać liczbowo? Uzasadnij różnicę między C3 i C4. Wyjaśnij, dlaczego „wynik zero” nie jest uniwersalnym dowodem „wejścia zero”.

### D. Inne źródło przy stałym przekształceniu

D1 S=(4,2,1,3), D2 S=(2,4,3,1), obie G=(2,1,3,1). Oblicz Y i zwykłe sumy. Wskaż, wewnątrz której karty znajduje się największy słupek. Zmiana źródła nie zmieniła G; czy to znaczy, że każdy element Y zmienił się w jednakowym kierunku? Podaj różnicę Y2−Y1 w każdej pozycji. Porównaj sytuację z parą, w której źródło pozostaje S z D1, a G zmienia się na (1,2,1,3). Oblicz trzeci wynik. Zapisz jedno zdanie o tym, kiedy wiemy, co zostało zmienione, a kiedy jedynie obserwujemy wynik. W tym ćwiczeniu nie wykonuje się żadnego nagrania ani obliczeń na rzeczywistym dźwięku.

### E. Względny profil a suma żetonów

Model E ma S=(1,2,3,4), G1=(4,1,2,1), G2=(1,2,1,2). Oblicz Y1 i Y2 oraz sumy. Następnie podaj udziały każdej pozycji w sumie jako ułamki. Czy dwie karty mają ten sam największy słupek? Czy zwykła suma jednej może być większa, a udział konkretnej pozycji mniejszy? Wskaż przykład i uzasadnij. Dodaj trzecią kartę Y3 przez pomnożenie wszystkich pól Y1 przez dwa. Oblicz nowe udziały. Rozróżnij zmianę całkowitej liczby żetonów od zmiany względnego profilu, bez nazywania sumy miarą głośności lub zdrowia.

### F. Projekt kontrprzykładu

Zaprojektuj dwa własne zestawy źródło–filtr na czterech pozycjach. Pierwsza para ma zachować S i zmienić G tak, by zmieniło się maksimum, ale żadna etykieta nie zmieniła miejsca. Druga para ma zmienić oba wejścia i zachować Y dokładnie. Oblicz obie pary i sprawdź każde pole. Dodaj przykład znanego G z zerem, dla którego można podać dwa różne S i ten sam wynik, oraz przykład z brakiem zapisu, którego nie można bez dodatkowych danych obliczyć. Opracuj tekstową alternatywę własnego diagramu: wymień S, G, Y, maksimum i informację o brakujących polach. Napisz dwa zdania o granicach przenoszenia abstrakcyjnego modelu na złożone sygnały, bez wskazywania rozpoznania lub jakiegokolwiek postępowania diagnostycznego.

## 🖼️ Wizualny warsztat

[Autorska infografika SVG](3_7_praktyka_zrodlo_filtr_obwiednia.svg). [Pakiet H5P](../h5p/3_7_praktyka_zrodlo_filtr_obwiednia.h5p) przedstawia cztery punkty: S, G1, G2, identyczny wynik z dwóch odmiennych historii. Cztery fazy można przeglądać jako nieruchome obrazy albo zobaczyć jednorazową oryginalną animację odsłaniania. Dwa checkpointy dostarczają informacji zwrotnej. Alternatywa dostępna tekstowo: tabela S/G/Y z rozwiązanym przykładem i zadanie B. Bez dźwięku i konieczności szybkiej reakcji. Statyczna struktura sprawdzona, importu Moodle nie wykonywano. [Klucz](3_7_praktyka_zrodlo_filtr_obwiednia_klucz.md) i [Samosprawdzenie](3_7_praktyka_zrodlo_filtr_obwiednia_samosprawdzenie.gift) stanowią osobne materiały samodzielne.

## Źródła i multimedia 🌍

- UNSW, [Explainer: Why the human voice is so versatile](https://www.unsw.edu.au/newsroom/news/2017/01/explainer--why-the-human-voice-is-so-versatile), 2017, tekst EN, Australia; kontekst źródła i filtra.
- UNSW, [An introduction to voice acoustics](https://www.animations.physics.unsw.edu.au/jw/voice.html), EN, data niepotwierdzona; opis fizycznej idei i jej ograniczeń; nie pobierano dźwięków ani ilustracji.
- Brad Story, Speech Acoustics Laboratory, University of Arizona, [Source-Filter Representation of Speech: Case 1](https://www.youtube.com/watch?v=V_EUMiSOdOI), 15.01.2013, EN opis, USA; publiczna metadana animacji widmowej, bez odtwarzania.
- cognitivephonetician, [Ling 341 — Intro Phonetics — Source Filter Theory](https://www.youtube.com/watch?v=5vt0YrhmUNk), 18.03.2020, EN opis, wykład; autor instytucjonalny niepotwierdzony, materiał pomocniczy.
- 서진원, [Phonetics: Source-Filter Theory](https://www.youtube.com/watch?v=eqLv4zbpErk), 30.01.2021, metadana autora koreańskiego, tytuł/opis EN, języka nagrania nie potwierdzono; odsyłacz do wykładu fonetyki, nie materiał zabiegowy.
- Christ Glorieux, Overtoon, [Acoustic Phenomena](https://vimeo.com/99405830), opis EN, data niepotwierdzona, fizyka filtracji i propagacji; nie odtwarzano.

Metadane sprawdzono 27.12.2026; nie potwierdzono licencji pozwalających kopiować. Linki nie są podstawą kliniczną. Nie pobierano ani nie rekonstruowano muzyki, dźwięku, profesjonalnych widm, sekwencji nagrań lub obrazów. Wszystkie grafiki i animacja w ćwiczeniu powstały od podstaw i są całkowicie nieme.
