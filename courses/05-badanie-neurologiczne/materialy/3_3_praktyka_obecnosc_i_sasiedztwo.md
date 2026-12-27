# 👁️ 3.3 — Obecność, rozpoznawalność w izolacji i sąsiedztwo

**Samodzielna praktyka formująca, nieoceniana.** Powiązanie z tematem 3.3: rozumienie różnicy między rodzajami informacji o widzeniu. Ćwiczenie dotyczy wyłącznie statycznych fikcyjnych kart inwentarzowych i z góry zdefiniowanych tablic symbolicznej usługi katalogowej. Nie jest badaniem wzroku, nie wymaga patrzenia na bodźce, rozpoznawania ciasno rozmieszczonych znaków, prób z uczestnikami, pomiarów, danych klinicznych ani rzeczywistych obrazów. Nie opisuje progów, kryteriów diagnostycznych, parametrów aparatury lub zaleceń. Wszystkie potrzebne informacje podano również słownie.

## 📖 Zagadnienie teoretyczne

Widzenie obejmuje więcej niż wykrywanie obecności elementu. Dostrzeżenie, że coś znajduje się w jakiejś przestrzeni, oraz rozpoznanie, czym jest konkretny przedmiot, są różnymi rodzajami zadania poznawczego. W badaniach nad percepcją termin *visual crowding*, nazywany zagęszczeniem percepcyjnym lub efektem stłoczenia, odnosi się do trudności z identyfikowaniem elementu w sąsiedztwie innych elementów, mimo że pojedynczy element może być rozpoznawalny w izolacji. Pelli i Tillman (2008) oraz Levi (2008) rozważają odróżnienie tej trudności od zwykłego ograniczenia rozdzielczości lub maskowania. Literatura dyskutuje mechanizmy, w tym łączenie cech, grupowanie oraz różne poziomy przetwarzania. Nie wszystko wyjaśnia jedna prosta reguła. W tym ćwiczeniu nie odtwarzamy eksperymentów ani nie symulujemy percepcji człowieka.

W poprzednich praktykach mogło pojawić się domknięcie konturu, maska i alias albo kolejność symboli. Domknięcie dotyczy możliwości interpretowania niepełnej formy jako całości. Maska w ćwiczeniu o ciągach wyłącza jawne indeksy z reprezentacji. W naszej nowej praktyce wszystkie elementy w modelu są obecne, nic nie zostaje fizycznie przykryte, a identyfikator celu jest jawny. Badamy określone w zadaniu pogorszenie rodzaju informacji zwracanej przez umowny katalog przy zmienionym otoczeniu. Nie rekonstruujemy konturów i nie mierzymy widzenia: uczymy się odróżniać warunek izolacji i obecności sąsiedztwa od warunku związanego z samym obiektem.

Wprowadzamy trzy osobne pola odpowiedzi modelu: E oznacza potwierdzoną obecność szukanego elementu, R oznacza niezależne rozpoznanie jego identyfikatora, a U oznacza informację zbiorczą, która może obejmować cel i inne elementy. Nie są to skale kliniczne. To jawnie określone rodzaje wyniku fikcyjnego katalogu. Znak „?” oznacza, że danej odpowiedzi w ogóle nie podano, nie że jest przecząca. Liczby w tabelach są umownymi etykietami wariantów. Na planszach nie ma rzeczywistych wartości odstępu czy rozmiaru. Pojęcia „blisko” i „daleko” są nazwami wariantów zapisanymi tekstowo, nie konkretnymi odległościami. Nie wyznaczamy progu pomiędzy nimi.

| Pole | Co oznacza w modelu |
|---|---|
| T | Tożsamość zadanego celu w pełnym katalogu. |
| M | Wersja wyglądu celu, np. M1 lub M2. |
| S | Wersja otoczenia, np. izolacja, sąsiad bliski albo odległy. |
| E | Czy model potwierdził obecność celu. |
| R | Czy model zwrócił konkretny identyfikator celu. |
| U | Czy podano opis grupy, bez przypisania cech pojedynczemu elementowi. |

Tożsamość T w danych źródłowych nie zmienia się przez samą zmianę kontekstu. Wersja M może ulec zmianie, ale wtedy nie wolno utożsamiać porównania z porównaniem jednego niezmienionego elementu. Otoczenie S jest odrębnym polem. Jeżeli w jednej parze porównań M i S zmieniają się jednocześnie, na podstawie tych kart nie rozstrzygamy, z którą zmianą współwystępuje inny wynik. To nie jest badanie przyczynowe, tylko lektura gotowych wariantów. Jeżeli nie ma wyniku dla izolowanego celu, nie można wnioskować, że był on wcześniej rozpoznawalny.

![Cztery odrębne pola informacji: niezmieniony cel, wariant otoczenia, obecność E i identyfikacja R.](3_3_praktyka_obecnosc_i_sasiedztwo.svg)

```mermaid
flowchart TD
    A["📄 Cel T i wersja M"] --> B["S: jawne otoczenie"]
    B --> C["E: obecność"]
    B --> D["R: konkretna tożsamość"]
    B --> F["U: opis zbiorczy"]
    C --> G["Wniosek tylko z zapisanych pól"]
    D --> G
    F --> G
```

Alternatywa: najpierw ustalamy identyczność celu i wersję jego wyglądu; dalej odczytujemy otoczenie. Obecność, rozpoznanie i opis zbiorczy są trzema oddzielnymi polami. Wniosek ograniczamy do zapisanych informacji. Nie trzeba oglądać żadnych układów drobnych znaków.

## 📝 Przykład rozwiązany

Źródłowy katalog mówi, że jedynym celem jest kartka T o identyfikatorze A i wersji wyglądu M1. W zestawie z trzema opisami umowna usługa zwraca:
| Opis | T | M | S | E | R | U |
|---|---|---|---|---|---|---|
| I | A | M1 | izolacja | tak | A | brak |
| B | A | M1 | sąsiedztwo B | tak | nieustalony | opis grupy G |
| D | A | M1 | sąsiedztwo D | tak | A | brak |

W I i D mamy identyfikator A. W B obecność jest potwierdzona, ale nie ma niezależnie ustalonej tożsamości w zwróconym widoku. W podręcznym raporcie źródłowa tożsamość jest nadal A; inaczej mówiąc, brak rozpoznania w B nie oznacza zniknięcia albo zmiany przedmiotu. W B opis grupy G nie zastępuje niezależnego rozpoznania. M1 jest identyczne we wszystkich kartach, więc różnica zwróconej informacji współwystępuje w tym fikcyjnym zestawie ze zmianą S. Nie przeprowadzano żadnej obserwacji wzrokowej, nie ustalono progu, nie wykazano mechanizmu biologicznego. Wyłącznie ta różnica jest ilustracją pojęciowego rozróżnienia zaczerpniętego z literatury.

Gdyby w opisie D zmieniono M1 na M2, porównanie B i D dotyczyłoby dwóch pól jednocześnie. W takim rozszerzonym modelu nie przypiszemy różnicy wyłącznie do otoczenia na podstawie samej pary. Gdyby nie podano I, nie mielibyśmy potwierdzonego rozpoznania izolowanego. Zapamiętaj te granice, nie wynik „tak” lub „nie” sam w sobie.

## 🗂️ Stacja 1. Obecność a tożsamość

Wszystkie opisy dotyczą kartki L. Wersja wyglądu M1, katalog źródłowy ustala L. C1: izolacja, E tak, R L. C2: sąsiedztwo B, E tak, R nieustalony. C3: sąsiedztwo D, E tak, R L. C4: sąsiedztwo B, E ?, R ?. Sporządź osobny opis każdego wyniku. Wskaż parę dobrze ilustrującą różnicę między potwierdzoną obecnością a utratą określonej tożsamości zwróconej przez katalog. Wskaż, której karty nie wolno traktować jako kolejnego przykładu potwierdzonej obecności bez rozpoznania. Wyjaśnij różnicę między brakiem identyfikacji i brakiem danych o identyfikacji.

## 🔎 Stacja 2. Rozmiar jako cecha, otoczenie jako warunek

W fikcyjnym zapisie M1 oznacza wersję małej oprawy, M2 większą oprawę tego samego katalogowego wzoru. To jedynie nazwy wariantów, bez wartości, miar i parametrów. Otoczenie zapisano jako I lub B. Dane:
| Wersja | I: wynik R | B: wynik R |
|---|---|---|
| M1 | A | nieustalony |
| M2 | A | nieustalony |

W każdej karcie obecność E jest potwierdzona. Porównaj M1 I z M1 B, M2 I z M2 B oraz M1 I z M2 I. Podaj, co w tych danych uległo zmianie, a co pozostało takie samo. Czy w tym fikcyjnym modelu zmiana M w otoczeniu B przywróciła identyfikator? Czy dane uzasadniają ogólne twierdzenie o wpływie rozmiaru na prawdziwe widzenie? Następnie zaproponuj przeciwną fikcyjną tabelę, w której zmiana M w B współwystępuje ze zmianą R, ale tak, aby liczba obecnych elementów pozostała niezmieniona.

## 🧩 Stacja 3. Dwa pola zmieniają się jednocześnie

Tabelę T zawężono do dwóch kart: P1 – M1, S I, R A; P2 – M2, S B, R nieustalony. E tak w obu. Danych o M1 w B albo M2 w I nie podano. Wymień dwa fikcyjne uzupełnienia tabeli, które dają odmienne interpretacje tej samej pary P1 i P2. Jedno uzupełnienie może pokazywać, że przy identycznej M1 wynik zmieniał się razem z S. Drugie może pokazywać, że przy identycznym S I wynik zmieniał się razem z M. Nie wybieraj żadnego uzupełnienia jako faktu. Wskaż, których dwóch pól brakuje do uzasadnionego porównania opisu modelowego. Wyjaśnij, dlaczego komplet czterech komórek również sam przez się nie dowodzi rzeczywistej przyczynowości.

## 🔄 Stacja 4. Opis zbiorczy i indywidualny

Katalog źródłowy zawiera cel A i sąsiada B. Wersja z izolowanym A zawiera E tak, R A. Umowny opis grupy dwóch elementów G1 mówi „w grupie są A i B”, E dla celu tak, R dla celu nieustalony. Drugi opis grupy G2 podaje E tak, R B, mimo że źródłowy cel jest nadal A. Trzeci zawiera E tak, R nieustalony, U ?. 
Rozróżnij informację o zbiorze, odpowiedź przypisaną konkretnemu celowi i nieobecny opis grupy. Kiedy można stwierdzić, że model zwrócił niezgodny identyfikator? Kiedy model po prostu nie zwrócił identyfikatora? Czy z G1 można poprawnie odtworzyć przyporządkowanie każdej cechy do celu? Nie używaj pojęcia pomyłki ludzkiej. To wyłącznie porównanie umownych wpisów.

## 🧰 Stacja 5. Równa liczba elementów, inna informacja

Opis S1 mówi o celu A oraz dwóch sąsiadach o identyfikatorach B i C. Sąsiedztwo oznaczono jako typ U1. E tak, R nieustalony. Opis S2 ma identyczną liczbę elementów, te same identyfikatory źródłowe i wersję M, lecz typ otoczenia U2; E tak, R A. Nie podano, jakie dokładnie właściwości różnią typy U1 i U2.
Wyjaśnij, dlaczego liczba sąsiadów nie rozstrzyga tutaj o R. Wskaż, co wiemy z tabeli, a czego nie wiemy o typach U1 i U2. Sporządź dwa możliwe opisy różnic otoczenia bez użycia realnych miar (np. relacja typu podobieństwa opisu lub wersji układu), które pozostają jedynie hipotezami. Nie twierdź, że podobieństwo jest dowiedzioną przyczyną. Zapisz krótki wniosek bez porady o wyglądzie materiałów rzeczywistych.

## 🎯 Stacja 6. Granica sprawozdania

Redaktor przygotował cztery zdania na podstawie przykładu I, B i D.
A: „Cel nie istniał w B”.
B: „W B potwierdzono obecność, lecz nie otrzymano konkretnego identyfikatora”.
C: „Zmiana otoczenia zawsze wywołuje taki sam wynik u każdego człowieka”.
D: „W modelu przy niezmienionej M1 wyniki R różniły się między zadanymi wariantami otoczenia”.
Wskaż dwa zdania zgodne z papierowymi zapisami i dwa nieuprawnione. Uzasadnij każde. Dopisz brakujący wpis E ?, R ? i zaproponuj krótką wersję raportu, która nie utożsamia go z wynikiem przeczącym. Podaj, jakie założenie o izolowanym celu pozwala łączyć model z rozróżnieniem pojęciowym crowding, ale nie uznawać go za obserwację percepcji. Kończemy opisem tabeli, bez wniosków o sprawności lub zdrowiu osób.

## Źródła i materiały

- Denis G. Pelli, Katharine A. Tillman (2008), [The uncrowded window of object recognition](https://www.nature.com/articles/nn.2187), przegląd badań, terminologia; nie odtwarzamy opisanych doświadczeń.
- Dennis M. Levi (2008), [Crowding – an essential bottleneck for object recognition](https://pmc.ncbi.nlm.nih.gov/articles/PMC2268888/), artykuł przeglądowy; wykorzystano tylko rozróżnienie pojęciowe, nie sposób badań.
- [CiNet Monthly Seminar, David Whitney: Multi-level Crowding and the Paradox of Object Recognition in Clutter](https://www.cinet.jp/english/event/20180403_2431/), instytut japoński, 2018, EN, zapowiedź seminarium; nie potwierdzono nagrania.
- [Kanizsa Lecture – The Irreducibility of Vision](https://www.youtube.com/watch?v=rpUoeLD85GE), Università di Padova, Michael Herzog, 22.10.2021, Włochy/Szwajcaria, EN według tytułu, teoria; bez odtwarzania pokazów.
- [Professor David Whitney on Human Perception](https://www.youtube.com/watch?v=Rl3FaGnc1kw), UC Berkeley School of Optometry & Vision Science, 10.07.2017, USA, EN, rozpoznawanie obiektów w złożonych scenach.
- [Stanford Seminar – Why does where people look matter?](https://www.youtube.com/watch?v=PiYwEq0x2rU), Stanford, USA, EN, rok 2022 według metadanych, szerszy kontekst uwagi, nie bezpośrednio crowding.
- [University of Cambridge – At the edge of vision](https://www.cam.ac.uk/research/news/at-the-edge-of-vision-struggling-to-make-sense-of-our-cluttered-world), UK, EN, omówienie badań; wyłącznie kontekst, nie materiał do przeprowadzania prób.

Sprawdzono publiczne metadane; brak potwierdzonego odtworzenia oraz licencji. Tylko odsyłacze, nie kopiujemy materiałów. Infografika i animacja własne, nie są bodźcami testowymi. [H5P](../h5p/3_3_praktyka_obecnosc_i_sasiedztwo.h5p) statycznie zweryfikowany; nie testowano Moodle. [Oddzielny klucz](3_3_praktyka_obecnosc_i_sasiedztwo_klucz.md), [12 pytań](3_3_praktyka_obecnosc_i_sasiedztwo_samosprawdzenie.gift) tylko do samodzielnej pracy.
