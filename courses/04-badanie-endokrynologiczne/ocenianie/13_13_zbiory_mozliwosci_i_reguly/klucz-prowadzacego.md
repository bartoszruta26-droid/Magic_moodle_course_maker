# 13.13 — klucz i rubryka: zgodność ograniczeń i zbiór możliwości

🔎 Materiał do [zadania uczestnika](zadanie-uczestnika.md) z rozdziału 13.13, wyłącznie warstwa logiczna papierowych kart. Nie wprowadzamy nazw chorób, wartości diagnostycznych, procedur, porad, progów ani wyborów terapeutycznych. Reguły R1 i R2 są stworzone dla łamigłówki; nie odpowiadają biologicznym zależnościom. Zbiór pusty oznacza sprzeczność warunków modelowych, nie rozpoznanie ani stan kliniczny.

## Stanowisko A — rozwiązanie

| Stan | R1 | R2 | Obie |
|---|---|---|---|
| 000 | T | T | T |
| 001 | T | T | T |
| 010 | T | T | T |
| 011 | T | N | N |
| 100 | N | T | N |
| 101 | N | T | N |
| 110 | T | T | T |
| 111 | T | N | N |

R1 jest spełniona w sześciu stanach: 000,001,010,011,110,111. R2 również w sześciu: 000,001,010,100,101,110. Przecięcie zawiera cztery stany: 000,001,010,110. Jeśli ktoś doda liczebności sześć plus sześć, to policzy wspólne stany w obu zbiorach oraz stany niespełniające drugiej reguły. Suma zbiorów (unia) ma tu osiem różnych stanów, ale przecięcie to cztery. Należy odróżnić te trzy obiekty: liczba wystąpień w dwóch zbiorach, liczba stanów w ich unii oraz liczba stanów według obu ograniczeń. W żadnym z tych rachunków liczba nie opisuje prawdopodobieństwa ani zdarzeń zdrowotnych.

Stan 010 jest kontrprzykładem dla odwrotności R1: Y=1, lecz X=0. Jednocześnie Z=0, więc spełniona jest R2. Stan 011 stanowi przykład spełnienia R1, a naruszenia R2, bo Y i Z są jednocześnie 1. Stan 100 spełnia R2, lecz narusza R1: X=1, Y=0, Z=0. Akceptujemy również alternatywne przykłady 111 i 101 dla odpowiednich pytań. Prowadzący powinien wymagać wskazania konkretnej wartości pola właściwego dla zakwestionowanej reguły. Jeżeli uczący się napisze poprawny zbiór, ale nie potrafi wskazać kontrprzykładu, zaproponuj mu przejście od reguły słownej do wiersza tabeli bez zgadywania. Nie wyjaśniamy tego na przykładach fizjologicznych.

## Stanowisko B — rozwiązanie i znaczenie U

| Karta | Możliwe stany | Liczebność |
|---|---|---:|
| T1 | 010, 110 | 2 |
| T2 | 110 | 1 |
| T3 | 001 | 1 |
| T4 | zbiór pusty | 0 |
| T5 | 000, 010, 110 | 3 |

T1: znana wartość Y=1 wyklucza 000 i 001 z czterech stanów po filtrze R1/R2; 010 oraz 110 pozostają możliwe. T2: X=1 pozostawia jedynie 110, ponieważ pozostałe dopuszczalne stany mają X=0. T3: Z=1 pozostawia jedynie 001. T4 narzuca X=1 i Z=1; każdy stan spełniający obie reguły i X=1 ma Z=0, więc nie istnieje zgodny wariant. T5: Z=0 pozostawia 000,010,110. Nie wolno na tej podstawie ustalić X lub Y w T5 bez dodatkowej informacji. Liczebności zbiorów nie odzwierciedlają stopnia prawdopodobieństwa. W zadaniu nie określono żadnego rozkładu stanów.

Poprawny opis T4: „Obserwacje X=1, Z=1 oraz R1/R2 nie dopuszczają żadnego stanu w danym uniwersum. Nie ustalono, która przesłanka jest źródłem konfliktu”. Nie przyznajemy pełnych punktów za twierdzenie „Na pewno X jest nieprawidłowe”, ponieważ brak informacji pozwalającej wyróżnić właśnie X, a nie inną obserwację lub zakres modelu. Również pozorne rozwiązanie polegające na usunięciu R2 nie jest korektą, jeśli nie ma do niego podstawy. Można je zapisać tylko jako odrębny wariant kontrfaktyczny. W oryginalnym modelu pozostaje brak zgodnego stanu.

W zadaniu B5 podstawienie 0 za U w T2 prowadzi do 100, który narusza R1 i daje pusty zbiór. Oryginał T2 miał jeden dopuszczalny stan 110. Dla T1 podstawienie 0 w obu niewiadomych daje 010 i ukrywa dopuszczalny 110. Brak danych nie jest wartością zero, a przyjęcie wartości bez podstawy zmienia model. Przykład dwóch jawnych stanów dla T1 to 010 i 110. Oba mają Y=1 i mogą prowadzić do tego samego niepełnego zapisu. Nie znamy częstości ich występowania, więc nie przydzielamy po 50%. T1 miałaby dwa równoprawdopodobne stany jedynie przy dodatkowym założeniu o jednostajnym rozkładzie, którego nie podano. Nawet takie hipotetyczne założenie dotyczyłoby tylko gry, nie rzeczywistej osoby.

## Stanowisko C — rozwiązanie

C1: P w V1 ma Y=1, dlatego dopuszcza 010 i 110. Po dodaniu C3 dla tego samego P i tej samej wersji dochodzi X=0; pozostaje 010. C2 dotyczy Q, nie P. Po błędnym zestawieniu C1 z C2 dokonujemy pozornego wnioskowania o P z X=1, otrzymując 110, chociaż X=1 pochodzi z Q. Prawidłowa analiza Q na podstawie C2 i V1 rzeczywiście daje 110, ale nie przenosi tego wyniku na P. Tożsamość obu obiektów jest częścią danych, nie wartością, którą można pominąć dla wygody rachunku.

C4 dla P w V2 ma Y=1 i Z=1. Ponieważ V2 zawiera tylko R1, oba stany 011,111 są zgodne. X jest nierozstrzygnięte. Gdy kontrfaktycznie użyjemy V1, obydwa zostaną wykluczone przez R2, więc zbiór jest pusty. W rzeczywistej treści papierowego zadania dla C4 obowiązuje V2, dlatego raport o pustym zbiorze byłby mylący, jeśli nie zaznaczylibyśmy, że dotyczy jedynie odrębnego założenia.

| Karta | Obiekt | Wersja reguł | Obserwacja | Autor/czas |
|---|---|---|---|---|
| C1 | P | V1 | U1U | U/U |
| C2 | Q | V1 | 1UU | U/U |
| C3 | P | V1 | 0UU | U/U |
| C4 | P | V2 | U11 | U/U |

Powiązanie C1/C3: wspólny id obiektu i wspólna wersja reguł, uzupełniające dane w modelu. C2 nie należy do tego połączenia. C4 ma inny zakres reguł. Nie wiemy, czy reguła R2 została celowo usunięta, pominięta przez autora czy też nigdy nie miała obowiązywać w V2. Nie dopisujemy przyczyny. Wersja reguły jest przesłanką analizy, a nie dowodem zmiany samych pól. Jeżeli uczestnik próbuje porównywać stan P wyprowadzony według V1 z C4 według V2 jako chronologiczną zmianę, poproś o wykazanie czasu obserwacji w tabeli. Nie został zapisany. Dlatego nie wolno wyciągnąć takiego wniosku z numerów wersji.

## Stanowisko D — przykładowa korekta

| Pierwotna teza | Przesłanka | Błąd | Korekta | Ograniczenie |
|---|---|---|---|---|
| Y=1 daje X=1 | R1 | odwrócona implikacja | 010 jest kontrprzykładem | X nie zawsze ustalone |
| T4 dowodzi błędu X | T4, R1/R2 | przypisanie przyczyny konfliktu | zbiór zgodnych stanów pusty | nieznana przyczyna |
| T1 to dwa stany po 50% | liczba stanów | utożsamienie możliwości z rozkładem | możliwe 010 i 110 | brak prawdopodobieństw |
| P=110 dzięki C1/C2 | dwie karty | pomylenie obiektów | P po C1/C3: 010 | nie przenosić Q na P |

Przykładowe streszczenie: „R1 nie daje odwrotności. T4 jest sprzeczna z regułami, lecz nie lokalizuje błędu. T1 pozostawia dwa dopuszczalne warianty, bez określenia rozkładu. C1 i C2 należą do różnych obiektów; w obrębie P/V1 po dołączeniu C3 pozostaje 010”. Należy zachować pierwszą wersję i opis przyczyny zmiany, aby czytelnik mógł odtworzyć rachunek.

W obronie można zmodyfikować fikcyjną przesłankę: dla T4 usunięto rozstrzygnięcie X=1, pozostawiając U i zachowując Z=1. Wtedy możliwy stan to 001. To demonstracja zmiany zestawu przesłanek, nie dowód, że pierwotna wartość X była błędna. Jeżeli ktoś przenosi ten przykład na decyzję o rzeczywistej osobie, należy zatrzymać takie rozumowanie i wrócić do umownych pól. Nie ma związku między liczbą dopuszczalnych kart, liczbą rozpoznań, prawdopodobieństwem choroby lub wyborem jakiegokolwiek działania medycznego.

## H5P — rzeczywisty pakiet powtórzeniowy 🎨

[Pobierz pakiet H5P: cztery etapy zgodności](../../h5p/13_13_cztery_etapy_zgodnosci.h5p). Treść Column 1.22 z ImageHotspots 1.11, ImageSlider 1.1 i MultiChoice 1.16 powstała zgodnie ze sprawdzonym manifestem innego kompatybilnego pakietu kursu. Pięć własnych obrazów PNG (mapa i cztery etapy odsłonięcia) oraz autorski GIF z czterema fazami po 0,8 s, bez pętli, zawierają opisy tekstowe. Animacja jest wyłącznie opcjonalną ilustracją. Archiwum ZIP, CRC elementów i zgodność zależności sprawdzono statycznie; nie potwierdzono zainstalowanych bibliotek, runtime ani importu.

![Autorska statyczna mapa](../../assets/13_13_zbiory_mozliwosci_i_reguly.svg)

Cztery hotspoty: uniwersum stanów, reguły, obserwacja i wynik. Cztery ręcznie przełączane slajdy oraz trzy pytania wielokrotnego wyboru z osobnym feedbackiem. Kolor ułatwia odczyt, lecz nie zastępuje numerowanych etykiet. Można pominąć animację, nie traci się informacji; odpowiedzi tekstowe dostępne poniżej i w pakiecie. Nie ma limitu czasu ani konieczności korzystania z myszy.

1. Ile stanów spełnia obie reguły R1/R2: cztery, sześć czy osiem? **Cztery.** To 000,001,010,110.
2. Ile możliwości pozostaje w T1 (Y=1, X i Z nierozstrzygnięte): dwie, jedna czy zero? **Dwie.** To 010 i 110.
3. Jaki wynik ma T4 przy X=1 i Z=1 oraz R1/R2: zbiór pusty, stan 111 czy pewny błąd X? **Zbiór pusty.** Nie ustalono przyczyny konfliktu.

Cztery fazy w opisie tekstowym: (1) uniwersum zawiera osiem stanów; (2) R1 i R2 pozostawiają cztery; (3) obserwacja T1 pozostawia dwa, T2 jeden, T4 żaden; (4) raportuje się zbiór i granicę wniosku z identyfikatorem i wersją reguły. To samo można przećwiczyć na kartce, bez urządzeń. Nie jest to model kwalifikacji klinicznej.

## Rubryka i zaliczenie

- **3 pkt:** poprawna tabela R1/R2, liczebności i kontrprzykłady w A.
- **3 pkt:** wszystkie zbiory T1–T5, rozpoznanie sprzeczności oraz wyjaśnienie błędu podstawiania U w B.
- **3 pkt:** P/Q i połączenie C1/C3, rozróżnienie V1/V2, jawna metryka w C.
- **3 pkt:** korekta czterech tez, zachowanie historii i ograniczeń, równoważne tekstowo streszczenie w D.

Razem 12 punktów za zadanie, oddzielnie [12 pytań GIFT](../../question-bank/13_13.gift) z informacją zwrotną. Nie importowano ich do Moodle. Uczestnik może obronić wynik słownie i poprawić brakujące warunki, gdy prowadzący wskaże ich miejsce. Nie ocenia się poglądów o zdrowiu, nie przyznaje punktów za diagnostykę, porady kliniczne czy przypisywanie prawdopodobieństwa bez rozkładu. Materiał nie wymaga wiedzy o osobach, a wszystkie wnioski ogranicza do papierowego modelu.
