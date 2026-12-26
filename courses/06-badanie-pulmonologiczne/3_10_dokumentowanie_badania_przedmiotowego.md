# 3.10. Dokumentowanie badania przedmiotowego

**Status:** szkic do niezależnego przeglądu klinicznego i pilotażu w Moodle. Ćwiczenie polega na redagowaniu fikcyjnych notatek. Nie uczy stawiania rozpoznań, samodzielnej kwalifikacji ani zastępowania lokalnych zasad dokumentowania.

## 1. Cel: inna osoba ma wiedzieć, co zrobiono i co stwierdzono

Po ćwiczeniu uczestnik potrafi:
1. rozróżnić własną obserwację, relację osoby badanej i informację z wcześniejszego zapisu;
2. opisać metodę, obszar i stronę bez dopisywania wyniku niezbadanemu obszarowi;
3. wskazać warunki i ograniczenia istotne dla porównania kolejnych zapisów;
4. osobno ująć spostrzeżenie i wniosek wymagający dalszej oceny.

Podręcznik *Clinical Methods* odróżnia oglądanie, badanie palpacyjne, opukiwanie i osłuchiwanie klatki piersiowej [1]. W tym warsztacie każdą obserwację przypisuj do tej czynności, której naprawdę dotyczy. Ogólny opis czynności nie jest aktualną wytyczną kliniczną. Brytyjska norma zawodowa GMC podkreśla czytelność, dokładność i bliskość zapisu względem zdarzenia; jako elementy zwykle istotne wskazuje m.in. odpowiednie ustalenia kliniczne, autora oraz czas utworzenia [2]. Przywołano ją jako punkt odniesienia do nauki, nie jako polski akt prawny ani instrukcję dla wszystkich zawodów.

## 2. Znaczenie krótkich sformułowań

| Zapis | Co wolno z niego wnioskować | Czego nie dopisywać |
| --- | --- | --- |
| „W prawym dolnym polu tylnym zapisano określoną cechę osłuchową” | Opis dotyczy danej strony, obszaru i metody. | Że ustalono przyczynę albo że lewa strona była prawidłowa. |
| „Tylne pola niebadane; osoba nie mogła przyjąć pozycji” | Ocenę w tym obszarze ograniczały warunki badania. | „Obustronnie bez zmian”. |
| „Osoba zgłasza gorszą tolerancję wysiłku” | To relacja osoby badanej, z jej zakresu doświadczenia. | Że samodzielnie zmierzono tolerancję wysiłku. |
| „Poprzednia notatka nie określa strony; dziś cechę opisano po prawej” | Dzisiejszy zapis jest umiejscowiony. | Że wynik po prawej stronie jest nowy lub że różnica została potwierdzona. |

~~~mermaid
flowchart TD
    A["Ustal źródło i czas informacji"] --> B["Zapisz metodę, stronę i obszar"]
    B --> C{"Czy ocena objęła deklarowany zakres?"}
    C -->|Tak| D["Zapisz wyłącznie zaobserwowany wynik"]
    C -->|Nie| E["Nazwij obszar pominięty i znane ograniczenie"]
    D --> F["Oddziel obserwację od interpretacji"]
    E --> F
~~~

**Wariant tekstowy:** ustal źródło i czas. Następnie zapisz metodę oraz umiejscowienie. Opisz to, co stwierdzono; wskaż odrębnie, czego nie oceniono lub czego nie da się rozstrzygnąć.

## 3. Warsztat: popraw cztery fikcyjne notatki

| Karta | Materiał do odczytu | Co trzeba poprawić |
| --- | --- | --- |
| D1 | Osłuchiwanie objęło przednie pola. W szkicu wpisano „całość klatki bez odchyleń”. | Ogranicz zapis do zbadanych pól. Nie dopisuj wyniku dla pól tylnych. |
| D2 | W opukiwaniu po prawej opisano cechę, ale w przekazaniu wpisano ją jako wynik osłuchiwania. | Przywróć właściwą metodę i umiejscowienie; nie zmieniaj obserwacji w rozpoznanie. |
| D3 | Osoba zgłasza zmianę, a autor notatki nie wykonał pomiaru. | Wskaż relację osoby oraz brak pomiaru; nie wpisuj zera ani normy. |
| D4 | Poprzedni i bieżący zapis dotyczą różnych pozycji, a wcześniejszy nie podaje obszaru. | Opisz warunki i ograniczoną porównywalność; nie nazywaj tego poprawą ani pogorszeniem bez dalszych danych. |

Pracuj na [karcie zapisu badania (CSV)](materialy/3_10_karta_zapisu_badania.csv) albo na papierze. Ułóż zwięzłe zdanie o tym, co wiadomo, i drugie o ograniczeniu. Partner wskazuje, czy z notatki można odtworzyć źródło, miejsce i warunki obserwacji. Uczestnicy nie wprowadzają prawdziwych danych osobowych. [Dwanaście pytań GIFT](question-bank/3_10.gift) służy do samokontroli.

### 3.1. Kiedy dwie liczby są porównywalnymi obserwacjami?

Dwie notatki mogą podawać częstość oddechów w tej samej jednostce, lecz opisywać odmienne warunki: inną fazę aktywności, inny sposób uzyskania liczby albo inny czas obserwacji. Zapis „oddechy/min” nie mówi sam, czy liczbę policzono, odczytano z urządzenia czy przejęto z wcześniejszej dokumentacji. Cecha jakościowa, np. „oddech okresowo nieregularny” w opisanym czasie, odpowiada na inne pytanie i nie zastępuje wartości ilościowej.

Badanie eksperymentalne Hilla i współautorów u dorosłych wykazało różnice oszacowań związane m.in. z długością obserwacji [3]. Używamy go tu, aby uzasadnić zapis metody i czasu oraz ostrożność przy porównaniach. Nie przenosimy liczbowych efektów na poszczególnych pacjentów i nie wyprowadzamy z tego badania progów ani instrukcji prowadzenia oceny.

| Karta | Fikcyjna notatka | Co można porównać? |
| --- | --- | --- |
| M1 | W obu zapisach widnieje 18/min, ale pierwszy dotyczy spoczynku, drugi okresu po aktywności. | Zgodna jest wartość liczbowa. Nie oznacza to zgodnych warunków ani niezmienionego stanu. |
| M2 | W pierwszym zapisie jest liczba z urządzenia, w drugim liczba uzyskana ręcznie, bez opisu okna obserwacji. | Oznacz odrębne źródła i brak opisu metody. Nie interpretuj samej różnicy jako zmiany stanu. |
| M3 | W notatce wpisano „nieregularny rytm” bez wartości ilościowej. | Zachowaj obserwację jakościową. Nie dopisuj liczby ani nie zakładaj, że częstość oceniono. |
| M4 | Wcześniejszą wartość przeniesiono z notatki poprzedniego dnia. W bieżącej ocenie pomiaru nie wykonano. | Zachowaj datę i źródło poprzedniej wartości. Nie zapisuj jej jako bieżącego pomiaru. |

Przy pomocy [karty kontekstu liczby (CSV)](materialy/3_10_karta_kontekstu_liczby.csv) wypisz: **wartość i jednostkę / rzeczywiste źródło / moment i warunki / element, którego brakuje**. Następnie sformułuj jeden wniosek, który jest możliwy na podstawie danych. To analiza fikcyjnych zapisów, nie ćwiczenie kliniczne na uczestnikach.

### 3.2. Jak zachować rzetelność nazewnictwa osłuchowego?

Termin osłuchowy opisuje zaobserwowaną cechę. Jeżeli w notatce nazwano ją jednym słowem, sprawdź, czy podano miejsce i fazę oddechu, o ile je odnotowano. Wypowiedź pacjenta „słyszę świst” zapisz jako relację. Nie zamieniaj jej automatycznie w udokumentowaną obserwację osłuchową.

W badaniu Melbye i współautorów dwunastu lekarzy klasyfikowało dźwięki z nagrań. Zgodność ocen była wyższa przy szerszych kategoriach niż przy niektórych bardziej szczegółowych rozróżnieniach [4]. To wynik dotyczący zgodności opisów w warunkach badania, nie dowód trafności rozpoznań u konkretnych pacjentów ani sposób na rozstrzygnięcie każdego sporu o nazewnictwo. Ćwiczenie uczy zachowywać dokładność, którą rzeczywiście uzasadnia zapis, bez dopisywania szczegółów.

| Karta | Fikcyjna sytuacja | Jak zapisać to wiernie? |
| --- | --- | --- |
| O1 | Osoba zgłasza świst w domu, a w dokumentacji nie ma wyniku osłuchiwania. | Oddziel relację osoby od stanu dokumentacji. Nie wpisuj ani dodatniego, ani ujemnego wyniku osłuchowego. |
| O2 | Dwóch czytających nagranie różni się co do podtypu dźwięku, lecz zgadza co do szerszej kategorii. | Zachowaj wspólną kategorię i odnotuj rozbieżność. Nie wybieraj podtypu samodzielnie. |
| O3 | W jednym zapisie podano stronę i fazę, w drugim tylko nazwę cechy. | Nie uzupełniaj drugiej notatki informacją z pierwszej bez potwierdzenia, że dotyczy tej samej obserwacji. |
| O4 | Obserwacja po prawej została przepisana jako obustronna. | Przywróć udokumentowaną stronę; o drugiej zapisz tylko to, co rzeczywiście wiadomo. |

Wypełnij [kartę nazewnictwa (CSV)](materialy/3_10_karta_nazewnictwa_osluchowego.csv). Najpierw wskaż **źródło i metodę**, potem miejsce i fazę, jeżeli są znane, a na końcu samą cechę i granicę rozróżnienia. W scenach fikcyjnych nie próbuj rozpoznawać choroby z pojedynczego sformułowania.

### 3.3. Pracownia A: korekta notatki bez utraty historii zdarzenia

Uczestnik otrzymuje fikcyjną dokumentację w dwóch wersjach. Nie korzysta z rzeczywistego systemu medycznego i nie wprowadza prawdziwych danych. Zadaniem jest zachowanie możliwości odtworzenia sposobu, w jaki powstała informacja. W szczególności nie wystarczy uzyskać prawidłową końcową wersję, jeśli odbiorca nie wie, że wcześniej otrzymał zapis błędny. Każda wersja karty szkoleniowej zawiera fikcyjny identyfikator autora, czas zdarzenia, czas sporządzenia i powód sprostowania. W rzeczywistej praktyce wymagania formalne i techniczne zależą od rodzaju dokumentacji, uprawnienia osoby oraz obowiązujących przepisów.

Polska regulacja dotycząca dokumentacji medycznej (rozporządzenie MZ z 6 kwietnia 2020 r., [tekst jednolity Dz.U. 2026 poz. 1391](https://eli.gov.pl/eli/DU/2026/1391/ogl) oraz [nowelizacja Dz.U. 2026 poz. 1573](https://eli.gov.pl/eli/DU/2026/1573/ogl)) uwzględnia m.in. wymagania dotyczące bezpieczeństwa i dostępu osób uprawnionych. Wdrażanie konkretnego procesu należy poprzedzić weryfikacją aktualnego brzmienia, zakresu i dat wejścia w życie przepisów. Pracownia nie zastępuje instrukcji prowadzenia rzeczywistej dokumentacji ani nie jest podstawą do samodzielnego zmieniania cudzego wpisu.

| Karta | Pierwszy zapis | Informacja pozwalająca na korektę |
| --- | --- | --- |
| K1 | „Badanie tylnej powierzchni klatki po stronie lewej” | Autor potwierdził błędnie wprowadzoną stronę, faktycznie zapis dotyczył prawej |
| K2 | „Czas badania 14:10” | 14:10 było czasem sporządzenia notatki, obserwację wykonano o 13:45 |
| K3 | „Nie stwierdzono cechy w całej klatce” | Oceniono tylko przednie pola, a tylna część nie była możliwa do zbadania |
| K4 | Jeden pomiar przedstawiono jako nową obserwację przy kolejnej wizycie | Sprawdzono, że został przeniesiony z poprzedniej dokumentacji |
| K5 | W raporcie ustnym pomylono jednostkę | Odbiorca potwierdził, że usłyszał błędną wersję |

Do każdej karty przygotuj sprostowanie zawierające zakres korekty, jej podstawę, czas i sposób ponownego przekazania, jeśli to konieczne. W przypadku K1 i K5 uwzględnij, że odbiorca może już korzystać z nieaktualnej wersji informacji. Nie przekazuj sprostowania przypadkowym kanałem ani osobom, których nie dotyczy. Nie rozwiązuj problemu przez dopisanie kolejnej sprzecznej obserwacji bez wskazania, która wersja należy do tej samej czynności. Uczestnik ma potrafić nazwać, co jest nadal niepewne, oraz komu przysługuje prawo dokonania korekty w rzeczywistym środowisku.

### 3.4. Pracownia B: opis pomiaru pulsoksymetrycznego jako dokumentu źródłowego

Pulsoksymetr przybliża wysycenie hemoglobiny tlenem na podstawie sygnału optycznego. Nie jest samodzielnym narzędziem do potwierdzenia lub wykluczenia wszystkich przyczyn zaburzeń oddychania. FDA omawia ograniczenia odczytów, między innymi związane z krążeniem obwodowym, cechami skóry, jej temperaturą oraz lakierem na paznokciach [5]. FDA zwraca uwagę na problem różnic dokładności zależnych od pigmentacji skóry. Nie wprowadzamy z tego powodu uniwersalnej korekty liczbowej i nie ustalamy w tym ćwiczeniu żadnego progu pozwalającego odroczyć pomoc. Nie wykonujemy pomiarów na uczestnikach i nie podajemy tlenu.

| Fikcyjna karta | Co należy zachować w notatce | Czego nie rozstrzyga wynik |
| --- | --- | --- |
| P1 | Czas odczytu, jednostka, źródło, warunki; raport wspomina o słabym sygnale | Nie przesądza, czy odczyt odzwierciedla rzeczywistą saturację |
| P2 | Jeden zapis podczas tlenoterapii, drugi bez informacji o tlenie | Sama różnica nie opisuje odpowiedzi na tlen |
| P3 | Urządzenie nie podało wartości, ale opisano nasilającą się duszność | Brak wartości nie wyklucza nagłego zagrożenia |
| P4 | Osoba przytacza odczyt domowy, autor notatki nie widział urządzenia | Relacja nie jest potwierdzeniem samodzielnie wykonanego pomiaru |
| P5 | Wynik laboratoryjny i wskazanie pulsoksymetru oznaczono tak samo | Trzeba odróżnić metody i pochodzenie obu wartości |

Porównaj zapis „SpO2 96%, stan prawidłowy” z zapisem „według relacji osoby odczyt urządzenia wyniósł 96%, godzina pomiaru nieustalona; obecne dolegliwości przekazano właściwemu zespołowi”. W tym przykładzie liczba jest fikcyjna i nie stanowi normy. Druga notatka dokładniej określa zakres wiedzy, ale nie może być automatycznym wzorem dla każdej sytuacji. Jeśli wystąpi nagłe zagrożenie, uruchomienie właściwej pomocy ma pierwszeństwo przed kompletowaniem notatki. W Polsce w sytuacji alarmowej poza placówką stosuje się numer 999 lub 112; w placówce lokalną ścieżkę zgodną z rolą zawodową.

### 3.5. Pracownia C: arytmetyczna kontrola czasu, zakresu i braków

Każdy zespół otrzymuje pięć kart z syntetycznymi informacjami. Nie oblicza się wymaganej częstotliwości pomiarów i nie ustala klinicznych progów. Rachunki służą wyłącznie wychwyceniu niespójnego zapisu. Prowadzący podaje na początku definicję mianownika, ponieważ zmiana definicji może całkowicie zmienić wynik kontroli.

| Karta | Dane do sprawdzenia | Rozwiązanie |
| --- | --- | --- |
| A1 | Obserwacja 08:42, wpis 09:07 | Odstęp 25 minut, nie czas trwania badania |
| A2 | Cztery z sześciu umownych obszarów oznaczono jako rzeczywiście zbadane | Około 66,7% obszarów; nie procent prawidłowego wyniku i nie standard liczby pól |
| A3 | Jednostka „na minutę”, w zapisie treningowym 9 zdarzeń przez 30 sekund | Matematyczne przeliczenie na 18/min, nie dowód prawidłowego pomiaru |
| A4 | W dziesięciu fikcyjnych rekordach odnotowano osiem czasów, sześć metod i cztery ograniczenia | 80%, 60% i 40% wszystkich rekordów; nie wiadomo, ile ma wszystkie trzy pola |
| A5 | Zdarzenie o 23:55, wpis o 00:14 następnego dnia | 19 minut z uwzględnieniem zmiany daty |

Przy karcie A3 wyjaśnij różnicę między rachunkiem a wiarygodnością jego podstawy. Przeliczenie jest poprawne tylko dla podanego fikcyjnego okna i liczby, nie potwierdza sposobu obserwacji, stabilności rytmu ani trafności klinicznej. W karcie A4 uczestnik nie przypisuje brakujących wartości do poszczególnych rekordów: z samych trzech sum nie można odtworzyć pełnej tabeli. Nie jest również uprawnione uznanie każdego rekordu bez informacji o ograniczeniach za przypadek błędu; najpierw ustala się, jakie pola powinny być uzupełnione i kiedy rzeczywiście wystąpiło ograniczenie.

W drugiej rundzie prowadzący zmienia mianownik: cztery z ośmiu wpisów z czasem zawierają również określony rodzaj adnotacji. Wynik wynosi 50% w tak określonej grupie, nie 50% wszystkich pierwotnych dziesięciu rekordów. Zapis wyniku musi zawierać oba liczebniki, aby odbiorca mógł wykonać kontrolę samodzielnie.

### 3.6. Pracownia D: nazwa obszaru i jego wizualne odniesienie

**Grafika źródłowa:** [Anatomia płuc, na podstawie ilustracji 962 z Gray's Anatomy](https://commons.wikimedia.org/wiki/File:Lungs_anatomy.png), wydanie amerykańskie z 1918 r., opis EN/NL, Wikimedia Commons; domena publiczna, autorzy i historia adaptacji wskazani na stronie pliku. Weryfikacja 26.12.2026. **Opis alternatywny:** schemat anatomiczny pokazujący płuca, oskrzela i główne struktury naczyniowe. Odsyłacz do pliku źródłowego, bez pobierania lub kopiowania. Historyczna rycina pomaga odróżnić nazwę struktury od miejsca obserwacji na powierzchni klatki. Nie wyznacza samodzielnie miejsca badania ani przebiegu choroby.

Prowadzący rysuje autorski, neutralny szkic przodu i tyłu tułowia, oznaczając strony z perspektywy osoby badanej. Nie wykonujemy żadnej czynności na uczestnikach. Każdy student porównuje słowny opis trzech kart z własnym rysunkiem. Sprawdza, czy po obróceniu ilustracji na telefonie odbiorca nadal potrafi wskazać prawą i lewą stronę. Jeśli grafikę można odczytać dwojako, konieczne są wyraźne oznaczenia tekstowe. Pole w dokumentacji nie jest automatycznie przypisane do płata płuca. Nie należy przenosić nazwy z anatomii na wynik badania bez możliwości zweryfikowania, czego rzeczywiście dotyczyła obserwacja.

### 3.7. Pracownia E: przekaz ustny i kontrola zwrotna

[AHRQ TeamSTEPPS – Check-Back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html) opisuje zamknięcie pętli komunikacji poprzez powtórzenie informacji przez odbiorcę i potwierdzenie lub korektę przez nadawcę [6]. Strona wymienia również odsyłacze do filmów szkoleniowych, w tym przykłady z opieki długoterminowej. Język EN. Dostęp publiczny u wydawcy, warunki redystrybucji nagrań niepotwierdzone. Nie skopiowano filmu. Tekst i [alternatywa opisowa diagramów AHRQ](https://www.ahrq.gov/hai/cusp/modules/implement/alt-text.html) umożliwiają szkolenie bez odtwarzania.

W parach korzystaj z kart K1–K5. Nadawca przekazuje sprostowanie, odbiorca powtarza metodę i zakres, a nadawca potwierdza to, co odczytano poprawnie. W kolejnej rundzie odbiorca popełnia celową pomyłkę w jednej jednostce lub stronie. Nadawca ma zauważyć i skorygować błąd bez dopisywania wyniku, którego nie zna. W ostatniej rundzie odbiorca potwierdza tylko zrozumienie, natomiast nie przejmuje dalszej oceny. Uczestnik zapisuje ten stan odrębnie, wskazując potrzebę uzgodnienia kolejnego kroku. W rzeczywistej sytuacji niezwłoczne przekazanie alarmującej zmiany jest ważniejsze od przeprowadzenia długiego ćwiczenia komunikacyjnego.

### 3.8. Sprawdzian przekrojowy

Punkty przyznawane są za odtworzenie źródła i czasu, właściwą metodę, stronę i zakres, jawność ograniczeń oraz wiarygodny przekaz. Każde z pięciu kryteriów otrzymuje 0–2 punkty. Maksimum dziesięciu punktów dotyczy zadania dydaktycznego. Niewpisanie realnej granicy wiedzy lub fałszywy wynik to istotny błąd wymagający powtórzenia tej części. Ocena nie oznacza kwalifikacji do badania pacjentów. Po próbie uczestnik otrzymuje nową kartę, aby sprawdzić, czy potrafi zastosować regułę, a nie tylko przepisać poprzedni wzór. [Bank GIFT](question-bank/3_10.gift) stanowi tekstową kontrolę decyzji. Projekt H5P Single Choice Set powinien wykorzystać scenariusze korekt i przekazów z indywidualnymi objaśnieniami. Plik H5P pozostaje do wytworzenia i sprawdzenia w Moodle.

### 3.9. Pracownia F: kontrola szablonu przed zatwierdzeniem

Szablony przydatne do porządkowania dokumentacji nie powinny dopisywać badania, którego nikt nie wykonał. W tej stacji prowadzący przygotowuje dwa fikcyjne formularze. Pierwszy domyślnie wypełnia wszystkie pola wynikiem bez odchyleń; drugi pozostawia wynik nieustalony do czasu potwierdzenia. Uczestnicy identyfikują konsekwencje tego, że zapis może wyglądać na kompletny, mimo że zawiera domyślne wartości. Na kartach specjalnie nie podano danych klinicznych wystarczających do samodzielnej oceny.

| Przykład | Błąd w szablonie | Kontrola przed zatwierdzeniem |
| --- | --- | --- |
| S1 | Automatyczny opis osłuchania obustronnego | Porównać obszary rzeczywiście wymienione w notatce źródłowej |
| S2 | Pole wymaga liczby, brak pomiaru zamieniono na zero | Zaznaczyć brak wartości i użyć odpowiedniego pola opisowego |
| S3 | Czas dokumentu utożsamiono z czasem badania | Rozdzielić oba momenty i wskazać brak ustalenia w razie potrzeby |
| S4 | Pole rozpoznania z poprzedniej wizyty pojawia się jako aktualny wniosek | Zachować źródło poprzedniego wpisu; przekazać do weryfikacji osobie uprawnionej |
| S5 | Automatycznie uzupełniono „omówiono z pacjentem”, choć rozmowy jeszcze nie było | Pozostawić czynność otwartą i potwierdzić ją dopiero po wykonaniu |

Grupa rozdziela role osoby wpisującej i weryfikującej. Pierwsza przygotowuje fikcyjną notatkę, druga odczytuje wyłącznie dokument bez dodatkowego wyjaśnienia. Jeżeli nie da się ustalić pochodzenia wartości, zakresu badania lub tego, czy dana czynność faktycznie miała miejsce, zgłasza konkretny brak. Nie ma obowiązku odgadywania intencji autora. Na koniec obie osoby wykonują symulację korekty z wyjaśnieniem, co zostało zmienione i dlaczego. W rzeczywistej placówce korzysta się z zatwierdzonego procesu oraz funkcji systemu dokumentacji, nie z dowolnej kopii formularza.

W ostatniej próbie prowadzący pokazuje pustą rubrykę, dla której nie wiadomo, czy informacja jest niedostępna, badania nie wykonano, czy pole pominięto przypadkowo. Uczestnik proponuje sposób wyjaśnienia z właściwym autorem zapisu. Nie przenosi automatycznie pustej rubryki do kategorii wyniku ujemnego. Nie wykorzystuje liczby wypełnionych pól jako jedynego miernika jakości dokumentacji. W ćwiczeniu sprawdzamy zdolność odtworzenia rzeczywistego przebiegu, nie sprawność mechanicznego wypełniania formularzy. Ostateczny zapis powinien pozostać czytelny także dla kolejnego uprawnionego odbiorcy.

## 4. Bibliografia i dostępność

Dodano odsyłacz do filmów AHRQ i ryciny anatomicznej; przykłady, karty CSV i opisy tekstowe pozwalają wykonać zadanie bez odtwarzacza. Nie kopiowano plików multimedialnych.

1. Tuteur PG. [Chest Examination](https://www.ncbi.nlm.nih.gov/sites/books/NBK368/?report=reader). W: Walker HK, Hall WD, Hurst JW, red. *Clinical Methods: The History, Physical, and Laboratory Examinations*. Wyd. 3. Boston: Butterworths; 1990. Rozdz. 46. Źródło podręcznikowe, EN; odczyt 5 gru 2026.
2. General Medical Council. [Good medical practice. Domain 3: Colleagues, culture and safety](https://www.gmc-uk.org/professional-standards/the-professional-standards/good-medical-practice/domain-3-colleagues-culture-and-safety). Pkt 69–70, prowadzenie zapisów. Brytyjski standard zawodowy, EN; odczyt 5 gru 2026.
3. Hill A, Kelly E, Horswill MS, Watson MO. [The effects of awareness and count duration on adult respiratory rate measurements: an experimental study](https://pubmed.ncbi.nlm.nih.gov/28426897/). J Clin Nurs. 2018;27(3–4):546–554. doi:10.1111/jocn.13861. Badanie pierwotne, abstrakt EN; odczyt 5 gru 2026.
4. Melbye H, Garcia-Marcos L, Brand P, et al. [Wheezes, crackles and rhonchi: simplifying description of lung sounds increases the agreement on their classification](https://doi.org/10.1136/bmjresp-2016-000136). BMJ Open Respir Res. 2016;3(1):e000136. Badanie pierwotne, EN; odczyt 5 gru 2026.

5. FDA. [Pulse Oximeters](https://www.fda.gov/medical-devices/products-and-medical-procedures/pulse-oximeters). EN, ograniczenia i dokładność; weryfikacja 26.12.2026.
6. AHRQ. [TeamSTEPPS: Check-Back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html). EN; weryfikacja 26.12.2026.
7. Ministerstwo Zdrowia. Dz.U. 2026 poz. 1391 i 1573. [Tekst jednolity](https://eli.gov.pl/eli/DU/2026/1391/ogl), [nowelizacja](https://eli.gov.pl/eli/DU/2026/1573/ogl). PL; weryfikacja 26.12.2026.
