# 105.12. Archiwizacja i aktualizacja

## 🎯 Trzy role pakietów informacji: przekazanie, zachowanie i udostępnienie

Materiał dydaktyczny może występować w kilku uporządkowanych zestawach. Jednym razem przedstawia to, co przekazano do zbioru; innym razem to, co zostało opisane z myślą o zachowaniu informacji; jeszcze innym razem określony wycinek przeznaczony do odczytu. Te trzy role nie są równoznaczne z trzema formatami plików lub trzema wydaniami tej samej publikacji. W tej lekcji poznamy historyczne rozróżnienie stosowane w modelu referencyjnym OAIS (Open Archival Information System): SIP, AIP i DIP.

**Zakres i granice:** pracujemy na papierowych modelach fikcyjnego katalogu wystawy figur. Nie archiwizujemy rzeczywistych dokumentów, danych uczniów lub materiałów religijnych. Nie uruchamiamy ani nie konfigurujemy systemów informatycznych, nie wykonujemy kopii rzeczywistych zasobów, nie podejmujemy decyzji o usuwaniu, retencji, dostępie, prawach lub zgodności prawnej. Nie ustalamy kompetencji osób ani instytucji. Nie analizujemy obecnych lub wcześniejszych zapisów o życiu religijnym konkretnych ludzi. Opracowanie przedstawia terminologię z zakresu archiwistyki, nie katolicką normę doktrynalną.

Po zakończeniu pracy student potrafi:

- wyjaśnić znaczenie SIP, AIP i DIP w historycznym modelu OAIS;
- rozpoznać, kiedy nazwa pakietu wskazuje funkcję w relacji do archiwum, a nie rodzaj pliku czy numer wydania;
- odróżnić informację o przekazaniu do zbioru od informacji o zachowaniu i od informacji o udostępnionym zakresie;
- czytać relację jednego do wielu, wielu do jednego oraz częściowego udostępnienia w papierowym modelu;
- wskazać, dlaczego odbiorczy pakiet nie potwierdza automatycznie pełnej zawartości archiwum;
- przedstawić ograniczenie wnioskowania, kiedy brakuje zapisu wskazującego relację między zestawami.

## 1. Historyczne źródło pojęć

CCSDS (Consultative Committee for Space Data Systems) opublikował w czerwcu 2012 roku wydanie *Reference Model for an Open Archival Information System (OAIS)* oznaczone CCSDS 650.0-M-2. W §2.2.3 omawia trzy warianty pakietów informacji. W §4.2.2.3 szerzej opisuje pojęcie pakietu archiwalnego. Publikacja znajduje się obecnie w zbiorze dokumentów historycznych CCSDS; rejestr wydawcy wskazuje, że wydanie z 2012 roku zostało zastąpione dokumentem M-3. W tej lekcji odwołujemy się do tej datowanej wersji jako do źródła pojęć, nie ustanawiamy obecnych wymagań dla żadnego systemu.

OAIS jest modelem odniesienia do organizowania długotrwałego zachowania informacji i jej dostępności dla określonej społeczności odbiorców. Nie należy utożsamiać wszystkich zapisów modelu z implementacją jednego produktu. Poszczególne archiwa mogą w odmienny sposób realizować opisane funkcje. W niniejszym materiale nie omawiamy ich implementacji.

### 1.1. Trzy warianty pakietów

**SIP – Submission Information Package** – pakiet przekazywany przez dostarczyciela materiału do archiwum. Może zawierać treści i związane z nimi informacje opisowe, jednak postać przekazania nie musi być identyczna z postacią późniejszego zachowania. Nie jest sam przez się dowodem, że materiał został już trwale zachowany.

**AIP – Archival Information Package** – pakiet przeznaczony do zachowania informacji w archiwum. Model OAIS opisuje go wraz z informacjami potrzebnymi do długotrwałego zachowania i odczytywania treści. Nie jest zatem tylko nazwą zbiorczego pliku. Zgodność faktycznego systemu z modelem wymagałaby niezależnej analizy, której tutaj nie przeprowadzamy.

**DIP – Dissemination Information Package** – pakiet udostępnianej informacji, wyprowadzany z jednego lub więcej pakietów archiwalnych w odpowiedzi na zapotrzebowanie odbiorcy. Może obejmować fragment zachowanego zasobu. Otrzymanie określonego DIP nie oznacza automatycznie dostępu do wszystkiego, co zawiera dany AIP.

### 1.2. Funkcja nie jest liczbą, formatem ani wersją

| Pytanie | Odpowiedź w modelu | Wniosek niedozwolony |
|---|---|---|
| Co przekazano do archiwum? | SIP | Sam status przekazania dowodzi pełnego zachowania |
| Co stanowi pakiet zachowywany? | AIP | Każdy przekazany obiekt ma osobny AIP |
| Jaki materiał udostępniono? | DIP | Udostępniony wycinek stanowi całą zawartość AIP |
| Jaka jest relacja między zestawami? | Jawna metryka powiązań | Identyczna nazwa potwierdza identyczny zakres |

W rozdziale stosujemy umowę, że zawarte w teczce kartki reprezentują umowne składniki treści. Karta metryki może wskazywać funkcję teczki i relacje z innymi. Nie jest to rzeczywisty pakiet OAIS. W szczególności nie twierdzimy, że sama lista zawartości stanowi kompletną *Preservation Description Information* (PDI). Nie implementujemy formatów wymiany i nie sprawdzamy spełnienia wymagań standardu.

Jedna przesyłka może dostarczyć składników do kilku pakietów archiwalnych. Wiele przesyłek może też dostarczać składników jednego pakietu. To rozróżnienie, istotne w §2.2.3 modelu, chroni przed prostym porównywaniem liczby przekazanych i zachowanych zestawów. Tak samo jeden pakiet archiwalny może stanowić podstawę więcej niż jednego zestawu udostępnionej informacji. Ustalenie takich relacji wymaga odpowiedniej dokumentacji.

```mermaid
flowchart TD
    S1["📄 SIP 1: przekaz A, B"]
    S2["📄 SIP 2: przekaz C"]
    S1 --> A1["AIP X: zachowanie A"]
    S1 --> A2["AIP Y: zachowanie B i C"]
    S2 --> A2
    A1 --> D1["📖 DIP 1: wycinek A"]
    A2 --> D2["📖 DIP 2: wycinek B"]
    A1 --> D3["DIP 3: wycinek A i C"]
    A2 --> D3
```

**Alternatywa tekstowa:** fikcyjny SIP 1 przekazuje A oraz B, a SIP 2 przekazuje C. W modelu A trafia do zachowywanego zestawu X, B i C do Y. Udostępniony zestaw 1 obejmuje A, zestaw 2 obejmuje B, a zestaw 3 zawiera A i C z dwóch różnych pakietów zachowywanych. Jest to własny diagram przykładu dydaktycznego, a nie kopia schematu CCSDS lub projekt rzeczywistej architektury.

## 2. Rozwiązany przykład – archiwum kart geometrycznych

W zamkniętym zbiorze fikcyjnych materiałów wystawy przekazano teczkę S1 z kartami A, B, C oraz teczkę S2 z kartą D. W papierowej metryce odnotowano, że pakiet zachowywany X wiąże się z A i B, a pakiet Y z C i D. Przy każdym z nich umieszczono własną umowną metrykę opisową. Dla projektu odnotowano dwa wcześniejsze zestawy udostępnione: U1 z A i U2 z B oraz D.

| Teczka | Rola w modelu | Jawny zakres | Odnotowana relacja |
|---|---|---|---|
| S1 | SIP | A, B, C | przekazane składniki |
| S2 | SIP | D | przekazany składnik |
| X | AIP | A, B | ze zbioru S1 |
| Y | AIP | C, D | ze zbiorów S1 i S2 |
| U1 | DIP | A | z X |
| U2 | DIP | B, D | z X i Y |

Czy każda teczka przekazywana została przedstawiona jako jedna osobna teczka zachowywana? Nie. S1 ma jawne powiązania zarówno z X, jak i z Y, natomiast Y wiąże się z dwoma przekazami. Czy U1 przedstawia całą zawartość X? Nie, bo w podanym modelu X zawiera A i B, a U1 wyłącznie A. Czy obecność D w U2 jest podstawą do przypisania go do S1? Nie, podany związek prowadzi przez Y do S2.

Wspólna nazwa wystawy nie oznacza, że wszystkie teczki przedstawiają identyczną zawartość. Racja jest prosta: ich funkcje i zakresy wynikają z jawnej metryki. Jeżeli pozostałaby tylko U1, część informacji o X, Y, S1 i S2 byłaby nieustalona. Nie moglibyśmy bez dodatkowych dokumentów odtworzyć pełnej historii zbioru. Rozwiązanie nie wymaga wykonania żadnej operacji na plikach.

Przypadek porównawczy: w dodatkowej metryce U3 jawnie odnotowano A oraz B, a zaraz pod opisem wskazano X jako jedyne źródło tego zestawu. W tym zamkniętym przykładzie U3 obejmuje wszystkie wymienione składniki treści X, ale nie wiadomo, czy zawiera także całą metrykę opisową. Nie zmieniaj roli U3 na AIP tylko dlatego, że oba wykazy składników są równe. U3 nadal opisano jako pakiet udostępniony.

## 3. Praktyka – sześć stacji papierowych 🧩

We wszystkich zadaniach karty przedstawiają tylko wymyślone opisy. Używaj pełnych zdań, w których wyjaśnisz, z jakiego dokumentu wynika określona rola lub relacja. Nie przygotowujesz prawdziwego archiwum.

### Stacja 1. Rola to nie nazwa pliku

Z katalogu wystawy „Łuki i pola” zachowano cztery metryki. Wszystkie mają taki sam prostokątny rysunek i napis „Zestaw 1”.

- K1: odnotowano przekazanie określonego zestawu kart A i B do archiwum.
- K2: odnotowano, że zestaw A i B stanowi w papierowym opisie pakiet zachowywany z umowną metryką objaśniającą.
- K3: odnotowano przygotowany wycinek A pochodzący z podanego zachowywanego pakietu, przeznaczony do udostępnienia.
- K4: zapisano tylko napis „Zestaw 1” i przedstawiono ten sam rysunek.

Wskaż, której roli odpowiadają K1, K2 i K3 w analogii OAIS. Dla K4 podaj informację, której brakuje do jej ustalenia. Jak zmieniłoby się rozwiązanie, gdyby wszystkie cztery karty miały taki sam numer umownego wydania? Uzasadnij, dlaczego nadal nie wystarcza do rozpoznania ról. Stwórz dwa podpisy odróżniające funkcję teczki od jej wyglądu.

### Stacja 2. Jeden przekaz, dwa pakiety

Fikcyjna karta S1 ma składniki A, B i C. W metryce X odnotowano A i B; metryka Y wskazuje C. Oba zestawy opisano jako pakiety zachowywane w papierowym modelu. Następna karta U zawiera tylko C i odsyła do Y.

1. Wskaż role S1, X, Y i U.
2. Narysuj mapę relacji między oznaczeniami, nie rozrysowując żadnej rzeczywistej infrastruktury.
3. Wyjaśnij, dlaczego nie wolno w zestawieniu połączyć X i Y w jedno tylko dlatego, że oba wiążą się z S1.
4. Odnotuj, z którego pakietu zachowywanego wyprowadzono U.
5. Odpowiedz, co można powiedzieć o zakresie U, a czego nie można wywnioskować o całym archiwum, gdy mamy tylko U i brak pozostałych kart.

### Stacja 3. Wiele przekazów, jeden pakiet

| Przekaz | Jawne składniki |
|---|---|
| S1 | R, T |
| S2 | W |
| S3 | Z |

W umownym rejestrze wskazano AIP X zawierający R i W oraz AIP Y zawierający T i Z. Pakiet udostępniony U dokumentuje R z X i T z Y. Zadanie nie wymaga zaprojektowania rzeczywistych reguł wyboru; relacje zostały w całości podane.

Przygotuj trzy kolumny: składnik, przekaz, pakiet zachowywany. Uzupełnij je dla R, T, W i Z. Następnie wypisz jawny zakres U. Czy U odpowiada pełnej zawartości X albo Y? Wyjaśnij, dlaczego jeden pakiet udostępniony może pozostawać w relacji do więcej niż jednej metryki zachowania w OAIS. Popraw błędne zdanie „U pochodzi z trzeciego przekazu, ponieważ to trzeci zestaw w tabeli”, korzystając z rzeczywistych powiązań podanych w zadaniu.

### Stacja 4. Dwa wycinki tego samego pakietu

Karta X opisuje pakiet zachowywany, w którym wskazano A, B, C oraz D. U1 zawiera A i B, U2 zawiera B i C, a U3 zawiera D. Wszystkie trzy metryki udostępnienia odsyłają do X. Porównaj ich zakresy. Zaznacz, że B występuje w dwóch wycinkach. Czy otrzymanie U1 i U2 dowodzi, że D nie istnieje w X? Który zestaw jawnie przedstawia D?

W dodatkowym wariancie usuń myślowo kartę X i pozostaw tylko U1 oraz U2. Co wiesz nadal o obu udostępnionych zakresach? Czy możesz ustalić kompletną zawartość X? Sporządź podpis, w którym oddzielisz treść widoczną w wycinkach od nieustalonego zakresu zasobu. Następnie wyjaśnij, dlaczego brak określonej karty w U1 nie jest poleceniem jej usunięcia z innego zestawu.

### Stacja 5. Zmienione oznaczenie, nieustalona relacja

W teczce S1 zapisano przekazane oznaczenia A, B. W teczce X odnotowano jako zachowywany zestaw A, B i metrykę M1. W teczce Y widnieje ten sam tytuł, lecz brak zapisu wyjaśniającego, jak Y wiąże się z X. Zestaw U ma odsyłacz do X oraz jawnie obejmuje tylko A.

1. Wskaż, które role są ustalone w dokumentacji.
2. Czy wspólny tytuł X i Y pozwala nadać im ten sam zakres i status?
3. Opracuj dwa możliwe opisy hipotetycznego Y zgodne z początkowym brakiem danych, zaznaczając, że nie są to stwierdzone fakty. W jednym wariancie może być odrębna metryka zachowania, w drugim odrębny wycinek.
4. Czy U pozwala rozstrzygnąć tę sprawę? Uzasadnij.
5. Zapisz krótki wniosek o potrzebie zachowania jawnej relacji w fikcyjnej metryce, nie formułując instrukcji zarządzania rzeczywistym repozytorium.

### Stacja 6. Recenzja planszy końcowej

Fikcyjny redaktor opracował opis: „Ponieważ w spisie istnieją trzy przekazane teczki, muszą istnieć dokładnie trzy zachowane teczki. Jeśli odbiorca otrzymał teczkę zawierającą dwa arkusze, to daje ona całą zawartość jednej zachowanej teczki. SIP, AIP i DIP są nazwami kolejnych formatów pliku, dlatego wystarczy spojrzeć na wspólny tytuł. Na podstawie takiego opisu można stwierdzić, że prawdziwe archiwum spełnia wszystkie wymagania standardu”.

Oceń wyłącznie treść powyższego opisu. Dla pierwszego zdania skonstruuj na kartce kontrprzykład z dwiema teczkami przekazanymi i jedną zachowywaną. Dla drugiego wykorzystaj zakres U1 ze stacji czwartej. Dla trzeciego wyjaśnij, jakie pytanie o funkcję jest właściwe. Dla czwartego napisz granicę wniosku. Przygotuj krótką metrykę do podręcznika, która wskaże historyczne źródło i odróżni model OAIS od umownej struktury ćwiczeń. Nie formułuj żadnej deklaracji zgodności rzeczywistego archiwum.

## 4. Klucz odpowiedzi

**Stacja 1.** K1 odpowiada SIP, K2 AIP, K3 DIP. K4 nie pozwala ustalić roli, bo nie opisuje funkcji zestawu. Wspólny tytuł ani numer fikcyjnego wydania nie przesądza o tym, czy chodzi o przekaz, zachowanie lub udostępnienie.

**Stacja 2.** S1 – SIP; X i Y – AIP; U – DIP. Mapa wskazuje S1→X oraz S1→Y; dalej Y→U. Jeden przekaz może dostarczyć materiału do kilku zachowywanych zakresów. U dokumentuje C, ale nie dowodzi pełnej zawartości zasobu.

**Stacja 3.** R: S1/X, T: S1/Y, W: S2/X, Z: S3/Y. U obejmuje R i T, nie całe X ani całe Y. Podano dwa jawne źródła zachowywanych składników. Sam numer wiersza nie określa relacji U do wcześniejszych przekazów.

**Stacja 4.** U1: A, B; U2: B, C; U3: D. Składnik B jest w dwóch wycinkach tego samego X. Brak D w U1 i U2 nie wyklucza D w X, którego pełniejsza metryka nie jest w dodatkowym wariancie dostępna. Opis wycinka nie jest decyzją dotyczącą dalszego zachowywania informacji.

**Stacja 5.** S1, X i U mają jawnie wskazane role oraz powiązania w podanym zakresie. Nie ustalono funkcji i relacji Y. Dwa hipotetyczne warianty Y zgodne z brakiem informacji nie są dowodami. U nie rozstrzyga kwestii nieopisanej w metryce.

**Stacja 6.** Dwa SIP mogą wiązać się z jednym AIP; jeden DIP może być wycinkiem AIP lub odnosić się do więcej niż jednego. Skróty opisują role pakietów, nie rozszerzenia plików. Papierowe przykłady nie wykazują zgodności jakiegokolwiek systemu. Właściwa nota wskazuje źródło CCSDS 650.0-M-2 i historyczną datę wydania.

## 5. Rubryka i podsumowanie

| Kryterium | 0 pkt | 1 pkt | 2 pkt |
|---|---|---|---|
| Funkcje SIP/AIP/DIP | pomieszane | częściowo podane | poprawnie rozpoznane |
| Relacje przekazania | relacja przyjęta bez danych | częściowo rozpoznana | odróżniono jeden/wiele |
| Zakres DIP | utożsamiony z AIP | wskazany częściowo | prawidłowy opis wycinka |
| Nieustalona relacja | dopowiadana | zauważona | wskazana brakująca informacja |
| Źródło i model | utożsamione | częściowo rozdzielone | zakres historycznej terminologii |
| Granice | faktyczne instrukcje lub twierdzenia zgodności | jedna granica | rzetelny opis modelu |

Maksymalnie 12 pkt dotyczy tylko rozpoznania źródłowych ról i odczytania fikcyjnych metryk. Zrozumienie tej terminologii nie stanowi poświadczenia kompetencji archiwistycznych ani poprawności działania rzeczywistego systemu.

## 6. 📚 Źródła i materiały uzupełniające

**Źródło pierwotne:** CCSDS, [Reference Model for an Open Archival Information System (OAIS), CCSDS 650.0-M-2, June 2012](https://ccsds.org/Pubs/650x0m2s.pdf#page=34), §2.2.3 i §4.2.2.3; [metryka wydania historycznego](https://ccsds.org/searchpubs/entry/3032/), EN. [Wersja M-3, grudzień 2024](https://ccsds.org/Pubs/650x0m3.pdf#page=106) również omawia niejednoznaczność liczebności powiązań przekazanie–zachowanie. Nie deklarujemy oceny zgodności względem tych dokumentów.

| Materiał publiczny | Autor, data i język | Znaczenie i ograniczenie |
|---|---|---|
| [Training – The Common Specification and Information Package Specifications](https://www.e-ark-foundation.eu/training/) | eArchiving Initiative / E-ARK, transkrypt w katalogu 2025, EN | materiał multimedialny z transkryptem do rozpoznania terminów; nie realizujemy ćwiczeń technicznych, licencja niepotwierdzona |
| [OAIS in vogelvlucht](https://lerenpreserveren.nl/topic/oais-in-vogelvlucht/) | Leren Preserveren, NL, dokładna data i autor nagrania niepotwierdzone | publiczna strona edukacyjna z wideo, porównanie nazw, licencja niepotwierdzona |
| [Video: Data Archives & the Open Archival Information System (OAIS)](https://www.cessda.eu/Training/Training-Resources/Resource-crd-2563) | Jonas Recker, GESIS i CESSDA Training, wydarzenie 27–28.11.2019, metadane EN | kontekst modelu archiwalnego, nie instrukcja pracy z rzeczywistymi zasobami |

Metadane sprawdzono 30.12.2026. Pełnego odtworzenia nagrań, prawa do reprodukcji oraz dostępności regionalnej nie potwierdzono. Odnośniki są publicznymi źródłami edukacyjnymi, nie materiałami przeznaczonymi do kopiowania. Diagram i przykłady zostały przygotowane samodzielnie. Opracowanie wymaga recenzji dydaktycznej i archiwistycznej przed publikacją.

