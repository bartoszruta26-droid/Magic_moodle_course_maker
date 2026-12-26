# 🔑 5.5 — Praktyka formująca: klucz, informacja zwrotna i samoocena

Towarzyszy wyłącznie [karcie uczestnika](5_5_praktyka_historia_reprezentacji.md). Nie jest kluczem oficjalnego egzaminu ani oceną kwalifikacji klinicznej. Wszystkie dane są fikcyjnymi literami i umownymi kosztami zapisu. Nie przeliczamy wyników na rzeczywiste obrazy, aparaturę, kryteria diagnostyczne czy progi. Uczestniku, najpierw samodzielnie uzupełnij zadania, następnie zaznacz w swoim zapisie miejsce wymagające korekty. Nie usuwaj pierwszego toku rozumowania; porównaj go z nowym.

## A — odczyt i kolejność

Rozwinięcie P: A A B C C C. Identyczną sekwencją jest R. Q: A B A C C C zawiera takie same liczności A=2, B=1, C=3, lecz różni się kolejnością na pozycji drugiej i trzeciej. Wszystkie sekwencje mają sześć znaków. R i Q można zatem opisać tym samym rozkładem liczności, ale ich uporządkowane sekwencje nie są identyczne.

Informacja zwrotna:
- jeśli wybrałeś R na podstawie porównania kolejnych pozycji, zakres wniosku jest odpowiedni;
- jeżeli wybrałeś Q, bo zgadzały się liczby liter, ponownie sprawdź pozycje, nie tylko sumy;
- jeżeli stwierdziłeś, że R i Q są identyczne pod każdym względem, zmień zakres zdania.

Model językowy: „Q i R mają te same liczności trzech symboli. R, nie Q, odtwarza kolejność P”. Nie jest to wniosek o jakości medycznej. Dodatkowa powtórka: wymyśl dwa inne sześcioliterowe uporządkowane ciągi o tych samych licznościach i odmiennym układzie.

## B — zbiór możliwości

Trzy X mogą przedstawiać kombinacje AAA, AAB, ABA, ABB, BAA, BAB, BBA, BBB. Wstawiając C w niezmienione pozycje, dostajemy osiem pięcioznakowych źródeł. Reguła mapowania jest znana i określa, które znaki zostały połączone. Nie określa, który z nich występował wcześniej na danej pozycji. Dodatkowa karta E ustala pierwsze A, pozostają zatem AAA, AAB, ABA, ABB: cztery możliwości. Dwie pozostałe pozycje nie są rozstrzygnięte. Nie przyjmujemy równych prawdopodobieństw, ponieważ model nie określa, z jakim prawdopodobieństwem pojawiały się pierwotne znaki ani czy były niezależne losowo.

Jeżeli w odpowiedzi podano tę samą jedną sekwencję dwa razy pod różnymi nazwami, popraw jednostkę liczenia: rozróżniamy unikalne ciągi, a nie liczby kart odsyłających do ciągu. Jeżeli podano jedno „najbardziej prawdopodobne” źródło bez dodatkowej podstawy, zamiast niego wpisz zbiór możliwości. W modelu nie było obserwacji rozstrzygającej wybór pomiędzy nimi. Zmniejszenie zbioru z ośmiu do czterech nie jest odzyskaniem całej informacji, choć stanowi realne uzupełnienie wiedzy. Właściwy wniosek: przy E pozostają cztery dopuszczalne kombinacje.

## C — historia i bezpośrednie wejście

H1: ostatni etap zachowuje sekwencję X X C dokładnie. W pierwszym etapie utracono rozróżnienie A/B; sam odczyt ostatniego zapisu nie odtwarza utraconego rozróżnienia. W tym modelu dodatkowa wcześniejsza karta wskazuje dokładne A B C, ale to właśnie z niej pochodzi wiadomość o pierwotnym ciągu, a nie z odczytu X X C.

H2: w dwóch wskazanych etapach zachowano X X C względem podanych wejść. Nie opisano niczego przed pierwszym zarejestrowanym wejściem, dlatego nie ogłaszamy „w całej historii nigdy nie zaszła utrata”. To ważna różnica między zakresem udokumentowanym a całym życiem dokumentu.

H3: ostatni etap zachowuje X X C względem bezpośredniego wejścia, historia wcześniejsza pozostaje nieustalona. Brak danych nie jest ani dowodem wystąpienia straty, ani dowodem jej niewystąpienia.

Każde trzy zdania zawierają informację dodatnią o ostatnim odczycie, ale tylko H1 ma potwierdzoną wcześniejszą nieodwracalną zmianę. Nie próbujemy na podstawie końcowego zapisu zgadywać przebiegu pozostałych ścieżek. W standardzie DICOM opis zastosowania kompresji stratnej jest odrębną informacją o historii; nasze karty nie są jego odwzorowaniem i nie określają dopuszczalności użycia danego obrazu.

## D — koszt reprezentacji

Z1 koszt 6; Z2 koszt 3×2=6. W ramach przyjętej konwencji dotyczącej liter nie uzyskano skrócenia, chociaż zapis jest odwracalny. O koszt 8; opis „8A” koszt 2; stosunek przed/po to 8/2=4, co można zapisać jako 4:1 w umownym modelu. Różnica kosztów wynosi 6 jednostek, a względna redukcja 6/8 = 75%. To arytmetyka literalnej konwencji papierowej, bez związku z wartościami MRI i bez wskazówki do ustawiania kompresji. W obu przypadkach wiemy, co zrobić z liczbą i literą zgodnie z konwencją: w Z2 można odzyskać A A A B B C, w O osiem A. Krótszy zapis sam nie dowodzi utraty informacji. Nie dowodzi też zachowania informacji, ponieważ inny skrót, np. zastąpienie A i B przez X, może pozostawiać niejednoznaczność.

Dodatkowe pytanie: czy taki sam porównywany koszt wystarczy do ustalenia, który opis jest bardziej czytelny dla odbiorcy? Nie; ten koszt mierzy jedynie liczbę umownych znaków. Przydatność konkretnej reprezentacji wymaga zdefiniowanego celu i odrębnej oceny, a przydatność kliniczna jest poza zakresem ćwiczenia.

## E — dwie niezależne osie

D1 i D2 umożliwiają porównanie znaku po znaku z S, ponieważ obie zawierają S, choć tylko D1 ma odnotowane P. D3 zawiera jedynie U, dlatego nie potwierdza pełnej zgodności z S. Wskazuje jednak związek pochodzenia P, co jest ważną informacją niezależną od pełnej zgodności znaków. D1 ma oba rodzaje informacji. Nie wynika z tego, że D1 jest automatycznie lepszym materiałem klinicznym albo że D3 jest bezużyteczna. Wniosek ograniczamy do zakresu zapisanych danych.

Przykładowa karta: „Porównano sekwencję D2 do S; zgodność znakowa potwierdzona; brak informacji o pochodzeniu”. Druga: „D3 zawiera U; opis wskazuje zależność od P; pełna zgodność znakowa z S niepotwierdzona”. Jeżeli w ćwiczeniu nie ma rzeczywistej wartości S, notatka powinna zaznaczyć, że porównanie odbyło się wyłącznie względem elementu modelu. Nie przedstawiaj zgodności identyfikatora jako dowodu kompletności lub odwracalności.

## F — korekta komunikatu

Dla H1: „Odczyt R odtwarza bezpośrednie wejście X X C. Wcześniejszy etap połączył A i B w X; sam odczyt R nie pozwala odzyskać utraconego rozróżnienia. Informacja A B C jest dostępna wyłącznie z dodatkowej karty historii”. Dla H3: „Odczyt R odtwarza X X C. Nie ustalono, jakie przekształcenia wykonano wcześniej. Z dokumentu odczytu nie wynika zgodność z pełnym pierwotnym źródłem”. Nie mówimy, że autor notatki chciał oszukać odbiorcę, ponieważ nie ma informacji o motywach. Obie korekty opisują stan danych i zakres możliwego wniosku.

## Rubryka samooceny (12 punktów)

| Kryterium | 0 | 1 | 2 |
|---|---|---|---|
| A: kolejność | myli sumy z kolejnością | wskazał różnicę bez uzasadnienia | trafnie rozróżnia liczności i pozycje |
| B: możliwości | zgaduje źródło | częściowe wyliczenie | komplet możliwości przed i po E, bez prawdopodobieństwa |
| C: historia | zeruje wcześniejszy etap | rozróżnia część ścieżek | wszystkie trzy z jawnym brakiem |
| D: koszt | myli koszt z jakością | poprawna część rachunku | obie kalkulacje i granica |
| E: osie | utożsamia pochodzenie z danymi | jedna poprawna oś | niezależnie opisuje znaki i pochodzenie |
| F: komunikacja | bezpodstawne twierdzenie o źródle | częściowa korekta | dwie różne, ostrożne notatki |

Nie ma progu zaliczenia: to praktyka do samodzielnej pracy. Nie ocenia ona wiedzy klinicznej ani uprawnień. Po porównaniu odpowiedzi wybierz tylko jedno kryterium do ponownego ćwiczenia i przygotuj analogiczny układ nowych liter, bez używania danych ludzi. Jeśli wynik merytoryczny poprawił się przy tym samym wyjaśnieniu, zaznacz, która przesłanka uległa zmianie. Jeżeli dopiero nowy przykład pozwala zrozumieć błąd, jest to wartościowa informacja formująca.

Źródła: DICOM [PS3.3 C.7.6.1.1.5](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_c.7.6.html), [PS3.5 2026d](https://dicom.nema.org/medical/dicom/current/output/pdf/part05.pdf); Library of Congress [Aspects of Collection Analysis](https://wwws.loc.gov/preservation/resources/rt/guide/guid_asp.html). Pomocnicza animacja ZPE/Contentplus.pl [Kompresja danych](https://zpe.gov.pl/a/animacja/D13QdQTHH), PL, data nieustalona, strona wskazuje CC BY-SA 3.0; wykład RPI [Lossless image coding](https://www.youtube.com/watch?v=EiD0PuL2yhk), Rich Radke, EN, 02.04.2015. Opisy i adresy sprawdzono 26.12.2026, nie odtwarzano nagrań ani nie kopiowano grafik. Pełne zestawienie czterech mediów i warunków dostępu w karcie uczestnika. Klucz nie zastępuje niezależnej recenzji dydaktycznej i specjalistycznej.
