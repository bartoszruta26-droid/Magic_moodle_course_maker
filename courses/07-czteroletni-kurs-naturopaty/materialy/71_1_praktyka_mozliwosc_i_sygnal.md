# 71.1 • Praktyka formująca: możliwość działania i znak wskazujący możliwość

## Cel i granica ćwiczenia 🧩

Samodzielny materiał uzupełniający [temat 71.1](../71_1_terapia_zajeciowa_med13.md) czteroletniego kursu naturopaty dotyczy rozróżnienia pojęć *affordance* i *signifier* w znaczeniu inspiracji teoretycznej. Nie opisuje terapii zajęciowej, rehabilitacji, dostosowania rzeczywistych urządzeń, oceny funkcjonowania ludzi ani stosowania metod w kontakcie z osobą. Wszystkie plansze, symbole i reguły są fikcyjnymi obiektami papierowymi; rozważamy jedynie formalnie określone operacje na kartce, bez rzeczywistych uczestników, obserwacji psychologicznych, danych, procedur lub zaleceń klinicznych. Ćwiczenie nie jest oceniane i nie sprawdza zdolności uczestnika.

Po wykonaniu stacji odróżnisz możliwość czynności zapisaną w regule gry od wskazówki informującej o tej możliwości. Zobaczysz, że sama obecność znaku nie ustanawia czynności, jego brak nie musi oznaczać jej niedostępności, a poprawność oznaczenia zależy od stanu planszy i typu umownego żetonu. Nauczysz się rozdzielać zmianę reguły, zmianę oznaczenia oraz zmianę wersji raportu. Przy niepełnym opisie będziesz potrafił wskazać, która z tych informacji jest znana i czego nie ustalono. 

## 1. Dwie różne warstwy

James J. Gibson w teorii ekologicznej percepcji rozważał możliwości działania wynikające z relacji środowiska i działającego organizmu. Termin *affordance* nie oznaczał jedynie ozdobnej cechy przedmiotu ani napisu informującego o jego zastosowaniu. Donald Norman przeniósł tę problematykę do projektowania, a w późniejszym tekście *Signifiers, not affordances* rozróżnił możliwość od wskazówek, które kierują uwagę na stosowną czynność. Wskazówki mogą być celowe, przypadkowe, poprawne lub mylące. 

W naszym uproszczonym modelu nie występują organizmy, rzeczywiste działania czy ich percepcja. Określenie „możliwość” odnosi się do jawnego warunku dokonania operacji w fikcyjnej przestrzeni stanów planszy. To dydaktyczna analogia dla relacyjnego charakteru pojęcia: tę samą planszę można rozpatrywać w połączeniu z odmiennym umownym żetonem lub stanem. Nie twierdzimy, że każda reguła gry jest afordancją w ścisłym sensie Gibsona. Określenie „sygnalizator” oznacza nadruk, który według jawnej legendy mówi o danej możliwości. Podpis, strzałka lub ikona mogą pełnić tę funkcję tylko w zdefiniowanym kontekście.

Wyobraź sobie fikcyjne archiwum plansz. W jednej części każdej karty znajduje się widoczny nadruk, a w odrębnej dokumentacji zapisano regułę tego, co plansza dopuszcza. Reguła R może przyjmować wartość T (możliwe) lub N (niemożliwe). Oznaczenie S może przyjmować wartość T (znak wskazuje możliwość), N (znak informuje o braku możliwości), lub ∅ (brak znaku o tej treści). Oddzielnie zapisujemy stan nieudokumentowany „?”. W naszym modelu ∅ jest faktem o nadruku, a „?” oznacza brak dokumentacji. Nie należy ich mylić.

| Reguła R | Oznaczenie S | Uzasadniony opis |
|---|---|---|
| T | T | Możliwość jest zgodnie wskazana |
| N | T | Sygnalizator obiecuje operację niedopuszczalną przez regułę |
| T | ∅ | Możliwość istnieje, ale brak wskazówki |
| N | ∅ | Operacja niedopuszczalna; nie ma oznaczenia informującego o tym |
| T | N | Znak błędnie wyklucza możliwą operację |
| N | N | Znak zgodnie wskazuje brak możliwości |

Ustaliliśmy regułę i legendę z góry, dlatego możemy porównać obie warstwy bez rzeczywistego testowania.  Tak samo fakt, że jakiś ruch jest dopuszczony wewnątrz modelu, nie stanowi nakazu jego wykonania. Cel danej rundy może być inny niż wykorzystanie wszystkich możliwych operacji. To ważne szczególnie dla interpretacji znaku „można”: nie jest on tożsamy z informacją „należy”.

### 2. Relacja zależy od kontekstu 

Znak mówiący „można przełożyć” wymaga ustalenia, który element, na które miejsce i pod jakim warunkiem można przełożyć. W naszym modelu karta A może być związana z jednym typem żetonu, a z innym nie. Zmiana żetonu oddziałuje na możliwość przy niezmienionej planszy. Również stan planszy może zmienić się po ruchu: pole przestaje być wolne, strzałka może nadal istnieć jako nadruk, lecz jej bezwarunkowa treść nie jest już aktualna. Jeżeli napis opisuje możliwość tylko przy wolnym polu, to trzeba zachować ten warunek w interpretacji. Nie wolno usunąć warunku i uznać znaku za uniwersalny.

W kartach wyróżniamy trzy operacje. Pierwsza to **P**: przenieś papierowy symbol do pola zgodnie z regułą. Druga to **E**: zmień etykietę/opis nadruku na karcie. Trzecia to **R′**: zmień regułę fikcyjnej planszy. Ten słownik jest autorski, nie pochodzi od Gibsona lub Normana. Operacja E nie musi zmieniać zakresu możliwości P. Operacja R′ może zmienić ten zakres, nawet jeżeli nadruk pozostanie identyczny. Kiedy obie zmiany są wykonywane razem, trzeba wymienić każdą z nich osobno, aby nie pomylić naprawy opisu z naprawą reguły.

![Cztery karty: reguła i znak zgodne, możliwość bez oznaczenia, znak bez możliwości, zmiana stanu i zakresu sygnalizatora.](71_1_praktyka_mozliwosc_i_sygnal.svg)

```mermaid
flowchart TD
 A["📄 Ustal regułę i stan planszy"] --> B["Odczytaj możliwą operację"]
 A --> C["🔎 Odczytaj znak i jego warunek"]
 B --> D{"Czy znak i reguła zgodne?"}
 C --> D
 D -->|Tak| E["Zapisz zakres zgodności"]
 D -->|Nie| F["Oddziel zmianę reguły i oznaczenia"]
 D -->|Brak danych| G["❓ Pozostaw brak"]
 E --> H["📝 Sprawdź ponownie po zmianie stanu"]
 F --> H
 G --> H
```
Alternatywa: najpierw ustal fikcyjną regułę, warunek i stan planszy. Osobno odczytaj znak. Zestawienie daje zgodność, niezgodność lub brak rozstrzygnięcia. Po zmianie stanu trzeba ponownie sprawdzić, czy oznaczenie nadal odpowiada regule.

## Rozwiązany przykład W 🔍

Plansza W ma dwa oznaczone pola U i V. U jest wolne, V jest zajęte. Reguła P brzmi: żeton można przypisać do wolnego pola, jeżeli jest typu T1. Nie dopuszcza się żadnego przenoszenia żetonu typu T2. Nadruk przy obu polach mówi „przenieś tutaj”, bez podania warunku. Rozważamy cztery pary: T1,U; T1,V; T2,U; T2,V.

| Para | R | S | Opis |
| --- | --- | --- | --- |
| T1,U | T | T | Zgodna wskazówka |
| T1,V | N | T | Błędna wskazówka |
| T2,U | N | T | Błędna wskazówka |
| T2,V | N | T | Błędna wskazówka |

Poprawa samego nadruku „Typ T1: tylko wolne pole” pozwala związać treść wskazówki z regułą. Nie tworzy możliwości dla T2, nie zwalnia V i nie zmienia rodzaju żetonu. Także po wykonaniu hipotetycznego przypisania T1 do U, oba pola mogą być zajęte; nadruk warunkowy nadal ma właściwy sens: przy braku wolnego pola operacja nie jest dostępna. Bezwarunkowe „przenieś tutaj” stałoby się jeszcze bardziej mylące. Zauważ, że poprawność znaku nie zależy od estetyki ani przekonania hipotetycznego obserwatora, lecz od ustalonej reguły i jawnego zakresu. Nie projektujemy rzeczywistych instrukcji.

Wariant drugi: pracownia zmienia R′, dopuszczając oba typy do wolnego pola, przy niezmienionym stanie U wolne, V zajęte. Zmienia się liczba par dopuszczonych przez regułę: możliwe są T1,U i T2,U. Jeżeli zachowamy wcześniejsze poprawione oznaczenie „Typ T1: tylko wolne pole”, to nadal dość poprawnie wskazuje przypadek T1, ale nie informuje o możliwości T2. Jest to brak wskazania nowej możliwości, nie jej nieistnienie. Dopiero nowy nadruk odwołujący się do obu typów odpowie całemu zakresowi nowej reguły. Obie zmiany, nadruk i regułę, można opisać osobno.

## Cztery stacje samodzielne ✏️

Przepisz tabele i zaznacz R,T/N oraz S,T/N/∅/?. Rozwiązuj na kartce, nie odtwarzaj rzeczywistych aktywności, nie sprawdzaj osób ani urządzeń. Następnie przeczytaj [osobny klucz](71_1_praktyka_mozliwosc_i_sygnal_klucz.md).

### A. Cztery pola, cztery relacje

Plansza A ma pola P, Q, R, S. Umowną operacją jest „przypisz symbol do pola”. Dokumentacja:

| Pole | Faktyczna reguła P | Oznaczenie |
|---|---|---|
| P | możliwe | „można przypisać” |
| Q | możliwe | brak |
| R | niemożliwe | „można przypisać” |
| S | niemożliwe | brak |

A1. Uzupełnij tabelę symbolami R, S oraz nazwami czterech relacji. Wskaż, na których polach brak wskazówki i dlaczego ten brak nie ma zawsze identycznego znaczenia względem reguły.

A2. Zmień wyłącznie oznaczenia Q i R, tak aby pobudzały do poprawnej interpretacji reguły. Zostaw operację P i regułę wszystkich pól bez zmian. Zapisz nowe oznaczenia dokładnymi słowami.

A3. W odrębnej wersji, bez zmian oznaczeń, zmieniono regułę R na „możliwe”. Co się stało z zgodnością? Porównaj sytuację przed zmianą z wynikiem A2. W której operacji zmieniała się dostępność czynności, a w której tylko jej opis?

A4. Brakuje dokumentacji reguły Q, ale mamy potwierdzone, że nie ma tam znaku. Czy można określić, czy istnieje możliwość? Zapisz oba scenariusze i wskaż, co rozstrzygnęłoby spór w papierowym modelu.

A5. W innym wariancie przywrócono dokumentację umożliwiającą P w Q, lecz dodano napis „niedostępne”. Jak zmienił się typ relacji? Czy poprawność znaku może zostać ustalona przez same obserwacje istnienia obu napisów Q?

A6. Napisz metrykę wersji: operacja, faktyczna reguła, oznaczenie i zakres zmiany dla Q oraz R. Wyraźnie zaznacz operacje niezależne.

### B. Warunek typu żetonu

Plansza B dopuszcza typ K do pola X i typ L do pola Y. Nie dopuszcza L do X ani K do Y. Oba pola mają nadruk „dla wszystkich żetonów”. Na plakacie zbiorczym nie podano typów.

B1. Wypisz cztery pary typu/pola i ich wartości R/S. Ustal, dla których jest to oznaczenie zbyt szerokie. Nie odnosisz oznaczeń do rzeczywistych osób.

B2. Przygotuj precyzyjny nadruk dla X i Y. Wymień, co zmieniła operacja E, a co pozostało takie samo w regule. Nie twierdź, że zmiana tekstu dopuszcza nową operację.

B3. Nowa wersja B′ utrzymuje nadruki z zadania B2, lecz reguła X jest teraz wspólna dla K i L, a Y bez zmian. Opisz, którą parę tekst nadal poprawnie wskazuje, a której możliwości nie ujawnia. Czy stary nadruk „tylko K” jest teraz węższy od możliwości X?

B4. Projektant proponuje oznaczenie „X i Y przyjmują każdy typ” dla wersji B′. Wypisz wszystkie pary zgodne z tym zdaniem i niezgodne z rzeczywistą regułą. Uzupełnij etykiety, aby nie wprowadzać wyjątku poza zakresem.

B5. Trzeciego typu M nigdy nie zdefiniowano w B. Napis „wszystkie typy” pojawia się na nowej kartce. Czy można rozstrzygnąć możliwość dla M? Rozdziel zakres aktualnego katalogu {K,L} od nieznanego rozszerzenia.

B6. Sformułuj podpis do archiwum opisujący relację typu i miejsca: dla kogo w modelu obowiązuje reguła i co sygnalizuje wskazówka. Podkreśl, że chodzi o typ żetonu, nie cechę uczestnika.

### C. Zmiana stanu a aktualność wskazówki

Plansza C ma pole X, które przyjmuje typ K tylko gdy jest wolne. Druga operacja O w fikcyjnym modelu polega na zwolnieniu zajętego pola X. Początkowo X jest wolne. Nadruk S1 brzmi „można przypisać K”; nadruk S2 brzmi „można zwolnić”. Obie etykiety są stale widoczne.

C1. Ustal R i S dla dwóch operacji P i O w stanie początkowym. Który znak jest zgodny, a który obiecuje czynność niedopuszczalną w tym stanie?

C2. Hipotetyczny ruch P powoduje, że X staje się zajęte. Przelicz R dla P i O. Nadruki nie zostały wymienione. Który sygnalizator jest teraz mylący, a który zgodny?

C3. Zaproponuj warunkowe etykiety dla P i O, poprawne w obu stanach bez wymieniania całej kartki. Upewnij się, że nie zakładają możliwości wtedy, gdy warunek jest niespełniony.

C4. Przywracamy stan początkowy. Reguła O również zostaje zmieniona: w tej wersji planszy nie można zwolnić X w żadnym stanie. Po zadanym przejściu P do zajętości określ dostępność obu operacji. Czy stara etykieta warunkowa O nadal jest poprawna?

C5. Otrzymaliśmy zdjęcie samych nadruków S1/S2, ale nie podano stanu X. Które informacje możemy ustalić? Wypisz możliwe stany i relacje, nie zgaduj, jaką operację wykonano wcześniej.

C6. Sporządź małą tabelę wersji: stan, reguła P/O, znaki. Wyjaśnij różnicę między zmianą stanu zgodną z regułą a zmianą samej reguły. 

### D. Mylące oznaczenie i ograniczenie działania

Plansza D zawiera pole Y i dwie różne operacje. Operacja A: przypisanie symbolu do Y; możliwe tylko dla typu K, gdy Y jest wolne. Operacja B: oznaczenie samego pola Y kropką, możliwe niezależnie od zajętości. Na karcie widnieje symbol strzałki „→”. Legenda I tłumaczy go jako A. Legenda II przypisuje mu B. Nie wiadomo, którą legendę zapisano w danej wersji planszy.

D1. Załóż typ K oraz stan Y wolne. Wypisz obie operacje możliwe w opisie. Czy znajomość dwóch możliwych operacji pozwala ustalić znaczenie strzałki bez właściwej legendy?

D2. Zmień stan Y na zajęte. Przy legendzie I określ zgodność znaku; przy legendzie II określ ją ponownie. Dlaczego identyczna strzałka może dać dwa różne wyniki porównania w tym samym stanie planszy?

D3. Przy legendzie I zaproponuj osobne oznaczenia A i B, dokładnie opisujące zakres obu operacji. Czy nowe oznaczenia ustanawiają nowe reguły? Odpowiedz dla Y zajęte i Y wolne z typem K.

D4. Wersja archiwalna pokazuje samo zajęte Y i znak „→”. Brakuje metryki legendy. Wypisz oba możliwe znaczenia oraz ich relację do jawnej reguły. Nie traktuj zgodności drugiego odczytania jako dowodu pochodzenia legendy.

D5. Zastosowano dwie identyczne kopie znaku „→” przy Y, obie z legendą I. Czy liczba kopii zmienia prawdziwość wskazówki dla zajętego Y? Czy zastąpienie jednej strzałki słowem „przypisz” bez warunku czyni ją zgodną z regułą?

D6. Napisz krótkie zawiadomienie do fikcyjnego archiwum, które zawiera możliwe operacje, stan pola, wersję legendy lub brak tej informacji oraz granicę twierdzenia. Nie zamieniaj napisu w automatyczny nakaz wykonania czynności.

## Powtórka interaktywna i źródła

[Pakiet H5P](../h5p/71_1_praktyka_mozliwosc_i_sygnal.h5p) zawiera cztery hotspoty, cztery progresywne plansze, autorski czteroklatkowy GIF bez pętli, alternatywę tekstową i trzy pytania z feedback. Wszystkie obrazy oryginalne. Struktura według lokalnego wzorca, statyczna kontrola manifestu, ZIP/CRC oraz klatek; bez importu do Moodle i bez testowania renderowania. Tekst i klucz stanowią pełną alternatywę bez animacji i bez zależności od koloru. [Zestaw 12 pytań samosprawdzenia](71_1_praktyka_mozliwosc_i_sygnal_samosprawdzenie.gift) stanowi odrębny materiał nieoceniany w formacie GIFT.

Źródła: [James J. Gibson, The Theory of Affordances, 1977/1979](https://www.uio.no/studier/emner/matnat/ifi/IN3220/h25/pensumliste/gibson_james_j_1977_1979_the_theory_of_affordances.pdf) (angielski, tekst źródłowy udostępniony przez Uniwersytet w Oslo); [Donald Norman, Signifiers, not affordances, 2008](https://jnd.org/signifiers-not-affordances/) (angielski, autor koncepcji w projektowaniu, publiczny tekst); [MIT, Lecture 3: Learnability](https://designftw.mit.edu/lectures/learnability/index.html) (angielski, rozróżnienie możliwości i wskazówki). Nie przenosimy tych teorii na rzeczywistą ocenę terapeutyczną, a papierowa reguła P, legendy i stany są własnymi przykładami.

Publiczne multimedia pomocnicze wyłącznie o pojęciu: [Signifiers or Affordances? — Intro to the Design of Everyday Things, ok. 2015](https://www.youtube.com/watch?v=qbS-V2bWQjg), EN, kurs edukacyjny, autor wykładu niepotwierdzony w metadanych; [Rati Agarwal i Harshita Gupta, Affordances and Signifiers, GeekSpeak, ok. 2022](https://www.youtube.com/watch?v=uIJe7xQjA_I), EN, Indie; [RWTH Aachen, Videos: Designing Interactive Systems I, 2017/18, sekcja Gestalt Laws, Information Content, Visibility, Affordances, Signifiers and Conceptual Model](https://hci.rwth-aachen.de/dis-videos), EN, Niemcy, publiczny katalog nagrań. Z metadanych sprawdzonych 27.12.2026 nie wynika potwierdzona licencja ponownego użycia nagrań; nie odtwarzano ani nie kopiowano materiałów. Nie realizujemy tamtych projektów. Nie użyto cudzych grafik, muzyki ani fragmentów wykładów.
