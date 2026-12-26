# 8.10. Postępowanie w przypadkach opornych na leczenie

**Status:** szkic do niezależnego przeglądu klinicznego i pilotażu w Moodle. Ćwiczenie dotyczy jakości danych i dokumentowania niepewności. Nie uczy samodzielnej kwalifikacji do leczenia ani zmiany terapii.

## 1. Najpierw nazwij brak odpowiedzi, potem oceń jego znaczenie

„Wynik nie osiągnął celu” jest opisem obserwacji. „Leczenie jest nieskuteczne” to wniosek, dla którego potrzeba danych o rozpoznaniu, celu, faktycznym stosowaniu planu i wiarygodności pomiaru. Rozdziel plan zapisany w dokumentacji od tego, co można potwierdzić w danym okresie. W pytaniach o stosowanie leków stosuj język neutralny: czy wystąpiły trudności z dostępem, tolerancją lub organizacją? Brak potwierdzenia nie jest dowodem, że ktoś nie stosował się do zaleceń.

## 2. Przykład: pozorna oporność w nadciśnieniu

Wytyczne ESC [1] opisują konieczność wykluczenia pozornej oporności. Do oceny mogą być istotne warunki pomiaru, różnica między pomiarem w gabinecie i poza nim oraz rzeczywista realizacja uzgodnionego leczenia. W tym ćwiczeniu nie obliczamy progów, nie dobieramy leków i nie odtwarzamy protokołu badania. Ustalenie rzeczywistej oporności nie przesądza o przyczynie. Pierwotny hiperaldosteronizm jest jedną z możliwych przyczyn nadciśnienia [2], nie wynikiem wpisu „brak poprawy”.

```mermaid
flowchart TD
    A["Wynik odbiega od ustalonego celu"] --> B["Oddziel jakość pomiaru, dostęp i realizację planu"]
    B --> C{"Czy niezbędny kontekst jest dostępny?"}
    C -->|Nie| D["Zapisz braki bez przypisywania przyczyn"]
    C -->|Tak| E["Przekaż potwierdzone obserwacje do oceny klinicznej"]
```

**Tekstowy odpowiednik schematu:** opisz wynik względem celu, a następnie oddziel warunki pomiaru od informacji o leczeniu. Przy brakach zapisz, czego nie potwierdzono; nie zamieniaj listy braków w rozpoznanie. Ocenę znaczenia wyników prowadzi właściwy zespół.

## 3. Cztery fikcyjne zgłoszenia

| Karta | Dane w opisie | Następna czynność dokumentacyjna | Granica wniosku |
| --- | --- | --- | --- |
| PO1 | Wysoki odczyt gabinetowy; brak opisu pomiarów poza gabinetem. | Zachowaj miejsce i okoliczności pomiaru, oznacz brak danych porównawczych. | Nie można na tej podstawie wykluczyć efektu białego fartucha. |
| PO2 | Aktualna lista leków i informacja o przerwie w dostępie do jednego preparatu. | Oddziel przepisanie od dostępności i relacji o przyjmowaniu. | Przerwa w dostępie nie jest oceną motywacji ani dowodem biologicznej oporności. |
| PO3 | W notatce są dwie różne wersje ostatnio uzgodnionego planu. | Wskaż daty, autorów i różnicę między zapisami; oznacz plan jako nieustalony. | Nie zakładaj, że najnowsza kopia pliku dokumentuje faktyczną zmianę terapii. |
| PO4 | Zespół potwierdził trudności w osiągnięciu celu i wyjaśnił, że przyczyna nadal nieustalona. | Przygotuj krótką notatkę z potwierdzonymi pomiarami, celem i otwartym pytaniem. | Nie wpisuj rozpoznania przyczyny endokrynologicznej jako potwierdzonego. |

Uzupełnij [kartę pozornej oporności (CSV)](materialy/8_10_karta_pozornej_opornosci.csv) lub sporządź równoważny zapis: „obserwacja / wiarygodność / faktyczna dostępność i stosowanie / czego nie ustalono”. Przy PO2 sformułuj neutralne pytanie o dostęp zamiast przypisywać zaniedbanie. Prowadzący może użyć [trzech pytań GIFT](question-bank/8_10.gift); ten plik zawiera klucz, nie jest quizem uczestnika.

### 3.1. Przekazanie wyniku aldosteronu i reniny: oznaczenie, interpretacja, rozpoznanie

Gdy w fikcyjnej karcie zapisano „ARR dodatni” albo „ARR ujemny”, sprawdź, czy to pełny opis pracowni, czy tylko skrót przepisany do skierowania. ARR oznacza stosunek aldosteronu do reniny. Zachowaj osobno obie wartości, jednostki i informację, czy dokument podaje aktywność, czy stężenie reniny. Nie przeliczaj wskaźnika między metodami tylko dlatego, że oba raporty używają tego samego skrótu. Zapisz datę próbki i źródło dokumentu, a nie samą datę wydruku.

W [uwagach technicznych do zalecenia 3 Endocrine Society](https://www.endocrine.org/clinical-practice-guidelines/primary-aldosteronism-2) [2] zwrócono uwagę na wpływ metod laboratoryjnych, niektórych leków oraz warunków pobrania. Potas jest istotnym kontekstem interpretacji: obniżona wartość może wiązać się ze zbyt niskim odczytem aldosteronu. W ćwiczeniu nie dobieramy progów ani nie zmieniamy leczenia, diety lub przygotowania do pobrania. Uczymy się wskazywać, czego nie da się ustalić z otrzymanej kartki.

| Fikcyjna sytuacja | Co przekaż i czego nie wnioskuj |
| --- | --- |
| W podsumowaniu jest „ARR dodatni”, bez składowych i jednostek. | Zapisz, że to opis z podsumowania; poproś o źródłowy wynik. Nie wpisuj rozpoznania. |
| Dwa raporty podają ARR, ale jeden wymienia aktywność, a drugi stężenie reniny. | Zachowaj obie metody i jednostki; same ilorazy nie dowodzą zmiany. |
| Podsumowanie określa wynik jako ujemny, a przy tej próbce odnotowano niski potas. | Przekaż obie informacje z oznaczeniem źródła i daty. Nie uznawaj przyczyny za wykluczoną na podstawie skrótu. |
| Lista leków pochodzi z wizyty późniejszej niż pobranie próbki. | Oznacz datę listy; stan w dniu pobrania jest nieustalony. Nie przypisuj wpływu leku bez potwierdzenia ekspozycji. |

**Ćwiczenie:** uzupełnij [kartę przekazania wyniku ARR (CSV)](materialy/8_10_karta_przekazania_wyniku_arr.csv) albo napisz cztery zdania według wzoru „źródło / potwierdzone dane / brak / pytanie do oceniającego”. Nie nadpisuj rozbieżnych wpisów. W przykładzie AR4 właściwym pytaniem jest „jaka lista odpowiadała dacie pobrania?”, a nie „który lek należy odstawić?”. To ćwiczenie z dokumentacji, nie interpretacja indywidualnego wyniku.

### 3.2. Dwa oznaczenia TSH: najpierw ustal przebieg leczenia

U osoby leczonej z powodu pierwotnej niedoczynności tarczycy różne wyniki TSH nie dowodzą same przez się, że lewotyroksyna przestała działać. W [wytycznych European Thyroid Association z 2025 r.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12323320/) [3] omówiono m.in. zmianę preparatu, sposób przyjmowania oraz substancje wpływające na wchłanianie. Rozdziel **plan przepisany**, **zgłaszany przebieg** i **pomiar**. Jeśli formularz nie obejmuje daty zmiany preparatu albo daty rozpoczęcia suplementu, zaznacz brak. Odnotowana kolejność zdarzeń pozwala zadać pytanie, lecz nie potwierdza ich związku przyczynowego.

| Fikcyjna sytuacja | Co warto przekazać | Czego nie rozstrzygać |
| --- | --- | --- |
| Po pierwszym TSH wydano inny preparat tej samej substancji; data faktycznej zamiany nieznana. | Oddziel datę wydania od zgłaszanego rozpoczęcia i od dat pobrań. | Nie przypisuj zmiany TSH preparatowi bez zgodnej chronologii. |
| W ankiecie pojawił się preparat żelaza, bez informacji, od kiedy i jak go stosowano. | Zachowaj źródło wzmianki i poproś o uzupełnienie czasu stosowania. | Nie wpisuj interakcji jako potwierdzonej i nie zmieniaj dawkowania. |
| W opisie drugiego badania nie ma daty pobrania, jest tylko data zatwierdzenia wyniku. | Oznacz datę zatwierdzenia i osobno brak daty próbki. | Nie obliczaj z takiej kartki odstępu od zmiany planu. |
| Oba raporty są czytelne i datowane; relacja o przebiegu leczenia między nimi pozostaje niepełna. | Przekaż kompletne raporty z osobnym polem „przebieg nieustalony”. | Nie utożsamiaj obserwowanej różnicy z określoną przyczyną. |

**Ćwiczenie:** w [karcie kontekstu TSH (CSV)](materialy/8_10_karta_kontekstu_tsh_lt4.csv) zasłoń odpowiedzi i odtwórz oś czasu. Następnie zapisz jedno otwarte, neutralne pytanie do osoby prowadzącej ocenę. W LT1 właściwe pytanie dotyczy daty rozpoczęcia stosowania innego preparatu, nie wyboru jego dawki. Nie wyznaczamy tu celu TSH, odstępów kontroli ani schematu przyjmowania. Materiał nie dotyczy m.in. ciąży ani interpretacji TSH w niedoczynności ośrodkowej.

### 3.3. Rozbieżność pomiarów ciśnienia: porównaj źródła, nie wybieraj wygodniejszej liczby

W wytycznych europejskich ESC [1, tab. 10–11] potwierdzenie podwyższonych wartości poza gabinetem należy do oceny podejrzenia opornego nadciśnienia. Nie jest jednak jedynym elementem definicji. Pomiar domowy (HBPM) i automatyczny pomiar ambulatoryjny (ABPM) różnią się sposobem zbierania danych; ten drugi może objąć okres snu. ESC (§5.2.4–5.2.5) omawia rozbieżności między metodami i kontrolę przydatności zapisu przed wykorzystaniem średnich. Dla każdej liczby zachowaj metodę, okres, źródło oraz zgłoszone ograniczenie. Wartość spoza gabinetu bez wskazanego sposobu i okresu pomiaru nie rozwiązuje rozbieżności. Nie traktuj jej też jako dowodu, że pomiaru nie wykonano.

| Fikcyjna sytuacja | Potwierdzony zapis | Co pozostawić otwarte |
| --- | --- | --- |
| BP1. Gabinet i dziennik domowy różnią się; w notatce domowej brakuje dat. | Dwa źródła są dostępne, okres w jednym nieustalony. | Nie wnioskuj o efekcie białego fartucha bez oceny porównywalności. |
| BP2. Podsumowanie ABPM ma średnią nocną, ale raport nazywa nocny zapis niekompletnym. | Istnieją liczba i zastrzeżenie jakości. Przekaż oba. | Nie wpisuj, że nocna kontrola jest prawidłowa lub nieprawidłowa na podstawie samego podsumowania. |
| BP3. Podwyższone wartości opisano w dwóch źródłach z tego samego okresu; historia leczenia jest niepełna. | Odnotuj zgodny kierunek obserwacji i niezależnie brak danych o przebiegu leczenia. | Sama zgodność pomiarów nie potwierdza oporności ani przyczyny endokrynologicznej. |
| BP4. Przekazanie mówi tylko „domowe w normie”; nie ma raportu ani okresu. | To relacja z przekazania, nie źródłowy wynik. | Nie wpisuj ani „badanie prawidłowe”, ani „nie wykonano badania”. |

**Ćwiczenie:** uzupełnij [kartę porównania źródeł (CSV)](materialy/8_10_karta_porownania_gabinet_hbpm_abpm.csv). Dla BP2 zapisz osobno informację pochodzącą z wyniku i ograniczenie pochodzące z opisu jakości. Dla BP3 zaproponuj jedno pytanie o przebieg leczenia, bez proponowania zmiany dawkowania. Przykłady uczą porządkowania dokumentacji. Nie służą do wyznaczania progów ani oceny indywidualnej osoby.

### 3.4. Prolaktyna, obrazowanie i objawy: trzy osobne osie obserwacji

Gdy podsumowanie mówi „brak odpowiedzi”, sprawdź, czy dotyczy stężenia prolaktyny, obrazu zmiany w przysadce czy zgłaszanych objawów. Każdy z tych elementów ma własne źródło i oś czasu. [Międzynarodowy konsensus Pituitary Society z 2023 r.](https://www.nature.com/articles/s41574-023-00886-5) [4] omawia ocenę rozbieżności między oznaczeniem, objawami i obrazowaniem. Wskazuje między innymi, że w określonych sytuacjach specjalista bierze pod uwagę wpływ warunków pomiaru lub makroprolaktynę. Samo wystąpienie rozbieżności nie ustala żadnej z tych przyczyn. W ćwiczeniu nie dobieramy progów, badań dodatkowych ani leczenia.

| Sytuacja fikcyjna | Co odnotować | Czego nie rozstrzygać |
| --- | --- | --- |
| PR1. „Prolaktyna nadal podwyższona” to skrót bez jednostki i zakresu odniesienia. | Przekaż, że dostępne jest streszczenie, nie pełen raport; poproś o oryginalny opis. | Nie oceniaj wielkości różnicy ani oporności leczenia. |
| PR2. Dwa oznaczenia są opisane, ale tylko przy jednym zanotowano warunki pobrania. | Oddziel daty, dane metody i zgłoszone warunki; wskaż brak. | Nie przypisuj zmiany stresowi ani nie zakładaj jednakowych warunków. |
| PR3. Podsumowanie wymienia ocenę makroprolaktyny, lecz nie podaje jej wyniku. | Oddziel wzmiankę o ocenie od jej wyniku. | Nie zapisuj makroprolaktynemii jako potwierdzonej ani wykluczonej. |
| PR4. Zapis laboratoryjny opisuje poprawę, ale porównanie obrazów jest niepełne, a objaw pozostaje w wywiadzie. | Oddziel zmianę biochemiczną, brak porównania obrazowego i relację o objawie. | Nie ujmuj wszystkich trzech osi jako wspólnego sukcesu albo niepowodzenia. |

**Ćwiczenie:** uzupełnij [kartę wyniku prolaktyny (CSV)](materialy/8_10_karta_pomiaru_prolaktyny.csv). Dla PR4 napisz jedno zdanie o tym, co uległo zmianie w raporcie, oraz jedno pytanie o brakujący materiał. Nie proponuj zmiany dawki ani odstawienia leczenia.

### 3.5. Porównanie IGF-I: podobna liczba nie oznacza porównywalnego pomiaru

W przekazaniu po leczeniu akromegalii opis „IGF-I bez zmian” skraca kilka różnych obserwacji. Można potwierdzić, że przepisane wartości są podobne, ale porównanie wymaga daty, jednostki, zakresu referencyjnego właściwego dla wieku i metody oraz informacji o czasie względem leczenia. [Międzynarodowy konsensus diagnostyczny](https://doi.org/10.1007/s11102-023-01360-1) [5] opisuje różnice między metodami i laboratoriami oraz preferuje stosowanie tej samej dobrze zwalidowanej metody w kolejnych ocenach. [Nowszy konsensus o wynikach leczenia](https://www.nature.com/articles/s41574-025-01148-2) [6] rozróżnia ocenę biochemiczną od pozostałych elementów kontroli. Poniższe przypadki uczą dokumentacji, nie rozpoznawania remisji ani planowania badań.

| Fikcyjna sytuacja | Co można przekazać | Co pozostaje nierozstrzygnięte |
| --- | --- | --- |
| IG1. Dwie wartości są identyczne, lecz raporty podają inne metody i inne zakresy referencyjne. | Liczby są identyczne w zapisie. Zachowaj obie metryki i oba zakresy. | Brak podstaw, by uznać stabilność biochemiczną tylko na tej podstawie. |
| IG2. Wynik przywołano z pamięci bez jednostki; drugi ma pełny raport. | Oddziel relację od pełnego wyniku i wskaż brak oryginału pierwszego. | Nie porównuj wielkości różnicy i nie przypisuj jej chorobie ani metodzie. |
| IG3. Metoda, jednostka i zakres są podane, ale nie wiadomo, jak daty mają się do leczenia. | Porównanie opisowe jest możliwe, oś leczenia pozostaje niepełna. | Nie wnioskuj o odpowiedzi po leczeniu z samych dat pobrań. |
| IG4. Raport laboratoryjny opisuje wynik w zakresie, a raport obrazowania nadal opisuje zmianę. | Obie informacje mają własne źródło, datę i znaczenie. | Nie utożsamiaj opisu laboratoryjnego z brakiem zmiany albo z rozstrzygnięciem nawrotu. |

**Ćwiczenie:** na [karcie porównania IGF-I (CSV)](materialy/8_10_karta_porownania_igf_i.csv) wpisz dla każdej sceny jedno zdanie, które zachowuje to, co potwierdzone, oraz jedno pytanie o brakujący kontekst. W IG1 podaj metodę i zakres osobno dla każdego wyniku. Nie przeliczaj wyniku do obcego zakresu referencyjnego i nie proponuj zmiany leczenia.

### 3.6. Kortyzol w ślinie: pora pobrania nie jest godziną przyjęcia próbki

Przekazanie „wieczorny kortyzol podwyższony” nie mówi jeszcze, kiedy i w jakich warunkach pobrano materiał. [Konsensus Pituitary Society](https://doi.org/10.1016/S2213-8587(21)00235-7) [7] omawia późnowieczorny kortyzol w ślinie w odniesieniu do rytmu dobowego i zasypiania. W ćwiczeniu sprawdź **rzeczywisty czas pobrania i jego źródło**, typowy rytm snu w danym okresie, metodę i zakres podane w raporcie oraz ewentualne zastrzeżenia laboratorium. Nie zastępuj brakującej informacji godziną przyjęcia próbki ani godziną podpisania wyniku. Nie wyznaczamy godziny pobrania, progu ani badania zastępczego.

| Fikcyjna sytuacja | Co przekazać | Czego sam zapis nie rozstrzyga |
| --- | --- | --- |
| KS1. Etykieta pokazuje przyjęcie o 08:15; brak czasu pobrania. | Oznacz godzinę przyjęcia i wprost wskaż niepotwierdzoną porę pobrania. | Nie można ocenić warunków pobrania z czasu przyjęcia. |
| KS2. Godzina pobrania jest podana, ale opis wskazuje pracę nocną i nieregularny sen. | Przekaż obie informacje i brak ustalonego punktu odniesienia względem snu. | Równa godzina zegarowa nie wykazuje porównywalności rytmu. |
| KS3. Dwa pełne raporty podają odmienne wyniki, a dokumentacja podaje zastrzeżenie dotyczące jednej próbki. | Zapisz oba wyniki, źródło zastrzeżenia oraz daty. | Nie wybieraj wygodniejszej wartości i nie przypisuj rozbieżności określonej chorobie. |
| KS4. Notatka mówi „wynik prawidłowy”, bez jednostki, zakresu i metryki próbki. | Nazwij informację streszczeniem i poproś o odczyt raportu źródłowego. | Streszczenie nie dowodzi wykluczenia zaburzenia ani prawidłowej metodyki. |

Uzupełnij [kartę identyfikacji czasu i wyniku (CSV)](materialy/8_10_karta_czasu_kortyzolu_w_slinie.csv). W KS1 rozdziel czas pobrania i przyjęcia. W KS2 zapisz jedno pytanie o warunki pomiaru, bez projektowania nowego pobrania. To ćwiczenie z dokumentacji i przekazania, nie instrukcja kliniczna ani samodzielna interpretacja wyniku.

### 3.7. Wolny kortyzol w moczu: wynik i kompletność zbiórki to różne informacje

Opis „w granicach odniesienia” dotyczy oznaczenia w przekazanym materiale. Nie rozstrzyga samodzielnie, czy zbiórka obejmowała cały deklarowany okres. W dokumentacji odróżnij wynik z jego jednostką i zakresem laboratorium, deklarowany okres zbiórki, oraz odrębną informację o kompletności. Wytyczna Endocrine Society [8] wskazuje objętość i kreatyninę w moczu jako dane pomocnicze; nie zastępują one odnotowanego pominięcia części zbiórki. Nowszy konsensus [7] podkreśla także zmienność UFC między zbiórkami i znaczenie czynności nerek dla interpretacji. Ćwiczenie nie ustala kryterium klinicznego kompletności ani wskazań do powtórzenia badania.

| Karta | Fikcyjna informacja | Co przekazać i czego nie wnioskować |
| --- | --- | --- |
| ZU1 | Raport oznacza wynik jako mieszczący się w zakresie, a w notatce zgłoszono nieoddaną część zbiórki. | Zachowaj obie informacje oraz ich źródła. Nie używaj wyniku do przedstawienia badania jako prawidłowo przeprowadzonego. |
| ZU2 | Dostępna jest objętość, lecz brak zapisu o czasie zakończenia i kompletności. | Zapisz brak tych informacji; sama objętość nie wypełnia braku w metryce. |
| ZU3 | Dostępne są dwa odmienne wyniki, a zastrzeżenie dotyczy jednej z dwóch zbiórek. | Przypisz uwagę do właściwej daty i raportu. Nie wybieraj wyniku dogodniejszego ani nie zastępuj niepełnego zapisu średnią. |
| ZU4 | Skrót w karcie wizyty nie zawiera jednostek i przypisuje porównywanym wynikom tę samą metodę, której nie potwierdzono. | Oddziel skrót od dokumentów źródłowych i dopisz, czego nie ustalono. Nie traktuj porównania jako oceny przebiegu choroby. |

W [karcie kompletności zbiórki (CSV)](materialy/8_10_karta_kompletnosci_zbiorki_ufc.csv) wskaż, w którym przypadku brak danych i w którym istnieje udokumentowane zastrzeżenie. Na koniec ułóż jedno zdanie przekazania: „W raporcie źródłowym odnotowano X; kompletność dokumentacji Y; interpretacja należy do zespołu prowadzącego”. Nie uzupełniaj pustego pola domysłem.

### 3.8. Wapń i PTH: dwa wyniki nie zawsze opisują ten sam moment

W dokumentacji zapisz nazwę oznaczenia wapnia dokładnie tak, jak podaje ją laboratorium: **wapń całkowity**, **wapń całkowity skorygowany względem albuminy** albo **wapń zjonizowany**. Zachowaj też jednostkę, zakres odniesienia oraz datę i godzinę pobrania. Jeśli zapis różnicuje moment wydania wyniku i pobrania, nie używaj daty wydania jako zastępstwa. Wskazówki V Międzynarodowych Warsztatów [9] rozróżniają te oznaczenia w zależności od pytania klinicznego i interpretują PTH w kontekście wapnia. Tu nie wyliczamy korekt, nie ustalamy rozpoznania ani nie orzekamy o niepowodzeniu leczenia.

| Karta | Fikcyjna sytuacja | Co zachować w dokumentacji |
| --- | --- | --- |
| WP1 | Wapń pobrano rano, PTH po południu; wydruk wyróżnia wspólną datę. | Pełne godziny obu pobrań; nie przedstawiaj pary jako pomiaru jednoczasowego. |
| WP2 | W opisie wizyty pojawia się „wapń po korekcie”, lecz raport źródłowy podaje tylko wapń całkowity. | Zapisz różnicę między raportem a podsumowaniem. Nie dopisuj korekty ani jej wyniku. |
| WP3 | Dwa wydruki stosują różne jednostki i opisują inne postaci wapnia. | Zapisz każdą nazwę i jednostkę osobno; proste przeliczenie nie uczyni wyników tym samym oznaczeniem. |
| WP4 | PTH ma datę pobrania, a wapń tylko datę wydruku, bez danych o pobraniu. | Powiązanie czasowe jest niepotwierdzone. Nie wpisuj, że próbki na pewno pobrano osobno. |

W [karcie powiązania wapnia i PTH (CSV)](materialy/8_10_karta_powiazania_wapnia_i_pth.csv) rozdziel udokumentowaną różnicę czasu (WP1) od braku informacji (WP4). Ułóż zdanie przekazania, które wskazuje oba źródła i ograniczenie. W prawdziwej dokumentacji interpretację i decyzję o dalszej ocenie pozostaw zespołowi prowadzącemu.


### 3.9. Metanefryny: zakres odniesienia musi pasować do oznaczenia

Raport może dotyczyć wolnych metanefryn w osoczu albo frakcjonowanych metanefryn w moczu. Nie zapisuj ich pod wspólną nazwą „metanefryny” bez podania materiału i rodzaju oznaczenia. Przepisz z raportu nazwę analitu, materiał, wartość z jednostką i zakres odniesienia laboratorium. Dla oznaczeń w osoczu odnotuj też potwierdzoną pozycję podczas pobrania i informację, czy podany zakres odniesienia ustalono dla tej pozycji. Wytyczna Endocrine Society [10] wiąże pozycję pobrania osocza z zakresem odniesienia. Brak zapisu pozycji nie dowodzi ani zgodności, ani niezgodności. Sama obecność dwóch wartości liczbowych nie pozwala obliczyć zmiany, jeżeli dotyczą innego materiału lub innego analitu.

| Karta | Fikcyjna sytuacja | Co przekazać |
| --- | --- | --- |
| MN1 | W dokumencie pobrania zapisano pozycję siedzącą, a przypis do zakresu na raporcie dotyczy pozycji leżącej. | Zapisz konkretną rozbieżność i jej dwa źródła. Nie zmieniaj samodzielnie przedziału. |
| MN2 | Raport osoczowy ma wynik i przedział, ale nie ma informacji o pozycji podczas pobrania. | Opisz brak metadanych. Nie wstawiaj pozycji z domysłu ani nie stwierdzaj nieprawidłowego pobrania. |
| MN3 | Dwa wyniki przepisano obok siebie: osocze i mocz. | Oddziel materiał, analit i jednostki; nie podawaj łącznego trendu z tych liczb. |
| MN4 | Podsumowanie mówi o metanefrynie, natomiast raport źródłowy dotyczy normetanefryny. | Wskaż nazwę w dokumencie źródłowym; błędna etykieta nie świadczy o zmianie stanu pacjenta. |

W [karcie kontekstu metanefryn (CSV)](materialy/8_10_karta_kontekstu_metanefryn.csv) rozdziel pola „co mówi raport” oraz „czego nie potwierdzono”. Dla MN1 i MN2 zaproponuj dwa różne zdania przekazania: w pierwszym odnotuj potwierdzoną rozbieżność, w drugim brak przesłanki do porównania. To ćwiczenie uczy odczytu dokumentacji, nie sposobu pobierania próbek, progów rozpoznania ani wyboru badania. Nie rozstrzyga też, czy dana osoba ma rozpoznanie lub czy leczenie zawiodło.

### 3.10. Odczyt CGM i glukometru: nie łącz różnych chwil w jeden pomiar

W opisie zdarzenia oddziel **czas objawu lub alarmu**, **czas odczytu czujnika CGM** oraz **czas pomiaru glukometrem**. Jeśli raport podaje tylko godzinę eksportu, nie przypisuj jej pomiarowi. Zachowaj źródło, jednostkę, ewentualny komunikat urządzenia i to, czy obserwacja pochodzi z relacji osoby, zrzutu ekranu czy pełnego raportu. ADA [11] wskazuje, że szybkie zmiany glukozy lub problemy z odczytem czujnika mogą dać rozbieżność. To uzasadnia osobne oznaczenie źródeł; nie pozwala ustalić przyczyny w danym przypadku.

| Karta | Fikcyjna sytuacja | Co można przekazać |
| --- | --- | --- |
| CG1 | Wydruk pokazuje alarm o 14:02, a wynik glukometru ma znacznik 14:19. | Zapisz oba czasy. Nie opisuj wartości z glukometru jako pomiaru dokonanego w chwili alarmu. |
| CG2 | Raport CGM ma lukę, a notatka pomija ten okres. | Wskaż przedział bez odczytu. Brak danych nie dowodzi stabilnych wartości ani braku zdarzenia. |
| CG3 | Zrzut z czujnika obejmuje komunikat o błędzie, a odczyt glukometru jest udokumentowany osobno. | Zapisz błąd czujnika jako zdarzenie techniczne oraz drugi odczyt osobno. Nie przypisuj czujnikowi wartości z glukometru. |
| CG4 | W notatce są objawy, ale brak odczytów powiązanych z ich czasem. | Zachowaj informację o objawach z podanym źródłem. Nie dopisuj potwierdzonego pomiaru ani rozpoznania. |

W [karcie czasu CGM i glukometru (CSV)](materialy/8_10_karta_czasu_cgm_i_glukometru.csv) rozdziel czas pomiaru od czasu zdarzenia. Do planu dalszej oceny przekaż informację o brakach i rozbieżnościach. Ćwiczenie nie ustala progów, przyczyn ani sposobu postępowania w rzeczywistym epizodzie; nie służy do zmiany dawek leków lub interpretowania alarmów bez zespołu prowadzącego.

### 3.11. Kortyzol w próbie stymulacyjnej: etykieta próbki jest częścią wyniku

Rozróżnij **wynik podstawowy**, **wynik z określonego punktu próby** i **opis wartości szczytowej**. Jeżeli dokument źródłowy podaje tylko wartość z jednego punktu, nie przypisuj jej automatycznie etykiety „szczytowa”. Zachowaj dokładną nazwę analitu, jednostkę, moment względem zdarzenia w protokole i metodę oznaczenia, jeśli ją zapisano. Wytyczne Endocrine Society [12] oraz porównanie metod oznaczania [13] pokazują, że interpretacja zależy m.in. od metody. W ćwiczeniu nie wykonuje się próby, nie przenosi progów z publikacji do fikcyjnego raportu i nie stawia rozpoznania.

| Karta | Fikcyjna sytuacja | Co można przekazać |
| --- | --- | --- |
| ST1 | W wykazie odczytów opisano próbkę podstawową i próbkę po stymulacji z podanym momentem. | Zachowaj obie etykiety; nie przedstawiaj ich jako dwóch zamiennych zwykłych oznaczeń. |
| ST2 | Wydruk pokazuje jeden wynik i godzinę wydania. Nie podaje etapu próby. | Można potwierdzić wartość z wydruku, ale nie czas pobrania względem stymulacji ani to, że była to wartość szczytowa. |
| ST3 | W podsumowaniu jest pojedynczy wynik „szczytowy”, lecz dokument źródłowy nazywa go tylko wartością z określonego punktu. | Wskaż rozbieżność nazwy. Nie obliczaj domniemanego szczytu z niepełnej serii. |
| ST4 | Raporty z dwóch pracowni mają tę samą jednostkę, lecz różne metody oznaczenia. | Podaj metodę przy każdym wyniku. Nie stosuj jednego schematu oceny na podstawie wspólnej jednostki. |

Uzupełnij [kartę kortyzolu w próbie stymulacyjnej (CSV)](materialy/8_10_karta_kortyzolu_w_probie_stymulacyjnej.csv), zapisując osobno treść raportu i brakującą przesłankę. Jeśli etap lub metoda nie są udokumentowane, nazwij brak i przekaż go zespołowi prowadzącemu zamiast rekonstruować protokół.


### 3.12. HbA1c i glikemia: metoda oznaczenia jest częścią sprawdzanej rozbieżności

Gdy kolejne wyniki glikemii i HbA1c znacznie się rozchodzą, nie zakładaj z góry, że pomylono się w jednym określonym badaniu albo że udokumentowano brak odpowiedzi na leczenie. Wytyczne ADA [14, pkt 2.3–2.4] opisują potrzebę wyjaśnienia utrwalonej i znacznej rozbieżności, w tym możliwości problemu z którymś oznaczeniem. W dokumentacji przechowuj pierwotne wyniki, jednostki, daty i zakres czasu, do którego odnoszą się obserwacje. Zgłoszenie rozbieżności nie wskazuje samo w sobie jej przyczyny.

**Dwa pytania do rozdzielenia:** (1) Czy określony wariant hemoglobiny może zakłócać daną metodę HbA1c? (2) Czy inna okoliczność zmienia relację między HbA1c a glikemią, np. przez zmianę czasu życia krwinek? Odpowiedź dotycząca działania metody dla jednego wariantu nie odpowiada na drugie pytanie. Tabela NGSP [15] odnosi wpisy do konkretnych metod i wskazanych wariantów. Informacja „nie opisano interferencji” bez nazwania pary metoda–wariant nie potwierdza braku zakłócenia w danym przypadku.

| Karta | Fikcyjna sytuacja | Co można przekazać |
| --- | --- | --- |
| HG1 | Raporty HbA1c i glikemii są rozbieżne; przy HbA1c nie wpisano metody. | Opisz rozbieżność i brak metody. Nie przypisuj jej niepotwierdzonemu wariantowi hemoglobiny. |
| HG2 | W karcie wykonano adnotację „brak interferencji dla wariantu X”, ale dotyczy innej metody niż w raporcie. | Wskaż niezgodne metody. Nie przenoś adnotacji do właściwego wyniku. |
| HG3 | Laboratorium odniosło się do konkretnej pary metoda–wariant. W wywiadzie odnotowano odrębną okoliczność wpływającą na obrót krwinek. | Zachowaj osobno obie informacje. Adnotacja o metodzie nie wyklucza ograniczenia biologicznego. |
| HG4 | Porównanie opiera się na jednym odczycie glikemii, bez powtarzalnej rozbieżności. | Zapisz obserwację i ograniczenie zakresu. Nie przedstawiaj jednego odczytu jako utrwalonego wzorca. |

W [karcie metody HbA1c (CSV)](materialy/8_10_karta_metody_hba1c.csv) zapisz trzy pozycje: czego dowodzi raport, czego nie wiadomo i co wymaga wyjaśnienia przez zespół lub laboratorium. Źródła mają kontekst amerykański. Ćwiczenie nie ustala diagnozy, progów, wskazań do powtórzenia badania ani zmiany leczenia.


### 3.13. Testosteron całkowity i wolny: zachowaj rodzaj wyniku i sposób uzyskania

W ćwiczeniu odczytuj z raportu **testosteron całkowity**, **testosteron wolny oznaczony określoną metodą** oraz **testosteron wolny obliczony** jako odrębne zapisy. Wartość obliczona nie jest bezpośrednim oznaczeniem. W zaleceniach Endocrine Society [16] opisano znaczenie warunków pobrania i powtarzalności testosteronu całkowitego oraz sytuacje, w których interpretacja uwzględnia między innymi SHBG, czyli białko wiążące hormony płciowe. Źródło nie uzasadnia przepisywania liczby między różnymi rodzajami wyniku. Nie przeliczaj brakujących danych i nie przypisuj rozpoznania z jednego wydruku.

| Karta | Fikcyjna dokumentacja | Co można przekazać |
| --- | --- | --- |
| TW1 | Dwa wyniki testosteronu całkowitego mają tę samą jednostkę; przy jednym nie podano warunków pobrania. | Zapisz oba wyniki oraz brakujące warunki. Wspólna jednostka nie potwierdza pełnej porównywalności. |
| TW2 | Podsumowanie mówi „wolny oznaczony”, lecz laboratorium opisuje wartość obliczoną. | Zachowaj opis laboratorium i zaznacz rozbieżność nazwy. |
| TW3 | Raport zawiera wynik całkowity i komentarz o SHBG, ale nie zawiera wyniku wolnego. | Nie zastępuj wyniku wolnego wynikiem całkowitym ani komentarzem. Brak wyniku odnotuj osobno. |
| TW4 | Jeden raport podaje wartość wolną obliczoną, drugi wynik oznaczony metodą opisaną w raporcie. | Zapisz metodę przy każdej wartości; nie wyciągaj wniosku o zmianie stanu bez wyjaśnienia różnic. |

W [karcie testosteronu całkowitego i wolnego (CSV)](materialy/8_10_karta_testosteronu_calkowitego_i_wolnego.csv) zaznacz, gdzie masz metodę, gdzie jedynie nazwę w podsumowaniu i których warunków nie zapisano. Przykłady dotyczą przekazania dokumentacji, nie zalecają pobrania, stosowania progów ani leczenia.

### 3.14. Prolaktyna całkowita i wynik po PEG to odrębne pola

Jeżeli laboratorium uzupełniło oznaczenie prolaktyny o ocenę po wytrąceniu glikolem polietylenowym (PEG), przepisz oddzielnie **wynik wyjściowy**, **wynik po PEG w jednostce stężenia** oraz **procent odzysku**, o ile raport je zawiera. [Konsensus Pituitary Society](https://www.nature.com/articles/s41574-023-00886-5) [4] opisuje odzysk po PEG jako informację pomocną w ocenie udziału makroprolaktyny. Procent odzysku nie jest stężeniem, a wartość po PEG nie powinna bez sprawdzenia etykiety, metody i odniesienia zastępować wartości wyjściowej. Nie przeliczaj brakujących pól i nie stawiaj rozpoznania z etykiety „makroprolaktyna obecna”.

| Karta | Fikcyjna dokumentacja | Co można przekazać |
| --- | --- | --- |
| MP1 | Wydruk pokazuje stężenie wyjściowe i osobno stężenie po PEG, oba w tej samej jednostce. | Wymień oba z ich etykietami. Jednostka nie oznacza, że liczby można przepisać do jednego pola. |
| MP2 | W wyciągu podano tylko procent odzysku, bez stężenia po PEG. | Przekaż procent jako procent; stężenie po PEG nie jest dostępne w tym wyciągu. |
| MP3 | Wynik po PEG ma osobny zakres odniesienia; kolega przywołuje zakres z pola prolaktyny wyjściowej. | Zachowaj parę wynik i odniesienie z tego samego pola. Nie poprawiaj klasyfikacji na podstawie innego zakresu. |
| MP4 | W notatce napisano „PEG zlecono”. Nie ma wyniku ani adnotacji o wykonaniu. | Oddziel zlecenie od realizacji. Nie zaznaczaj obecności ani braku makroprolaktyny bez pełnego wyniku. |

W [karcie prolaktyny po PEG (CSV)](materialy/8_10_karta_prolaktyny_po_peg.csv) rozdziel wynik źródłowy, rodzaj danej i brakujące potwierdzenie. Dla MP2 sformułuj krótkie pytanie o pełny opis laboratoryjny, a dla MP4 wskaż, której czynności nie da się potwierdzić. To ćwiczenie dokumentacji; nie określa progów ani dalszych badań lub leczenia konkretnej osoby.

### 3.15. TSH i fT4: dwie wartości z odpowiednim kontekstem

W zestawieniu laboratoryjnym odczytaj osobno TSH i fT4, ich jednostki, zakresy odniesienia oraz czas pobrania. [Wytyczne European Thyroid Association](https://doi.org/10.1159/000491388) [17] opisują sytuacje, w których oznaczenie samego TSH może nie wykryć ośrodkowej niedoczynności tarczycy. Dlatego w ćwiczeniu nie zastępuj nieznanego fT4 informacją, że TSH mieści się w przedziale odniesienia. Nie rozpoznawaj choroby na podstawie pojedynczej pary: przy jej interpretacji znaczenie mają m.in. kompletność, kontekst kliniczny i możliwe przyczyny rozbieżności.

| Karta | Fikcyjna dokumentacja | Co można przekazać |
| --- | --- | --- |
| TF1 | TSH mieści się w podanym przedziale, a fT4 nie ma na wydruku. | Zachowaj wynik TSH i zaznacz brak fT4. Nie dopisuj wspólnego wniosku dla obu oznaczeń. |
| TF2 | TSH i fT4 mają różne daty pobrania, choć są na jednej stronie. | Podaj obie daty i oddziel, że wartości nie pochodzą z jednego pobrania. |
| TF3 | fT4 opisano jako poniżej przedziału, nie oznaczając TSH jako zwiększonego. | Przekaż obie etykiety, jednostki i kontekst. To opis rozbieżności, nie gotowe rozpoznanie. |
| TF4 | Podsumowanie mówi „kontrolę zaplanowano”, ale brak wyniku. | Oznacz plan jako plan, nie jako potwierdzenie powtarzalności wyniku. |

W [karcie pary TSH i fT4 (CSV)](materialy/8_10_karta_pary_tsh_ft4.csv) rozdziel wynik, datę, warunki oznaczenia i status uzgodnienia z osobą prowadzącą. Nie dopisuj decyzji terapeutycznej ani nie dobieraj progów z tego ćwiczenia.

### 3.16. GH: pojedyncze oznaczenie nie opisuje przebiegu próby

W dokumentacji rozdziel wynik pojedynczego oznaczenia hormonu wzrostu (GH) od wyników z kolejnych punktów próby dynamicznej. [Konsensus dotyczący akromegalii](https://doi.org/10.1007/s11102-023-01360-1) [18] omawia te dane w odrębnych kontekstach oraz wskazuje ograniczenia ich interpretacji. Przepisując wynik, zachowaj dokładną nazwę oznaczenia, jednostkę, moment pobrania i opis laboratorium. Jeżeli raport podaje najniższą wartość z serii, zachowaj tę etykietę; nie utożsamiaj jej z każdym pojedynczym pomiarem.

| Karta | Fikcyjna dokumentacja | Co można przekazać |
| --- | --- | --- |
| GD1 | Raport zawiera pojedynczy wynik GH, bez informacji o próbie. | Zapisz pojedyncze oznaczenie. Nie dopisuj przebiegu ani „nadiru”. |
| GD2 | Raport oznacza próbkę jako kontrolną w próbie, ale nie podaje momentu względem jej początku. | Zapisz podaną etykietę i brak dokładnego czasu. |
| GD3 | Podsumowanie wskazuje najniższy wynik z oznaczonych próbek, lecz jedna zaplanowana próbka jest niedostępna. | Przekaż minimum w dostępnej części i wymień lukę. Nie domniemuj pełnej obserwacji. |
| GD4 | W jednej notatce porównano wcześniejszy pojedynczy wynik z minimum z próby dynamicznej. | Oddziel oba źródła. Nie uznawaj różnicy liczb za prosty dowód zmiany stanu. |

W [karcie GH i próby dynamicznej (CSV)](materialy/8_10_karta_gh_i_proby_dynamicznej.csv) wskaż, co pochodzi z oznaczenia, co z podsumowania i czego nie można potwierdzić. Ćwiczenie nie określa protokołu, progów, rozpoznania ani dalszego leczenia.

### 3.17. Witamina D: pełna nazwa oznaczenia jest częścią wyniku

**Cel:** rozpoznać, czy dokument opisuje 25(OH)D, 1,25(OH)₂D czy wynik o nieustalonej nazwie. Stanowisko IFCC [19] rozróżnia metabolity i ich zastosowania. 25(OH)D służy do opisu stanu zaopatrzenia w witaminę D; stężenie biologicznie aktywnego 1,25(OH)₂D nie zastępuje oznaczenia 25(OH)D w tym pytaniu. Nazwy, jednostki i przedziały z oryginalnego raportu mają zostać przy wyniku. Nie przeliczaj wartości jednego metabolitu na wynik drugiego.

| Karta | Fikcyjna sytuacja | Co przekazać |
| --- | --- | --- |
| WD1 | W wypisie napisano „witamina D bez odchyleń”. Załącznik opisuje tylko 1,25(OH)₂D. | Przekaż nazwę faktycznego oznaczenia. Nie zamieniaj go na wynik 25(OH)D ani nie wnioskuj o całym stanie zaopatrzenia. |
| WD2 | Notatka podaje wartość 25(OH)D bez jednostki; obok jest wynik innego metabolitu z jednostką. | Nie przenoś jednostki z sąsiedniej pozycji. Poproś o oryginalne pola wyniku. |
| WD3 | Dwa laboratoria podały 25(OH)D w różnych jednostkach, z innymi metodami i przedziałami odniesienia. | Ustal jednostki oraz metody przed porównaniem. Samo przeliczenie jednostki nie harmonizuje różnych metod. |
| WD4 | Skierowanie opisuje pytanie o metabolizm witaminy D, ale skan zawiera tylko wartość z uciętą nazwą. | Nie odgaduj metabolitu z pytania na skierowaniu. Zapisz brak i pozostaw interpretację po odzyskaniu pełnego raportu. |

W [karcie metabolitów witaminy D (CSV)](materialy/8_10_karta_metabolitow_witaminy_d.csv) zapisz oznaczenie, jednostkę, metodę, jeżeli jest podana, oraz informację, której brakuje. W WD1 sformułuj jedno zdanie, które nie przypisuje prawidłowości nieoznaczonemu metabolitowi. Cztery przypadki są fikcyjne. Nie stosujemy progów, wskazań do zlecania testów ani zaleceń suplementacji.

### 3.18. Peptyd C i glikemia: para z jednego kontekstu

**Cel:** zauważyć, kiedy dwa wyniki pochodzą z tego samego pobrania, a kiedy zestawiono je dopiero w podsumowaniu. Konsensus ADA/EASD dla dorosłych [20, ryc. 1] w omawianej sytuacji różnicowania typu cukrzycy przedstawia interpretację peptydu C razem z równocześnie oznaczoną glukozą i z informacją o czasie od posiłku. W raporcie zachowaj rodzaj próby, czas pobrania, jednostki obu wyników i odnotowane warunki. Nie podstawiaj wcześniejszej glikemii, wyniku z innego urządzenia ani zapisu o posiłku z innego dnia.

| Karta | Fikcyjna sytuacja | Co można przekazać |
| --- | --- | --- |
| PC1 | Dokumentacja jawnie wiąże peptyd C i glukozę z tym samym pobraniem oraz podaje informację o ostatnim posiłku. | Zachowaj parę i udokumentowany kontekst. To nie jest samodzielna klasyfikacja typu cukrzycy. |
| PC2 | Glukoza pochodzi z porannego pobrania, a peptyd C z późniejszego. Oba wyniki wpisano obok siebie. | Podaj osobne czasy. Nie nazywaj ich wynikami równoczesnymi. |
| PC3 | Na raporcie widnieje peptyd C, a w rozmowie wspomniano o odczycie glukozy bez godziny i rodzaju pomiaru. | Rozdziel wynik laboratoryjny i relację. Równoczesności nie potwierdzono. |
| PC4 | Jeden raport opisuje próbę stymulowaną, drugi podaje wyłącznie godzinę pobrania. | W drugim raporcie rodzaj próby pozostaje nieznany. Nie przedstawiaj obu wartości jako dwóch pomiarów w tym samym protokole. |

Na [karcie peptydu C i glikemii (CSV)](materialy/8_10_karta_peptydu_c_i_glikemii.csv) zapisz odrębnie: co oznaczono, kiedy, z jakim kontekstem i czego nie ustalono. Dla PC2 i PC3 przygotuj dwa zdania do przekazania bez imputowania brakującej glikemii. Ćwiczenie opiera się na fikcyjnych raportach. Nie ustalamy progów, sposobu zlecania badania ani zmiany leczenia.

### 3.19. Tyreoglobulina po leczeniu raka tarczycy: wynik, przeciwciała i porównywalność

**Cel:** rozdzielić wartość tyreoglobuliny (Tg), informację o przeciwciałach anty-Tg (TgAb) i warunki porównania kolejnych pomiarów. Zalecenie ATA dla dorosłych po leczeniu zróżnicowanego raka tarczycy [21, zalecenie 47] omawia Tg i TgAb oddzielnie: obecność przeciwciał może zakłócać część oznaczeń Tg, a wyniki seryjne zależą od metody. Nie używaj wyniku TgAb z innej daty zamiast informacji z bieżącego pobrania. Jeśli oceniasz opis trendu, sprawdź nazwę oznaczenia, daty, metodę i jednostki oraz kontekst leczenia i TSH podany w dokumentacji. Wspólna jednostka nie potwierdza zgodności metod. Bez tych informacji opisz brak, zamiast potwierdzać trend.

| Karta | Fikcyjna sytuacja | Co można przekazać |
| --- | --- | --- |
| TG1 | Z dwóch udokumentowanych pobrań są Tg i TgAb. Raporty identyfikują to samo laboratorium, metodę i jednostkę. | Dane techniczne można zestawić wraz z odnotowanym kontekstem. Z liczb nie wynika samoistnie rozpoznanie ani sposób leczenia. |
| TG2 | Bieżące Tg opisano bez TgAb. W karcie jest wcześniejszy wpis „TgAb nie wykryto”. | Oddziel daty. Nie opisuj bieżącej próbki jako wolnej od przeciwciał na podstawie starego wpisu. |
| TG3 | Dwa wyniki Tg mają tę samą jednostkę, ale pochodzą z różnych metod. | Zapisz fakt zmiany metody; nie nazywaj różnicy między liczbami potwierdzonym trendem. |
| TG4 | W raporcie Tg i TgAb są osobnymi pozycjami, ale skrót w notatce zawiera tylko słowo „tyreoglobulina” bez oznaczenia pola. | Wróć do raportu źródłowego. Nie podstawiaj wyniku przeciwciał w miejsce Tg. |

W [karcie Tg i TgAb (CSV)](materialy/8_10_karta_tyreoglobuliny_i_przeciwcial.csv) ustal dla TG2, której informacji brakuje dla aktualnego pobrania, a dla TG3, co ogranicza porównanie. Ćwiczenie dotyczy przekazania dokumentacji po leczeniu zróżnicowanego raka tarczycy u dorosłych. Nie jest planem badań, nie obejmuje progów i nie powinno być automatycznie stosowane po innym leczeniu tarczycy.

### 3.20. Audyt rozbieżności: aktualizacja ADA 2027

W nowym wydaniu [ADA Standards of Care 2027, rozdział 6](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic) omówiono zakłócenia i rozbieżności między A1C a innymi miarami glikemii. [Rozdział 7](https://diabetesjournals.org/care/article/50/Supplement_1/S172/173027/7-Diabetes-Technology-Standards-of-Care-in) opisuje sytuacje, w których odczyt CGM może być niezgodny z glikemią krwi i konieczny jest dostęp do pomiaru glukometrem. Są to aktualne odsyłacze uzupełniające wydanie 2026 wymienione w poprzednich przykładach. Ćwiczenie nie wykorzystuje ich jako instrukcji decyzji o leczeniu.

| Karta | Fikcyjna dokumentacja | Weryfikacja |
| --- | --- | --- |
| A1 | A1C i CGM opisują różne okresy obserwacji | Zapisz oba okresy; nie ogłaszaj zgodności lub niezgodności bez kontekstu. |
| A2 | Przy zmianie sensora nastąpiła przerwa transmisji | Zapisz brakujące dane i zgłoś do oceny; nie interpoluj wyniku domyślnie. |
| A3 | Rozbieżne A1C z dwóch metod | Ustal metodę, jednostkę, zakres i potencjalne zakłócenia z pracownią. |
| A4 | W raporcie przyjęto GMI jako równoważne oznaczeniu laboratoryjnemu A1C | Oznacz odrębne pochodzenie wskaźników; nie zamieniaj ich w dokumentacji. |
| A5 | Zgłoszona trudność z uzyskaniem leków, brak poprawy | Zachowaj neutralny opis dostępu i okresu bez przypisywania winy. |
| A6 | Nagłe niepokojące objawy i rozbieżne odczyty | Właściwa pilna ocena, bez oczekiwania na warsztatowe ustalenie przyczyny. |

[Interaktywny H5P – mapa pozornej oporności](h5p/08_10_mapa_pozornej_opornosci.h5p) łączy cztery klikalne pola, wybierane etapy, autorski GIF (4 klatki, 3,2 s, bez zapętlenia) i trzy decyzje z objaśnieniami. Alternatywa tekstowa: wynik, okres, metoda, kontekst. Student przygotowuje krótką notatkę do przekazania zespołowi, w której oddziela dane, braki i pytania, bez decyzji terapeutycznych. Pakiet content-only wymaga bibliotek z manifestu; test działania w Moodle pozostaje do wykonania. Źródła ADA 2027 odczytano 26.12.2026.

## 4. Źródła i granice zastosowania

1. McEvoy JW, McCarthy CP, Bruno RM, et al. 2024 ESC Guidelines for the management of elevated blood pressure and hypertension. Eur Heart J. 2024;45(38):3912–4018. [Część o nadciśnieniu opornym i pozornej oporności](https://academic.oup.com/eurheartj/article/45/38/3912/7741010). Wydanie EN, kontekst europejski; odczyt 6 XII 2026.
2. Endocrine Society. [Primary Aldosteronism: An Endocrine Society Clinical Practice Guideline](https://www.endocrine.org/clinical-practice-guidelines/primary-aldosteronism-2). 14 VII 2025. Wydanie EN, odczyt 6 XII 2026. Przywołano wyłącznie jako źródło przykładu możliwej przyczyny; ćwiczenie nie ustala wskazań do badań hormonalnych.

3. Centanni M, Duntas L, Feldt-Rasmussen U, et al. ETA guidelines for the use of levothyroxine sodium preparations in monotherapy to optimize the treatment of hypothyroidism. Eur Thyroid J. 2025;14(4):e250123. [Pełna publikacja](https://pmc.ncbi.nlm.nih.gov/articles/PMC12323320/). Części o zmianie preparatu, jedzeniu i interakcjach, EN; odczyt 6 XII 2026.

4. Petersenn S, Fleseriu M, Casanueva FF, et al. Diagnosis and management of prolactin-secreting pituitary adenomas: a Pituitary Society international Consensus Statement. Nat Rev Endocrinol. 2023;19:722–740. [doi:10.1038/s41574-023-00886-5](https://doi.org/10.1038/s41574-023-00886-5). Ocena biochemiczna i powiązanie z obrazowaniem, EN; odczyt 6 XII 2026.

5. Giustina A, Biermasz N, Casanueva FF, et al. Consensus on criteria for acromegaly diagnosis and remission. Pituitary. 2024;27:7–22. [doi:10.1007/s11102-023-01360-1](https://doi.org/10.1007/s11102-023-01360-1). Części o oznaczeniach i dalszej obserwacji, EN; odczyt 6 XII 2026.

6. Melmed S, di Filippo L, Fleseriu M, et al. [Consensus on acromegaly therapeutic outcomes: an update](https://www.nature.com/articles/s41574-025-01148-2). Nat Rev Endocrinol. 2025;21(11):718–737. doi:10.1038/s41574-025-01148-2. Zakres: interpretacja obserwacji po leczeniu, EN; odczyt 6 XII 2026.

7. Fleseriu M, Auchus R, Bancos I, et al. Consensus on diagnosis and management of Cushing’s disease: a guideline update. Lancet Diabetes Endocrinol. 2021;9(12):847–875. [doi:10.1016/S2213-8587(21)00235-7](https://doi.org/10.1016/S2213-8587(21)00235-7). Zakres: pora późnowieczornego oznaczenia w ślinie i ograniczenia zespołu interpretującego. EN; odczyt 6 XII 2026.

8. Nieman LK, Biller BMK, Findling JW, et al. The diagnosis of Cushing’s syndrome: an Endocrine Society clinical practice guideline. J Clin Endocrinol Metab. 2008;93(5):1526–1540. [doi:10.1210/jc.2008-0125](https://pmc.ncbi.nlm.nih.gov/articles/PMC2386281/). Sekcja o UFC, kompletności i ograniczeniach interpretacji; historyczne źródło EN, zestawione z konsensusem [7]. Odczyt 6 XII 2026.

9. Bilezikian JP, Khan AA, Silverberg SJ, et al. Evaluation and Management of Primary Hyperparathyroidism: Summary Statement and Guidelines from the Fifth International Workshop. J Bone Miner Res. 2022;37(11):2293–2314. [doi:10.1002/jbmr.4677](https://onlinelibrary.wiley.com/doi/full/10.1002/jbmr.4677). Punkty 1 i 3.1; stanowisko międzynarodowe EN, odczyt 6 XII 2026. Przywołano rozdzielenie rodzajów oznaczeń, nie sformułowano zaleceń klinicznych.

10. Lenders JWM, Duh QY, Eisenhofer G, et al. Pheochromocytoma and Paraganglioma: an Endocrine Society Clinical Practice Guideline. J Clin Endocrinol Metab. 2014;99(6):1915–1942. [Wydanie EN, zalecenia 1.1 i 1.3](https://academic.oup.com/jcem/article/99/6/1915/2537399). Odczyt 6 XII 2026. Przywołano jedynie rozróżnienie materiału i kontekstu przedziału, nie algorytm diagnostyczny.

11. American Diabetes Association Professional Practice Committee. 7. Diabetes Technology: Standards of Care in Diabetes—2026. Diabetes Care. 2026;49(Suppl 1). [doi:10.2337/dc26-s007](https://doi.org/10.2337/dc26-s007). Zalecenie 7.10 i omówienie ograniczeń pomiaru; wydanie EN, kontekst amerykański. Odczyt 6 XII 2026.

12. Bornstein SR, Allolio B, Arlt W, et al. Diagnosis and Treatment of Primary Adrenal Insufficiency: an Endocrine Society Clinical Practice Guideline. J Clin Endocrinol Metab. 2016;101(2):364–389. [doi:10.1210/jc.2015-1710](https://doi.org/10.1210/jc.2015-1710). Wybrane aspekty dokumentacji i metod oznaczenia, wydanie EN; odczyt 6 XII 2026.

13. Javorsky BR, Raff H, Carroll TB, et al. New Cutoffs for the Biochemical Diagnosis of Adrenal Insufficiency after ACTH Stimulation using Specific Cortisol Assays. J Endocr Soc. 2021;5(4):bvab022. [doi:10.1210/jendso/bvab022](https://doi.org/10.1210/jendso/bvab022). Badanie porównawcze metod, EN; odczyt 6 XII 2026. Przywołano zależność między metodą i interpretacją, nie progi kliniczne.

14. American Diabetes Association Professional Practice Committee. 2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2026. Diabetes Care. 2026;49(Suppl 1):S27–S49. [doi:10.2337/dc26-s002](https://doi.org/10.2337/dc26-s002). Pkt 2.3–2.4; odczyt 6 XII 2026.

15. National Glycohemoglobin Standardization Program. [HbA1c Assay Interferences](https://ngsp.org/interf.asp). Tabela metod i wariantów; odczyt 6 XII 2026. Materiał techniczny EN; nie stanowi oceny indywidualnego wyniku.

16. Bhasin S, Brito JP, Cunningham GR, et al. Testosterone Therapy in Men With Hypogonadism: An Endocrine Society Clinical Practice Guideline. J Clin Endocrinol Metab. 2018;103(5):1715–1744. [doi:10.1210/jc.2018-00229](https://doi.org/10.1210/jc.2018-00229). Zakres: kontekst warunków i sposobu oznaczania u dorosłych mężczyzn, EN; odczyt 6 XII 2026.

17. Persani L, Brabant G, Dattani M, et al. 2018 European Thyroid Association (ETA) Guidelines on the Diagnosis and Management of Central Hypothyroidism. Eur Thyroid J. 2018;7(5):225–237. [doi:10.1159/000491388](https://doi.org/10.1159/000491388). Stanowisko europejskie EN, sekcja diagnostyczna; odczyt 6 XII 2026.

18. Giustina A, Biermasz N, Casanueva FF, et al. Consensus on criteria for acromegaly diagnosis and remission. Pituitary. 2024;27:7–22. [doi:10.1007/s11102-023-01360-1](https://doi.org/10.1007/s11102-023-01360-1). Konsensus międzynarodowy, EN; zakres: kontekst oznaczeń biochemicznych, odczyt 6 XII 2026.

19. Makris K, Bhattoa HP, Cavalier E, et al. Recommendations on the measurement and the clinical use of vitamin D metabolites and vitamin D binding protein: a position paper from the IFCC Committee on Bone Metabolism. Clin Chim Acta. 2021;517:171–197. [doi:10.1016/j.cca.2021.03.002](https://pmc.ncbi.nlm.nih.gov/articles/PMC8080555/). Stanowisko międzynarodowe EN, zakres: identyfikacja i porównywalność oznaczeń. Odczyt 6 XII 2026.

20. Holt RIG, DeVries JH, Hess-Fischl A, et al. The Management of Type 1 Diabetes in Adults. The Updated 2026 Consensus Report by the American Diabetes Association (ADA) and the European Association for the Study of Diabetes (EASD). Diabetes Care. 2026;49(12):2124–2165. [doi:10.2337/dci26-0122](https://diabetesjournals.org/care/article/doi/10.2337/dci26-0122/172498). Wydanie EN, ryc. 1; odczyt 6 XII 2026. Przywołano kontekst laboratoryjny w opiece nad dorosłymi, nie algorytm leczenia.

**Do uzupełnienia:** kolejne przykłady endokrynologiczne, granice konsultacji i niezależna recenzja kliniczna. Nie testowano importu Moodle.
21. Ringel MD, Sosa JA, Baloch Z, et al. 2025 American Thyroid Association Management Guidelines for Adult Patients with Differentiated Thyroid Cancer. Thyroid. 2025;35(8):841–985. [doi:10.1177/10507256251363120](https://pmc.ncbi.nlm.nih.gov/articles/PMC13090833/). Zalecenie 47 i omówienie metod Tg/TgAb, wydanie EN; odczyt 6 XII 2026. Przywołano porównywalność raportów, nie zalecenia leczenia.

22. American Diabetes Association. Standards of Care in Diabetes—2027, rozdz. [6](https://diabetesjournals.org/care/article/50/Supplement_1/S144/173032/6-Glycemic-Goals-Hypoglycemia-and-Hyperglycemic), [7](https://diabetesjournals.org/care/article/50/Supplement_1/S172/173027/7-Diabetes-Technology-Standards-of-Care-in). Diabetes Care. 2027;50(Suppl 1). EN; odczyt 26.12.2026. Zakres: porównywalność miar glikemii i ograniczenia techniczne.
