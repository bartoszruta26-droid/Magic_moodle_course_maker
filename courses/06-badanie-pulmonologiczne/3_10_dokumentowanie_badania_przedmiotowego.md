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

Pracuj na [karcie zapisu badania (CSV)](materialy/3_10_karta_zapisu_badania.csv) albo na papierze. Ułóż zwięzłe zdanie o tym, co wiadomo, i drugie o ograniczeniu. Partner wskazuje, czy z notatki można odtworzyć źródło, miejsce i warunki obserwacji. Uczestnicy nie wprowadzają prawdziwych danych osobowych. [Siedem pytań GIFT](question-bank/3_10.gift) służą do samokontroli.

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

## 4. Bibliografia i dostępność

Nie dodano nagrania: przykłady, karta CSV i tekstowy opis diagramu pozwalają wykonać zadanie bez odtwarzacza.

1. Tuteur PG. [Chest Examination](https://www.ncbi.nlm.nih.gov/sites/books/NBK368/?report=reader). W: Walker HK, Hall WD, Hurst JW, red. *Clinical Methods: The History, Physical, and Laboratory Examinations*. Wyd. 3. Boston: Butterworths; 1990. Rozdz. 46. Źródło podręcznikowe, EN; odczyt 5 gru 2026.
2. General Medical Council. [Good medical practice. Domain 3: Colleagues, culture and safety](https://www.gmc-uk.org/professional-standards/the-professional-standards/good-medical-practice/domain-3-colleagues-culture-and-safety). Pkt 69–70, prowadzenie zapisów. Brytyjski standard zawodowy, EN; odczyt 5 gru 2026.
3. Hill A, Kelly E, Horswill MS, Watson MO. [The effects of awareness and count duration on adult respiratory rate measurements: an experimental study](https://pubmed.ncbi.nlm.nih.gov/28426897/). J Clin Nurs. 2018;27(3–4):546–554. doi:10.1111/jocn.13861. Badanie pierwotne, abstrakt EN; odczyt 5 gru 2026.
4. Melbye H, Garcia-Marcos L, Brand P, et al. [Wheezes, crackles and rhonchi: simplifying description of lung sounds increases the agreement on their classification](https://doi.org/10.1136/bmjresp-2016-000136). BMJ Open Respir Res. 2016;3(1):e000136. Badanie pierwotne, EN; odczyt 5 gru 2026.
