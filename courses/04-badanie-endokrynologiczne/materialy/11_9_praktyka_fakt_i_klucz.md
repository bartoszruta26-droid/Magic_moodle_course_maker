# 11.9 · Jedna informacja, właściwe miejsce: zależności i anomalie zapisu

## 🎯 Samodzielna praktyka formująca, bez oceny

W module 11.9 integracja danych wymaga rozpoznania tego, do jakiej jednostki informacji należy konkretna właściwość. Dzisiejszy materiał ćwiczy model relacyjny na papierowym katalogu wystawy lamp i plansz. Nie zawiera danych medycznych, systemów operacyjnych, danych osobowych, zasad wykonywania badań, modelu diagnostycznego ani porad. Nie projektujemy rzeczywistej bazy medycznej. Karty są fikcyjne i mogą być analizowane bez komputera. Wystarczy kartka, ołówek i cztery kolory opcjonalnie.

Po ćwiczeniu potrafisz przypisać cechę do odpowiedniego klucza, uzasadnić rozdzielenie faktu o obiekcie od faktu o jego kategorii, rozpoznać trzy rodzaje anomalii, wskazać utratę informacji przy błędnym podziale i wyjaśnić ograniczenie wynikające z historii. To konkretna kompetencja w analizie jakości i interoperacyjności danych, a nie umiejętność obsługi oprogramowania. Nie używamy kodu ani zapytań do prawdziwych baz.

## 📘 Zależność zamiast przyzwyczajenia

Wyobraź sobie katalog, w którym każdy wpis oznacza użycie jednej planszy na jednym stanowisku ekspozycji. Plansza P1 nosi tytuł Most, P2 nosi tytuł Las. Stanowisko S1 znajduje się w sali A, S2 w sali B. Można je zapisać obok siebie w szerokiej tabeli. Jednak identyfikator planszy określa tytuł niezależnie od tego, na ilu stanowiskach pojawia się plansza. To zależność funkcyjna: jeżeli dwa wpisy dotyczą tego samego identyfikatora planszy, to zgodnie z regułą katalogu powinny mieć taki sam tytuł w tej samej wersji.

W zapisie papierowym oznaczamy P → T. P i T to nazwy kolumn, a strzałka oznacza regułę znaczeniową, nie następstwo w czasie. Zależność nie musi działać odwrotnie: dwie różne plansze mogą nazywać się Most. Podobnie nazwa sali może się powtarzać w wielu budynkach. Reguła obowiązuje tylko w zadeklarowanym katalogu i wersji. Nie odkrywa się jej ostatecznie na podstawie trzech przypadkowych wierszy. Można na podstawie zapisów znaleźć kontrprzykład, ale brak kontrprzykładu nie jest dowodem, że autor katalogu ustanowił daną regułę.

Klucz złożony (P,S) w naszym modelu określa pojedynczy wpis o pokazie danej planszy w danym stanowisku. Właściwość Forma, przyjmująca tekst lub piktogram, dotyczy konkretnego połączenia, nie samej planszy ani stanowiska. P → T oraz S → Sala to zależności częściowe względem klucza (P,S). Złożony klucz nie oznacza, że wszystkie informacje muszą zależeć od obu jego składowych.

Jeśli w tabeli zapisujemy także kod budynku i jego opis, reguła S → B oraz B → O tworzy zależność przechodnią od stanowiska do opisu budynku. Opis budynku nie jest osobną właściwością każdego stanowiska. Możemy zachować osobne karty plansz, stanowisk, budynków oraz pokazów. W idealnym modelu zmieniamy opis budynku w jednym miejscu. Jest to myślowy przykład zmniejszenia redundancji, a nie twierdzenie, że każda rzeczywista baza powinna mieć identyczną budowę.

### Trzy anomalie

* Aktualizacji: jeden fakt jest powtórzony na kilku kartach i poprawka dociera tylko do części z nich.
* Wstawiania: model pozwala wpisać obiekt dopiero wtedy, kiedy istnieje jego powiązanie z innym obiektem, chociaż obiekt istnieje niezależnie.
* Usuwania: usunięcie ostatniego powiązania usuwa przy okazji informację o obiekcie, który powinien pozostać w katalogu.

W uproszczonym przypadku pierwsza postać normalna rozdziela powtarzalne grupy pól i nie przechowuje list wielu wartości w pojedynczej komórce o jednym zadeklarowanym znaczeniu. Druga usuwa zależności niekluczowych atrybutów od właściwych części kluczy kandydujących. Trzecia ogranicza niepożądane zależności przechodnie, z formalnymi wyjątkami dotyczącymi atrybutów kluczowych. Tu stosujemy prosty przykład z jednym kluczem kandydującym w każdej relacji; nie jest to pełny wykład o wszystkich postaciach normalnych.

## 🧩 Rozwiązany przykład

| P | T | S | Sala | B | Opis B | Forma |
|---|---|---|---|---|---|---|
| P1 | Most | S1 | A | B1 | Jasny | tekst |
| P1 | Most | S2 | B | B1 | Jasny | piktogram |
| P2 | Las | S1 | A | B1 | Jasny | tekst |
| P3 | Port | S3 | C | B2 | Cichy | tekst |

Deklaracje katalogu: P określa T; S określa Salę i B; B określa Opis B; para P,S określa Formę. Każda para występuje najwyżej jeden raz. Chcemy zachować wszystkie fakty również wtedy, gdy żadna plansza nie jest aktualnie pokazywana.

Krok pierwszy: sprawdzamy, czy P sam określa każdy wpis. Nie, P1 występuje z dwoma stanowiskami. S także nie wystarcza: S1 występuje z P1 oraz P2. Para jest kluczem katalogu pokazów zgodnie z deklaracją, a nie tylko dlatego, że cztery widoczne pary są różne.

Krok drugi: tworzymy karty plansz: P1 Most, P2 Las, P3 Port. Powtórzenie tytułu w pierwszych dwóch wierszach nie oznacza dwóch niezależnych opisów. Karty stanowisk: S1 A B1, S2 B B1, S3 C B2. Karty budynków: B1 Jasny, B2 Cichy. Karty pokazów: P1 S1 tekst; P1 S2 piktogram; P2 S1 tekst; P3 S3 tekst. Każda karta zachowuje właściwy klucz.

Krok trzeci: odtwarzamy pierwotny wiersz P1 S2. Tytuł odczytujemy z karty P1, salę i kod budynku z S2, opis budynku z B1, formę z karty P1 S2. Wynik to Most, B, B1, Jasny, piktogram. Nie powstaje dodatkowe połączenie P2 S2, ponieważ lista faktycznych pokazów pozostaje odrębna. Sam fakt, że w obu tabelach występują odpowiednie identyfikatory, nie tworzy zdarzenia.

Krok czwarty: zmiana nazwy P1 na Wisła zmienia tylko kartę P1 w bieżącym katalogu. Zakończenie pokazu P3 S3 nie usuwa karty P3 ani S3, o ile deklarujemy ich samodzielny byt. Dodanie planszy P4 Zatoka nie wymaga wymyślenia stanowiska. Jeżeli chcemy odtworzyć dawny opis, potrzebujemy oddzielnej deklaracji wersji; prosta poprawka bieżącego katalogu nie wytwarza historii.

## 🗺️ Infografika i ćwiczenie interaktywne

[Własna statyczna mapa SVG](11_9_praktyka_fakt_i_klucz.svg) · [Interaktywna mapa H5P](../h5p/11_9_praktyka_fakt_i_klucz.h5p) · [Klucz do ćwiczeń](11_9_praktyka_fakt_i_klucz_klucz.md) · [Nieoceniane samosprawdzenie](11_9_praktyka_fakt_i_klucz_samosprawdzenie.gift).

```mermaid
flowchart TD
A["Zdefiniuj wpis"] --> B["P: tytuł planszy"]
A --> C["S: sala i B"]
C --> D["B: opis budynku"]
B --> E["P i S: forma pokazu"]
C --> E
E --> F["Odtwórz istniejący wpis"]
```

Alternatywa: najpierw ustal jednostkę wpisu. Właściwości planszy przypisz do P; cechy stanowiska do S; opis budynku do B; formę do pary P,S. Pierwotne wpisy odtwarzaj wyłącznie na podstawie zachowanych par. Cztery fazy GIF odsłaniają tę relację po jednym kroku. W H5P wybierz cztery pola mapy, przeczytaj informację zwrotną, przejrzyj nieruchome slajdy i odpowiedz na dwa pytania. Nie jest potrzebny dźwięk ani rozróżnianie kolorów. Tekst i SVG stanowią odpowiednik wszystkich etapów; nie musisz oglądać animacji. Brak testu importu i renderu w Moodle.

## 🧪 Stacje samodzielne

Na każdej stacji przygotuj krótki zapis reguły, wynik wynikający z fikcyjnych danych oraz ograniczenie. Nie używaj prawdziwych danych. Skup się na znaczeniu oznaczeń. Nie zaglądaj do klucza przed zapisaniem własnego rozwiązania. Można pracować indywidualnie lub w parach, bez podawania własnych informacji.

### 1 · Co faktycznie wyznacza tytuł?

Nowy katalog X deklaruje, że P1 ma tytuł Fala, P2 ma tytuł Fala, a P3 ma tytuł Lód. Stanowiska wynoszą S1, S2. Na kartach pokazów napisano P1 S1, P1 S2, P2 S2. W kopiowanych kartach tytuł P1 na drugim stanowisku omyłkowo zapisano jako Zatoka. W tym katalogu tytuł ustalono dla planszy, a nie dla stanowiska. Osoba analizująca mówi, że P1 ma dwie nazwy, ponieważ występuje w dwóch miejscach.

a) Podaj zależność wynikającą z deklaracji. Wyjaśnij, dlaczego odwrotna zależność nie zachodzi. b) Zapisz dwa wiersze będące kontrprzykładem dla spójnego zapisu. Nie zmieniaj reguły jedynie po to, aby usunąć konflikt. c) Wskaż, której karty zabrakłoby w katalogu plansz, jeśli zachowamy tylko pokazy. Narysuj tabelę plansz niezależną od wykazu pokazów. d) Napisz dwa zdania do autora danych: pierwsze o stwierdzonej rozbieżności, drugie o tym, czego nie wiesz. Nie wybieraj poprawnej nazwy tylko dlatego, że jedna wartość pojawia się częściej.

### 2 · Rozdzielenie klucza złożonego

W katalogu czytelni obiekt K i miejsce M określają wpis ekspozycji. K1 to Atlas, K2 to Folder, K3 to Mapa. M1 jest w pokoju R, M2 w pokoju Q. Karty zawierają: K1 M1 R Atlas forma A, K1 M2 Q Atlas forma B, K2 M1 R Folder forma C. Forma dotyczy każdej pary. Daty nie występują. Odrębne obiekty i miejsca mogą istnieć nawet bez pokazu.

a) Rozpisz trzy grupy kart: obiekty, miejsca i pokazy. Zaznacz klucz w nagłówku każdej z nich. b) Odtwórz wpis K1 M2. Czy można zrekonstruować K2 M2? Czy brak takiej pary dowodzi, że pokaz nie mógł istnieć poza zadeklarowanym katalogiem? c) Uczestnik proponuje osobną kartę formy dla K1. Uzasadnij, dlaczego to błędne. d) Dorysuj M3 w pokoju Z bez pokazu, a następnie wyjaśnij, jaką anomalię umożliwia pierwotna szeroka tabela.

### 3 · Przejście przez budynek

Stanowiska U1 i U2 należą do budynku B1, U3 do B2. B1 opisany został jako Zielony, B2 jako Jasny. Wszystkie stanowiska mają własne numery i oznaczenia: U1 R, U2 S, U3 T. Ktoś zmienił opis B1 na Szary tylko przy U2. Budynek i stanowisko to w tej chwili niezależne byty, a własność opisu budynku nie zależy od stanowiska.

a) Zapisz reguły U → B oraz B → O. Rozróżnij zależność przechodnią U → O od bezpośredniej U → oznaczenie stanowiska. b) Narysuj osobne karty. Nie interpretuj różnicy Zielony/Szary jako dwóch budynków; wskaż, że trzeba ustalić autorytatywną wersję. c) Odtwórz U1 i U2 pod warunkiem, że potwierdzono poprawkę na Szary. d) Czy istnienie osobnej tabeli budynków gwarantuje prawdziwość jej opisu? Odpowiedz na przykładzie błędnego wpisu, który jest spójny we wszystkich kopiach.

### 4 · Usunąć powiązanie czy obiekt?

Katalog przygotowano dla strojów papierowych. Obiekty O1 Romb, O2 Koło, O3 Trójkąt. Połączenia z miejscami to O1 M1, O1 M2 i O2 M1; brak pokazu O3 nie oznacza braku karty obiektu. Prowadzący planuje trzy operacje w modelu: zmiana tytułu O1 na Diament, usunięcie pokazu O2 M1, dodanie O4 Kwadrat bez miejsca. W szerokiej tabeli tytuł występuje przy każdej parze.

a) Wyjaśnij osobno ryzyko każdej operacji. b) Rozpisz stan kart obiektów i pokazów po tych zmianach. c) Ktoś chce usunąć O2 z kart obiektów, gdy nie ma już powiązania. Podaj informację, której w deklaracji jeszcze brakuje, aby uzasadnić taką decyzję. d) Wskaż na czym polega różnica między brakiem aktywnego pokazu i usunięciem obiektu z katalogu.

### 5 · Podział, który tworzy nowe fakty

Mamy cztery karty i trzy faktyczne pokazy: P1 A, P1 B, P2 A. Forma pokazu jest zapisana jako F1 dla P1 A, F2 dla P1 B, F2 dla P2 A. Osoba porządkująca dane tworzy niezależne listy P1 i P2 oraz A i B, a osobno listę F1 i F2. Następnie przypisuje każdej planszy każde miejsce oraz obie formy. Dwa katalogi mają więc identyczne listy identyfikatorów, jednak różną treść.

a) Wypisz co najmniej trzy dodatkowe nieudokumentowane trójki P,M,F. b) Zachowaj prawidłowe karty pokazów i wykaż powiązanie każdej formy z właściwą parą. c) Wyjaśnij, dlaczego sama wiedza, że F2 wystąpiła przy dwóch różnych wpisach, nie odtwarza tych wpisów. d) Zaproponuj słowną regułę kontroli, która w modelu papierowym nie tworzy nowych powiązań podczas rekonstrukcji. Nie postuluj wdrożenia informatycznego.

### 6 · Bieżąca nazwa i historia

Pierwotna wersja V1 zawiera P1 Most, P2 Las, następna V2 zawiera P1 Wisła, P2 Las. Pokaz P1 M1 F1 miał miejsce w wersji V1; pokaz P1 M2 F2 w V2. W modelu historia nazw jest istotna dla odtworzenia dawnych plakietek. Ktoś utrzymuje wyłącznie kartę P1 Wisła i twierdzi, że obie dawne plakietki mają nazwę Wisła. Inna osoba przechowuje listę Most, Wisła, lecz bez wersji.

a) Rozszerz klucz karty historycznej o wersję. Podaj wszystkie znane pary P,V i odpowiadające tytuły. b) Zrekonstruuj obie plakietki P1, zachowując wersję. c) Wyjaśnij, dlaczego sama lista nazw nie odtwarza historii. d) Jeśli przy P1 M3 nie zapisano wersji, napisz dopuszczalne wnioski. Nie wstawiaj obecnej nazwy automatycznie jako historycznej. Ustal, czy jedna reguła P → T może obowiązywać w obu wersjach łącznie bez doprecyzowania.

## 📚 Źródła i materiały

- [IBM, Normalization in database design](https://www.ibm.com/docs/en/db2-for-zos/13.0.0?topic=modeling-normalization-in-database-design), EN, dokumentacja pierwotna, dostęp publiczny, bez przypisywania licencji grafik.
- [IBM, What Is Database Normalization?](https://www.ibm.com/think/topics/database-normalization), EN, objaśnienie zależności i anomalii; publiczna strona. Zasady wykorzystano jako kontekst teoretyczny, przykłady są autorskie.
- [Jörg Endrullis, Database Tutorial 6a](https://www.youtube.com/watch?v=JjwfdVddXWU), VU Amsterdam, Niderlandy, EN, 18.04.2020, wprowadzenie postaci normalnych.
- [Jörg Endrullis, Database Tutorial 6b](https://www.youtube.com/watch?v=tfRJvVd-nGE), VU Amsterdam, EN, 18.04.2020, zależności funkcyjne.
- [Jörg Endrullis, Database Tutorial 6i](https://www.youtube.com/watch?v=lajZZZu-ulA), VU Amsterdam, EN, 18.04.2020, trzecia postać normalna.
- [Jörg Endrullis, Database Tutorial 6d](https://www.youtube.com/watch?v=nA4ADdUW2vE), VU Amsterdam, EN, 18.04.2020, zbiory zależności.

Sprawdzono publiczne metadane, nie nagrania; licencji ponownego użycia nie potwierdzono, niczego nie kopiowano. W tym przebiegu nie potwierdzono równie trafnych materiałów PL/CZ/SK/RU/ZH/JA. Diagramy i wszystkie dane wystawy są oryginalne. Literatura informatyczna wspiera rozumienie informacji, nie zastępuje wymogów ochrony danych i specjalistycznej walidacji.
