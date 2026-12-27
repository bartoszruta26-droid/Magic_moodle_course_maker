# 🧩 6.9 — Para symboli i reguła oznaczenia: kiedy wygląd nie identyfikuje zapisu

**Praktyka formująca, nieoceniana.** Cel: odróżnić zapis dwóch symboli od wyniku działania jawnej reguły oraz uzasadnić, dlaczego identyczny widoczny znak nie musi identyfikować tego samego zapisu. Materiał należy do tematu 6.9 jako ćwiczenie z pojęć genetyki ogólnej. Nie zawiera danych, nazw wariantów klinicznych, prawdopodobieństw dotyczących rodzin, rozpoznawania, badań, postępowania ani porad genetycznych. Wszystkie karty i reguły są fikcyjną grą drukarską. Nie przenosimy wniosku z gry na człowieka.

## 📖 Słownik objaśniający

W genetyce ogólnej allel oznacza jedną z alternatywnych wersji sekwencji w określonym miejscu genomu. Genotyp określa konfigurację wariantów, natomiast fenotyp dotyczy obserwowalnych cech, na które mogą wpływać również inne uwarunkowania i otoczenie. Te pojęcia nie są synonimami. Z tego rozróżnienia wynika ważne ograniczenie rozumowania: opis obserwacji nie stanowi jednoznacznego odtworzenia informacji, która mogła się do niej przyczynić. Pojęcie dominacji opisuje relację w określonym modelu ekspresji, a nie stopień wartości, siłę charakteru albo częstość występowania. Nie zakładamy, że każdy rzeczywisty przypadek zachowuje się jak prosty model.

Nasza pracownia składa się z zamkniętych kopert, zawierających dwa żetony P albo Q. Drukarka na zewnątrz umieszcza znaczek X, Y lub Z. Nie jest to model molekularny ani symulator dziedziczenia. P i Q nie są wariantami genów. Koperty nie mają właścicieli, nie reprezentują osób, nie obejmują rodzin. Ćwiczymy wyłącznie czytanie przypisania klasy wejściowej do znaku wyjściowego oraz ostrożne odwracanie takiego przypisania.

| symbol | rola w grze | na co uważać |
|---|---|---|
| PP, PQ, QQ | para żetonów, w której kolejność nie ma znaczenia | PQ i QP są jedną klasą, nie dwiema |
| R1 | instrukcja drukarki: PP→X, PQ→X, QQ→Y | X może mieć dwa różne wejścia |
| R2 | instrukcja drukarki: PP→X, PQ→Z, QQ→Y | każda klasa ma własny znak |
| R3 | instrukcja z dwiema wersjami: w sali A jak R1, w sali B jak R2 | znajomość znaku nie zastępuje znajomości sali |
| ? | brak informacji o określonym polu | nie oznacza Q, nie oznacza braku koperty |

Wyobraź sobie magazyn, w którym wszystkie koperty są opatrzone numerami identyfikacyjnymi. W osobnej książce istnieje zapis zawartości. Druga książka pokazuje znak drukarki. Trzecia określa instrukcję obowiązującą w danym dniu. Ich połączenie może pozwolić wykazać spójność, ale nie można po prostu przekopiować pola z jednej książki do innej. Symbol X na kopercie pozostaje obserwowanym znakiem, nawet jeśli instrukcja pozwala wykluczyć jedną z klas wejścia.

![Autorska infografika: PP i PQ prowadzą do X według R1, trzy osobne znaki według R2; ustalenie kontekstu przed odwróceniem reguły.](6_9_praktyka_para_i_regula.svg)

```mermaid
flowchart TD
    A["Para żetonów PP, PQ lub QQ"] --> B["Reguła R1 albo R2"]
    B --> C["Obserwowalny znak X, Y lub Z"]
    C --> D["Czy reguła i kontekst są znane?"]
    D -->|Tak| E["Zbiór zgodnych par"]
    D -->|Nie| F["Zachowaj warianty możliwych wyjaśnień"]
    E --> G["Zapisz zakres, nie zgaduj zawartości"]
```

Alternatywa: najpierw para i instrukcja, potem znak. W drugim kierunku od znaku i instrukcji wyznaczamy zbiór par, a nie zawsze jedną parę. Gdy instrukcji brak, rozpatrujemy zgodne warianty i wyjaśniamy, czego jeszcze nie wiadomo. Nie wykonujemy żadnej czynności wobec osoby.

## 🔎 Przykład rozwiązany krok po kroku

W katalogu drukarni istnieją koperty K1, K2, K3. Dla K1 zapisano PP, dla K2 zapisano PQ, a dla K3 zapisano QQ. Wszystkie przeszły przez drukarkę według R1. Uczestniczka ma przygotować trzy etykiety, a następnie zamknąć książkę wejścia i odczytać wyłącznie etykiety.

1. Przepisuje identyfikatory oraz klasy, bez zamiany PQ na PP. Uznaje, że kolejność dwóch liter w kopercie nie jest cechą gry. Zapisuje instrukcję R1.
2. Stosuje tabelę przypisania. K1 ma X, K2 ma X, K3 ma Y. Zauważa, że zgodność znaków K1 oraz K2 nie jest zgodnością klas.
3. Ukrywa kolumnę wejścia. Dla X zapisuje zbiór {PP, PQ}, dla Y zbiór {QQ}. Nie używa częstości występowania kopert w katalogu do zgadywania zawartości konkretnej koperty.
4. Przełącza instrukcję na R2 bez zmiany zawartości. K1 ma X, K2 ma Z, K3 ma Y. To zmiana wyniku reguły dla K2, a nie dowód zmiany pary.
5. Udostępnia odbiorcy dwie tabele z numerem wersji. Podpisuje, że wpis Z byłby sprzeczny z R1 i trzema znanymi klasami, ale zgodny z R2. Gdy nie zna wersji, wymaga wyjaśnienia kontekstu, zamiast przepisywać Z jako Y.

Wynik jest sprawdzalny: druga osoba może odtworzyć wszystkie znaki, korzystając z identyfikatorów i tej samej instrukcji. Ograniczenie przykładu: nie rozważa on mechanizmów biologicznych ani stopnia wpływu konkretnej cechy na funkcjonowanie. Podobieństwo słownika genetyki nie uprawnia do utożsamienia znaczków z cechą zdrowotną.

## 📝 Pracownia samodzielna (pięć stacji)

Przygotuj kartkę lub pustą tabelę tekstową. Wypisz osobno kolumny ID, para, reguła, kontekst, znak, zbiór zgodnych par i uzasadnienie. Nie otwieraj klucza przed ukończeniem pierwszej próby. Każda stacja zawiera cztery polecenia. Nie losujesz i nie wykonujesz żadnego eksperymentu biologicznego. Jeżeli nie chcesz rysować, odpowiedz numerowanymi listami. Tam gdzie pole jest nieznane, użyj znaku zapytania i nazwij konkretne pole. Nie dopisuj brakującej informacji do źródłowej tabeli.

### Stacja A. Ta sama etykieta, dwie koperty

| ID | para | reguła | znak |
|---|---|---|---|
| A1 | PQ | R1 | ? |
| A2 | QP | R1 | ? |
| A3 | PP | R1 | ? |
| A4 | QQ | R1 | ? |
| A5 | ? | R1 | X |

A1. Uzupełnij cztery znaki i znormalizuj jedynie zapis QP. Zachowaj ID oraz oddzielnie zaznacz, że normalizacja nie zmieniła zawartości koperty. 
A2. Zbuduj podział tabeli na grupy według par oraz według znaków. Wypisz każdą grupę jako listę numerów. Uwzględnij A5 w grupie znaków, ale nie przypisuj jej jeszcze do jednej grupy par.
A3. Dla A5 podaj wszystkie dopuszczalne pary w R1. Uzasadnij wykluczenie pozostałej klasy przez podstawienie do reguły. Zapisz przykładową informację, która pozwoliłaby rozróżnić pozostałe pary w grze.
A4. Oceń wypowiedź redaktora „A1 i A3 mają ten sam znak, czyli są identycznymi kopertami”. Rozdziel identyfikator, klasę wejściową i klasę wynikową. Napisz poprawiony podpis pod wspólną ilustracją, który nie utraci żadnego z tych rozróżnień.

Spotkasz tu dwa rodzaje równości: identyczny zapis po normalizacji oraz równy wynik instrukcji. W odpowiedzi nie wystarczy powiedzieć, że wszystko jest podobne. Należy określić, względem której kolumny dokonujesz porównania.

### Stacja B. Zmiana legendy bez zmiany materiału

Katalog drukarni B zawiera cztery koperty. W pierwszej edycji wszystkie wydrukowano według R1, w drugiej według R2. Zawartości i numery pozostają te same.

| ID | para | edycja 1 | edycja 2 |
|---|---|---|---|
| B1 | QQ | ? | ? |
| B2 | PQ | ? | ? |
| B3 | PP | ? | ? |
| B4 | PQ | ? | ? |

B1. Wypełnij obie kolumny. Sporządź listę wszystkich ID, dla których zmienił się znak, oraz listę tych, które pozostały niezmienione. Nie podmieniaj numeru wersji.
B2. Przygotuj tabelę przejść X→X, X→Z, Y→Y, a następnie przypisz do niej odpowiednie identyfikatory. Wyjaśnij różnicę między przejściem znaku a przejściem klasy wejściowej.
B3. Otrzymujesz osobny wycinek „B4, X”. Bez wersji dokumentu wypisz dopuszczalne pary wycinka, gdy nie korzystasz z księgi zawartości. Następnie uwzględnij znaną parę PQ katalogu B i określ, która edycja może wyjaśnić ten wycinek.
B4. Opracuj informację dla odbiorcy, który porównał dwie tabele i napisał, że koperty B2 oraz B4 zmieniły skład. Wykorzystaj obie kolumny i podaj dowód, nie poprzestając na zaprzeczeniu. Rozważ również, czy brak różnicy znaku B1 dowodzi niezmienności instrukcji.

W tej stacji przyczyną zmiany znaku jest wyłącznie instrukcja. W pracy z niepełnym opisem nie należy z góry zakładać, że dowolna różnica ma właśnie tę przyczynę; dopuszczalny wniosek wynika z warunków zadania.

### Stacja C. Kontekst jest częścią reguły

R3 używa w sali A tabeli R1, a w sali B tabeli R2. Istnieją dwa identyczne wydruki katalogu, ale nie wszystkie pozycje mają zachowaną nazwę sali.

| ID | para | sala | znak |
|---|---|---|---|
| C1 | PP | B | ? |
| C2 | PQ | A | ? |
| C3 | PQ | B | ? |
| C4 | ? | ? | Z |
| C5 | ? | ? | X |
| C6 | QQ | ? | Y |

C1. Uzupełnij znaki C1–C3. Wskaż parę wierszy z identycznym wejściem, ale odmiennym kontekstem i wynikiem.
C2. Dla C4 wypisz zgodne pary oraz sale. Porównaj możliwość w sali A i B, a następnie sformułuj jedną odpowiedź złożoną: para oraz sala.
C3. Dla C5 wypisz wszystkie dopuszczalne kombinacje (para, sala). Nie ograniczaj się do zbioru samych par, bo jedna para może pojawić się w dwóch salach.
C4. Dla C6 zaproponuj dwa różne kompletne rekordy, oba zgodne z posiadanymi danymi. Napisz, dlaczego znak Y razem z QQ nie wystarcza do ustalenia sali. Zaproponuj dodatkową informację z archiwum, która jest niezależna od znaku drukarki.

Nie opisuj sali jako środowiska życia ani żetonów jako cech osoby. Sala oznacza tutaj wyłącznie nazwę wariantu instrukcji w fikcyjnej tablicy. Celem jest prześledzenie warunkowego przypisania, nie wyjaśnianie zjawiska rzeczywistego.

### Stacja D. Niespójność i niewiedza

| ID | para | reguła | znak |
|---|---|---|---|
| D1 | PQ | R1 | Z |
| D2 | ? | R2 | X |
| D3 | QQ | ? | Y |
| D4 | PP | R2 | X |
| D5 | ? | R1 | Y |
| D6 | ? | R1 | Z |

D1. Podziel wiersze na kompletne zgodne, kompletne sprzeczne oraz niekompletne. W trzeciej kategorii rozróżnij te, które mają co najmniej jedno uzupełnienie zgodne z tabelą, i te, które takiego uzupełnienia nie mają. 
D2. Dla D1 wskaż co najmniej dwa różne sposoby, w jakie wpisy mogłyby stać się spójne, bez rozstrzygania, który wpis jest rzeczywiście błędny. Podaj, czego należałoby dowiedzieć się z książki zawartości oraz książki instrukcji.
D3. Dla D2 i D5 podaj jedyne zgodne pary z odpowiednimi uzasadnieniami. Zachowaj rozróżnienie między logicznie wyprowadzoną możliwością a niezależnym pierwotnym zapisem zawartości. Zaproponuj oznaczenie obu statusów w tabeli.
D4. Dla D6 opracuj notatkę o niezgodności. Uzasadnij, dlaczego nie wolno po prostu wstawić PQ, a następnie na własnej kopii pokazać, jaka dodatkowa informacja pozwoliłaby wyjaśnić konflikt. Zachowaj oryginalny znak Z i oryginalny brak pary.

Samo wypełnienie pustego pola nie naprawia konfliktu. W tym ćwiczeniu sprawdzasz istnienie zgodnego uzupełnienia; nie masz dostępu do wydruku i nie masz podstaw do zmiany pierwotnego wpisu.

### Stacja E. Zaprojektuj własny kontrprzykład

Prowadzisz wystawę edukacyjną o języku opisów. Dwie drukarnie używają tych samych trzech klas par i trzech znaków, ale ich legendy są różne. Drukarnia E1 stosuje R1. Drukarnia E2 ma mieć instrukcję R4, wymyśloną przez Ciebie. Nie wolno zmieniać tabeli R1 ani wprowadzać nowych żetonów. 

E1. Zbuduj R4 tak, żeby każda para otrzymywała dokładnie jeden znak, a jednak Y mógł pochodzić z dwóch różnych par. Upewnij się, że nie powtórzysz R1 ani R2. Wypisz trzy wiersze kompletnej instrukcji.
E2. Wymyśl trzy koperty E01–E03, po jednej z każdej klasy. Oblicz znaki dla obu drukarni i znajdź co najmniej jeden numer, dla którego wynik różni się mimo identycznego wejścia.
E3. Wybierz jedną etykietę z R4 i ukryj jej parę. Jeżeli wybrano Y, pokaż dwa różne zgodne rekordy. Jeżeli wybrano inny znak, podaj jego zbiór odwrotny, a potem wykonaj drugi przykład dla Y. Zapisz zarówno znak, jak i numer reguły.
E4. Przygotuj podpis pod wystawą: dwa zdania o modelu i jedno o jego ograniczeniu. Podaj własny przykład zdania nieuprawnionego, które sugerowałoby identyczność zawartości na podstawie wspólnego znaku lub stosowanie gry w doborze działań wobec osoby. Wyjaśnij, dlaczego nie powinno być na wystawie.

Własny projekt nie jest oceniany według zgodności z jedną jedyną tabelą z klucza. Musi natomiast spełniać warunki konstrukcyjne i umożliwiać niezależne odtworzenie przykładu. Jeśli Twoje R4 jest inne niż wzorcowe, podstaw każdą z trzech klas i sprawdź, czy Y rzeczywiście ma dwa możliwe wejścia.

## 🎬 Materiały uzupełniające

* [NHGRI – Allele](https://www.genome.gov/genetics-glossary/Allele), [Genotype](https://www.genome.gov/genetics-glossary/genotype?id=93), [Phenotype](https://www.genome.gov/genetics-glossary/Phenotype): słownik instytutu NIH, angielski, strony aktualizowane w 2026 r.; definicje pojęć ogólnych. Nie przenosimy ich przykładów zdrowotnych do kart gry.
* [OpenStax Biology, 12.3 Laws of Inheritance](https://openstax.org/books/biology/pages/12-3-laws-of-inheritance), Rice University, EN, podręcznik otwarty, wydanie online; część o historycznym modelu segregacji, zakres wykraczający poza grę. Nie korzystamy z opisów technik.
* [Pi-stacja Biologia, Dziedziczenie cech #5](https://www.youtube.com/watch?v=Frt8HOWKAlg), PL, ok. 2022, film o słowniku; opis deklaruje CC BY-NC-SA 4.0 z ograniczeniami dotyczącymi elementów. Jedynie odsyłacz.
* [Česká televize, Mendelovy objevy principů dědičnosti](https://edu.ceskatelevize.cz/video/7475-mendelovy-objevy-principu-dedicnosti), CZ, materiał edukacyjny o historycznych pojęciach i roli matematyki, data niepotwierdzona.
* [Česká televize, Gregor Johann Mendel](https://edu.ceskatelevize.cz/video/13859-gregor-johann-mendel), CZ, krótki materiał biograficzny, data niepotwierdzona. Do kontekstu historycznego, nie jako źródło zastosowań klinicznych.

Linki i opisy sprawdzone w wynikach wyszukiwania 27.12.2026, odtwarzanie filmów, pełne treści i prawa do ponownego użycia niepotwierdzone. Nie skopiowano filmu, dźwięku ani grafiki; infografika jest własna. Pakiet H5P jest wersją dydaktyczną z 4 punktami odkrywania, 4 fazami, autorską animacją i trzema pytaniami. Pełny odpowiednik tekstowy powyżej. Nie potwierdzono renderu/importu w Moodle. Przed wykorzystaniem w nauczaniu wymagana recenzja dydaktyczna.

Po pracy otwórz [klucz](6_9_praktyka_para_i_regula_klucz.md), a następnie [samosprawdzenie](6_9_praktyka_para_i_regula_samosprawdzenie.md).