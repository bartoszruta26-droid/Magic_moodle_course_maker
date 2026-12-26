# 61.1. Klucz: co naprawdę zapisano?

Rozwiązania odnoszą się do fikcyjnych archiwalnych kart, nie do pracy z żywym materiałem, oznaczania gatunków, interpretacji jakości surowców lub przydatności zdrowotnej. Jeśli inna odpowiedź uczestnika zachowuje wszystkie relacje oraz jawnie opisuje niepewność, może być równie dobra. 

## A. Zdarzenie, obiekt, obraz, odczyt

W modelu A istnieje jedno zdarzenie E7, dwa obiekty O71 i O72, trzy obrazy O71A, O71B, O72A i jeden późniejszy odczyt W71. Najbardziej użyteczny graf ma krawędzie E7→O71 oraz E7→O72, O71→O71A i O71→O71B, O72→O72A, O71A→W71. Każda strzałka powinna być podpisana: „powiązany z”, „reprezentuje” albo „odczytano z”. Nie sprowadzamy wszystkich zależności do nieokreślonej relacji „dotyczy”.

| Warstwa | Liczba | Identyfikatory |
|---|---:|---|
| Zdarzenie | 1 | E7 |
| Obiekty | 2 | O71, O72 |
| Obrazy | 3 | O71A, O71B, O72A |
| Późniejsze odczyty | 1 | W71 |

Liczba różnych obiektów odpowiada na pytanie o elementy opisane przez osobne identyfikatory w tym modelu. Liczba obrazów odpowiada na pytanie, ile reprezentacji opisano. Nie wolno ich sumować i nazywać wynikowej liczby „okazami”. O71B przedstawia drugą stronę etykiety już znanego obiektu, a nie odrębny obiekt. W71 jest późniejszym odczytem fragmentu O71A; nie odpowiada całemu O71 ani O71B. Kod G łączy dwa obiekty na poziomie grupy, ale ich nie utożsamia. 

**Feedback:** jeśli twój graf przypisał każdy obraz bezpośrednio do E7, tracisz informację o tym, którego z dwóch obiektów jest reprezentacją. Uzupełnij krawędź obrazu do jego własnego obiektu. Nie usuwaj obrazu jako zbędnego dlatego, że przedstawia znany obiekt; przyda się do innego pytania o kompletność dokumentacji. Równie błędne jest uznanie każdego obrazu za osobny obiekt. W tym ćwiczeniu sprawdzamy precyzyjne powiązania, a nie prawdziwość rzeczywistych danych o jakiejkolwiek roślinie.

## B. Cztery momenty i ich znaczenie

Oś czasu powinna zawierać cztery momenty: okres 2 dzień 5 — zdarzenie E8; okres 2 dzień 10 — sporządzenie etykiety O81; okres 6 dzień 20 — transkrypcja etykiety; okres 9 dzień 3 — adnotacja W81. Zdarzenie jest wcześniejsze od etykiety, a transkrypcja odtwarza treść etykiety po upływie innego odcinka czasu. Ostatnia adnotacja zmienia stan opracowania, a nie automatycznie datę pierwotnego zdarzenia. W tym modelu w zdaniu „odnotowano X w miejscu P” trzeba dodatkowo sprecyzować, czy chodzi o samo udokumentowane zdarzenie, czy o późniejsze wpisanie informacji do katalogu.

| Nazwa pola | Wartość | Pochodzenie informacji |
|---|---|---|
| Data zdarzenia | okres 2 dzień 5 | karta E8 |
| Data sporządzenia etykiety | okres 2 dzień 10 | informacja o etykiecie O81 |
| Data transkrypcji | okres 6 dzień 20 | metadane opracowania |
| Data późniejszej adnotacji | okres 9 dzień 3 | W81 |

Jeśli data zdarzenia zaginęła, nie zastępujemy jej datą transkrypcji. Zachowujemy osobne pole z informacją „nieustalone” oraz znany czas przepisania etykiety. Można wówczas stwierdzić, kiedy powstał odczyt, ale nie można przypisać zdarzenia do tego samego okresu. Błędny nagłówek brzmiałby „Daty zdarzeń” nad kolumną zawierającą wyłącznie terminy ostatnich korekt. W rezultacie wszystkie dawne zdarzenia pozornie stałyby się najnowszymi. 

**Feedback:** zapisz datę wraz z rodzajem momentu, którego dotyczy. Jeżeli znane są obie daty, nie rozstrzygamy, która jest „właściwa” bez określenia pytania. Dla historii obiektu i dla historii opracowania właściwe będą inne kolumny. Uważaj na czas, w którym dane stały się dostępne, a czas zdarzenia — to dwa niezależne zagadnienia.

## C. Opis tekstowy i nieuzasadniona dokładność

Proponowana tabela nie może zmieniać oryginalnego tekstu C1. „Północna część pola Q” jest opisem źródłowym. Kod Q-N jest możliwą interpretacją tekstu, odnotowaną jako C2, lecz jej podstawa i autor nie zostały udokumentowane. Q-N-03 w C3 wydaje się bardziej szczegółowy, ale z danych nie wynika, że jest wyprowadzony z C1. C4 mówi o brakującym fragmencie mapy, więc nie możemy wykorzystać go jako istniejącej podstawy lokalizacji.

| Rekord | Tekst źródłowy / stan | Interpretacja | Podstawa i granica |
|---|---|---|---|
| C1 | północna część pola Q | brak | opis obszaru, brak punktu |
| C2 | obszar Q, część N | Q-N | autor i metoda niepodane |
| C3 | Q-N-03 | nie rozstrzygamy związku | brak powiązania z C1 |
| C4 | fragment mapy zaginął | brak | nie odczytano mapy |

Szczegółowy kod nie jest dowodem dokładności; może być wynikiem przesunięcia, omyłki lub niezależnego źródła, ale nic z tych rzeczy nie zostało potwierdzone. Aby ocenić powiązanie, potrzebowalibyśmy udokumentowanego źródła, reguły interpretacji kodów, informacji o zakresie obszaru, identyfikatora tego samego zdarzenia i historii kolejności zapisów. W fikcyjnym modelu wniosek ograniczamy do „odnotowano słowny opis północnej części pola Q; nie można potwierdzić bardziej szczegółowego kodu”. 

**Feedback:** jeśli przeliczyłeś opis na dokładny punkt, cofnij to i zachowaj tekst wraz z granicą precyzji. Pole uzupełnione dokładniejszym kodem nie musi być polem lepszej jakości. Nie tworzymy rzeczywistych map, nie lokalizujemy żadnych stanowisk roślin i nie rozpoczynamy poszukiwania okazów. Ćwiczenie dotyczy wyłącznie granic informacji.

## D. Niepewna litera i zależność źródeł

T1 oznaczył znak pytajnikiem, T2 wybrał A bez wyrażenia niepewności, R3 zacytował T2, R4 udokumentował zależność. Należy zachować te cztery rekordy jako różne dokumenty, a jednocześnie przypisać im odpowiednio wspólne źródło, zamiast przedstawiać je jako cztery odrębne ustalenia. W tabeli można zaznaczyć D jako pojedynczą kopię źródłową. T1 i T2 odnoszą się do D, R3 do T2, a R4 opisuje związek T1 i T2 z D. 

Hipoteza „QA2” nie jest nieistotna: jest jednym z możliwych odczytów, ale nie wolno automatycznie nadawać jej statusu potwierdzonego zapisu. R3 nie stanowi niezależnego potwierdzenia, ponieważ jedynie przepisuje treść T2. Oba odczyty korzystają z tej samej kopii źródłowej; nie mamy informacji o odrębnym, lepiej zachowanym dokumencie. Szkolny opis może brzmieć: „Pierwszy odczyt Q?2 wskazuje nieczytelny znak. Drugi proponuje QA2 bez zastrzeżenia; wykaz R3 powtórzył tę propozycję. Nie potwierdzono poprawności litery A; źródłem wszystkich odczytów pozostaje wspólna kopia”. 

**Feedback:** nie rozwiązuj konfliktu przez głosowanie dwóch dokumentów zawierających tę samą literę przeciw jednemu z pytajnikiem. Liczba powtórzeń informacji nie jest liczbą nowych źródeł. W przypadku dwóch niezależnych kopii obrazowych nadal trzeba byłoby sprawdzić, czy rzeczywiście stanowią niezależny dowód dotyczący nieczytelnego miejsca. Tu nie posiadamy takich danych, więc granica pozostaje jawna.

## E. Nazwa, powołanie i dowód powiązania

J cytuje O91 i posługuje się wspólną nazwą X, ale nie określa identyfikatora obiektu opisywanego w J. Możemy więc powiedzieć, że raport odwołuje się do konkretnego archiwalnego źródła. Nie wiemy, czy przedstawiany w J obiekt jest O91. K wiąże źródło O91 i zakres użytego pola; jego siła dokumentacyjna w zakresie tego pola jest większa. Nie oznacza to automatycznej wiarygodności innych twierdzeń K. L ma wspólną nazwę X, lecz żadnego udokumentowanego związku z O91.

Przykład zapisu J: „Raport J cytuje O91, jednak nie podaje identyfikatora opisywanego obiektu ani pola, na którym oparto opis. Powiązanie treści z konkretnym obiektem pozostaje niepełne”. Przykład K: „Raport K wskazuje O91 jako źródło opisu jednego pola etykiety oraz opisuje zakres wykorzystania. Nie stwierdzono na tej podstawie niczego o innych obiektach, stanie lub właściwościach materiału”. Dla L najuczciwsze będzie: „Wspólny nagłówek X nie wykazuje związku źródłowego”. 

**Feedback:** zachowaj różnicę między odwołaniem bibliograficznym i ustaleniem tożsamości przedmiotu. Jeżeli przyznałeś K status dowodu jakości dowolnego materiału o nazwie X, rozszerzyłeś zakres bez przesłanki. W botanice archiwalna etykieta może być ważnym źródłem wiedzy o obiekcie kolekcji, ale nie stanowi sama w sobie dowodu tożsamości, jakości czy zastosowania współczesnego surowca. To pytanie wymaga innych, specjalistycznych danych, których tu nie posiadamy.

## F. Wersje i utracony obiekt

W pierwszej wersji istnieją trzy unikalne obiekty. Druga ma dwa, O1 i O2, a przy O2 widnieją dwa wiersze. Liczba wierszy może być taka sama jak w pierwszej wersji, lecz zakres obiektów zmniejszył się o O3. W trzeciej ponownie opisano trzy obiekty, przy czym O2 ma osobny późniejszy odczyt. O3 nie został ponownie pozyskany; przywrócono jego wcześniej pominięty rekord. 

| Wersja | Obiekty | Zmiana |
|---|---|---|
| 1 | 3 | bazowy zakres |
| 2 | 2 | dodatkowy wiersz O2; utrata O3 |
| 3 | 3 | przywrócenie O3; zachowanie adnotacji O2 |

Komunikat: „W modelowej wersji 3 potwierdzono obecność wszystkich trzech wcześniej opisanych identyfikatorów oraz odrębny zapis późniejszej adnotacji dotyczącej O2. Wersja 2 zawierała regresję zakresu. Porównanie dotyczy jedynie kart oraz relacji źródłowych w ćwiczeniu; nie stwierdza stanu rzeczywistych kolekcji ani pochodzenia produktów”. 

**Feedback:** jeśli uznałeś wzrost liczby wierszy za poprawę kompletności, porównaj zbiór identyfikatorów w każdej wersji. Trzeba zachować możliwość prześledzenia zmian, ale nie wolno przy tym tracić wcześniej widocznych obiektów. Nie twierdź, że poprawność tabeli oznacza aktualność, jakość lub reprezentatywność całej kolekcji. Porównaliśmy tylko modelowe dane.

## Rubryka samodoskonalenia (bez punktów i progu)

| Zadanie | Gotowe | Wymaga uzupełnienia | Wróć do przykładu |
|---|---|---|---|
| A | 4 warstwy i relacje rozdzielone | Brak jednej relacji | Obraz jako obiekt |
| B | Cztery daty nazwane | Jedna bez rodzaju | Data adnotacji jako zdarzenie |
| C | Źródło i dokładność oddzielone | Brak opisu jednej granicy | Wymyślony punkt |
| D | Wszystkie wersje i wspólne źródło jawne | Brak zależności R3 | Głosowanie kopii |
| E | Zakres powiązania rozróżniony | Jeden niejasny wniosek | Wspólna nazwa jako potwierdzenie |
| F | Regresja zakresu i późniejszy odczyt rozróżnione | Brak jednej liczności | Wiersze jako obiekty |

Po porównaniu odpowiedzi zachowaj pierwszą wersję i poprawiony zapis. Wybierz dwa błędy, które najłatwiej byłoby przeoczyć w cudzej tabeli. Sformułuj własne krótkie zasady, np. „data odczytu nie jest datą zdarzenia” oraz „kopię łączę z dokumentem źródłowym, nie uznaję automatycznie za nowy dowód”. Celem jest umiejętność precyzyjnego ograniczenia wniosku, nie liczba punktów. [Powrót do zadań](61_1_praktyka_okaz_i_etykieta.md) · [Samosprawdzenie](61_1_praktyka_okaz_i_etykieta_samosprawdzenie.md).