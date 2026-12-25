# 12.7. Telemedycyna i zdalne monitorowanie

*Materiał szkoleniowy do recenzji klinicznej i prawnej. Zajęcia wykorzystują fikcyjne raporty. Nie wykonuje się badań, nie uruchamia urządzeń u pacjentów i nie zmienia leczenia.*

## Cele

Uczestnik wyjaśnia ograniczenia teleporady w pulmonologii, rozróżnia monitorowanie ciągłe i okresowe, identyfikuje błędy danych domowych oraz planuje bezpieczne przekazanie informacji do zespołu. Potrafi rozpoznać sytuację wymagającą natychmiastowej pomocy zamiast oczekiwania na zdalną odpowiedź. Rozumie, że zapis monitorowania nie stanowi diagnozy ani gwarancji bieżącej obserwacji przez personel.

## 1. Organizacja opieki zdalnej

Teleporada może wspierać omówienie wyników, edukację, ocenę zgłaszanych objawów i kontrolę uprzednio ustalonego planu opieki. Nie pozwala na pełne badanie fizykalne i może być niewystarczająca przy nowych albo nasilających się objawach. Portal Pacjent.gov.pl wskazuje potrzebę prywatnego miejsca, przygotowania dokumentacji i otwartej komunikacji o stanie zdrowia [1].

| Pytanie | Co ustalić w ćwiczeniu |
|---|---|
| Kto uczestniczy? | Role, zgoda na udział, właściwa identyfikacja przez uprawniony personel |
| Gdzie jest dana osoba? | Możliwość wezwania pomocy w razie zagrożenia; na karcie tylko dane fikcyjne |
| Jaki jest cel kontaktu? | Kontrola, pytanie, omówienie wyniku czy nowe pogorszenie |
| Jakie dane są dostępne? | Objawy, czas pomiaru, źródło i ograniczenia urządzenia |
| Kiedy będzie odpowiedź? | Uzgodnione godziny obsługi monitoringu i kanał pilnego kontaktu |
| Kiedy potrzebna jest wizyta? | Gdy nie można wiarygodnie ocenić stanu zdalnie; decyzja właściwego profesjonalisty |

W realnym przypadku nasilona duszność, utrata przytomności, silny ból w klatce piersiowej lub inne oznaki nagłego zagrożenia wymagają odpowiedniej pilnej reakcji. W Polsce w bezpośrednim zagrożeniu należy dzwonić pod 112 lub 999 [2]. Nie czekać, aż system zdalnego monitorowania potwierdzi odbiór danych.

## 2. Domowa pulsoksymetria i spirometria

Pulsoksymetr szacuje wysycenie krwi tlenem; nie mierzy bezpośrednio wentylacji ani stężenia dwutlenku węgla. FDA opisuje ograniczenia zależne m.in. od ukrwienia, temperatury, pigmentacji skóry i właściwości urządzenia [3]. Wartość może różnić się od rzeczywistego stanu, więc nie należy ignorować objawów na podstawie pozornie uspokajającego odczytu. Nie wszystkie urządzenia konsumenckie są przeznaczone do decyzji klinicznych.

Spirometria domowa może dostarczać danych trendu, ale zależy od właściwego sprzętu, przeszkolenia, jakości manewru i oceny przeciwwskazań. ATS/ERS omawiają wymagania pomiarowe, jakość, bezpieczeństwo i raportowanie w standardzie spirometrii [4]. Zdalne wyniki nie zastępują pełnowartościowego badania diagnostycznego, jeśli nie wykazano porównywalności. W trakcie kursu nie prowadzimy rzeczywistych manewrów oddechowych ani kwalifikacji do domowego badania.

```mermaid
flowchart TD
 A["Nowe dane lub zgłoszone objawy"] --> B{"Oznaki nagłego zagrożenia?"}
 B -->|Tak| C["Pilna pomoc ratunkowa"]
 B -->|Nie| D["Kontrola źródła i jakości"]
 D --> E["Przekazanie do właściwego zespołu"]
 E --> F["Uzgodniony termin oceny"]
```

Opis: najpierw bezpieczeństwo, potem jakość danych i przekazanie; nie jest to samodzielny algorytm diagnozy ani ustawiania urządzeń.

## 3. Pracownia A: dziennik i obliczenia (25 minut)

Fikcyjny zapis tygodniowy, wyłącznie do nauki jakości danych. Zespół miał otrzymać jeden raport dziennie; nie ma tu uniwersalnego zalecenia częstotliwości.

| Dzień | Raport | SpO2 z fikcyjnego urządzenia | Uwaga |
|---|---|---:|---|
| 1 | Tak | 96% | Brak dodatkowych informacji |
| 2 | Tak | 95% | Inna pora pomiaru |
| 3 | Nie | — | Brak transmisji |
| 4 | Tak | 96% | Niejasny identyfikator sprzętu |
| 5 | Tak | 94% | Zgłoszone nowe objawy |
| 6 | Nie | — | Przyczyna nieznana |
| 7 | Tak | 95% | Brak oceny jakości |

Kompletność raportów: 5/7 × 100% ≈ 71,4%. Brakujące raporty: 2/7 ≈ 28,6%. Rozstęp zapisanych wartości: 96−94 = 2 punkty procentowe. Nie interpretujemy tego rozstępu jako zmiany klinicznej, ponieważ pora, sprzęt, objawy i jakość różnią się lub są nieznane. Brak danych nie jest wynikiem równym zero. Średnia z dostępnych odczytów nie rozstrzyga bezpieczeństwa.

Dodatkowa karta spirometryczna: FEV1 wynosi fikcyjnie 2,10 L w okresie A i 1,95 L w B. Różnica B−A = −0,15 L (−150 mL), względnie −0,15/2,10 ×100% ≈ −7,1%. Przed interpretacją trzeba znać jakość, sposób pomiaru i warunki porównania; nie stosować przykładowej wartości jako progu alarmowego [5].

### 3.1. 📲 Pokrycie monitoringu a liczba transmisji: kopie, korekty i brak użytecznej wartości

**Cel:** rozróżnić liczbę wiadomości przesłanych przez system od liczby odrębnych obserwacji i od liczby okresów objętych użyteczną dokumentacją. Uczestnik potrafi zachować identyfikator obserwacji i jej wersję, rozpoznać kopię, oddzielić czas wykonania od czasu dostarczenia oraz obliczyć różne wskaźniki kompletności bez przypisywania im znaczenia klinicznego.

**Zakres bezpieczeństwa i prywatności:** wszystkie dane, identyfikatory, okresy i liczby w ćwiczeniu są wymyślone. Nie łączymy urządzeń, nie korzystamy z rzeczywistych aplikacji, nie pobieramy danych zdrowotnych, nie konfigurujemy alertów ani nie zmieniamy leczenia. Wartości są zastąpione abstrakcyjnymi liczbami; nie należy ich traktować jako pomiarów saturacji lub parametrów oddechowych. Dydaktyczna liczba okien nie stanowi zalecenia częstotliwości monitorowania ani potwierdzenia całodobowej opieki. W prawdziwej sytuacji ostrego zagrożenia nie należy czekać na zsynchronizowanie danych, powiadomienie aplikacji czy samo odczytanie wpisu; obowiązują wskazówki bezpieczeństwa z wcześniejszej części rozdziału.

**Dane monitorujące są elementem opieki, nie jej substytutem.** WHO zwraca uwagę na ograniczenia narzędzi cyfrowych i konieczność osadzenia ich w działającym systemie świadczeń zdrowotnych [1]. Zdalny zapis może ułatwiać organizację obserwacji, kontakt i dokumentowanie przebiegu choroby, lecz sam fakt dostarczenia rekordu nie jest dowodem, że został on oceniony. Nawet pomiar aktualny może zawierać zakłócenia oraz nie opisywać istotnych dolegliwości. FDA w materiale dotyczącym pulsoksymetrów omawia ograniczenia odczytów i potrzebę rozważania ich wraz z innymi informacjami [2]. W warsztacie nie próbujemy oceniać fizjologicznych wartości; badamy wyłącznie wiarygodność rejestru jako źródła wiedzy o przebiegu modelowej rejestracji.

**Pięć odmiennych zdarzeń.** W papierowym modelu odróżniamy wykonanie obserwacji, jej zapis lokalny, wysłanie wiadomości, odebranie wiadomości i przegląd przez właściwą rolę. W rzeczywistej usłudze pomiędzy nimi mogą występować opóźnienia lub błędy. Automatyczny komunikat o dostarczeniu nie informuje, że wykonano nowy pomiar, ani że personel zinterpretował wcześniejszy. Podobnie powtórzenie przesyłki po awarii sieci nie tworzy nowej obserwacji fizjologicznej. Należy zachować pochodzenie i datę, zamiast liczyć każdy przychodzący wiersz jako nowy pomiar.

Standard HL7 FHIR dokumentuje różne funkcje pól danych dotyczących obserwacji, między innymi identyfikatory, moment istotny dla obserwacji, datę udostępnienia wersji i przyczynę braku oczekiwanej wartości [3]. Standard informatyczny nie określa, jak często należy prowadzić pomiar, nie identyfikuje automatycznie pacjenta i nie gwarantuje prawidłowej interpretacji danych. W tym kursie korzystamy jedynie z pojęciowego rozróżnienia kategorii i czasu. Nie projektujemy integracji, nie zapisujemy kodu, nie uczestniczymy w rzeczywistym przepływie danych.

**Identyfikator obserwacji a identyfikator wiadomości.** Jedna obserwacja może zostać przekazana w kilku wiadomościach. Z kolei jedna wiadomość może zawierać kilka odrębnych obserwacji. Identyfikator wiadomości służy do udokumentowania przesyłki, natomiast identyfikator obserwacji, przy odpowiednim zakresie i pochodzeniu, odnosi się do konkretnego zdarzenia zdrowotnego lub pomiarowego. W naszej fikcji przyjmujemy jawnie, że wszystkie identyfikatory obserwacji pochodzą z jednego potwierdzonego zakresu i że wersja v2 zastępuje v1 tej samej obserwacji. Nie należy przenosić tych założeń do innych systemów. Identyczne skróty z różnych urządzeń lub różnych rejestrów mogą odnosić się do innych zdarzeń, a identyczne liczby w dwóch obserwacjach nie są dowodem kopii.

**Trzy różne wskaźniki kompletności.** W ćwiczeniu definiujemy mianownik jako liczbę wcześniej zadanych, rozłącznych okien obserwacji. Okno jest sztuczną jednostką organizacji modelu, np. O1, O2, a nie rzeczywistym harmonogramem opieki. Pokrycie dokumentacyjne oznacza odsetek okien, dla których istnieje co najmniej jeden potwierdzony rekord, nawet jeśli nie ma on użytecznej liczby. Pokrycie użyteczną wartością oznacza odsetek okien, dla których zapis zawiera co najmniej jedną aktualną wartość zaakceptowaną w jawnych regułach modelu. Pokrycie przeglądem oznacza odsetek okien, dla których udokumentowano przegląd bieżącego rekordu. Każdy wskaźnik jest liczony względem tego samego ustalonego mianownika. Nie wolno ich utożsamiać ze skutecznością opieki ani stanem fizjologicznym.

Można również policzyć liczbę wiadomości odebranych, lecz nie należy dzielić jej bezpośrednio przez liczbę okien i nazywać takim wyniku pokryciem. Jeżeli duplikaty lub korekty występują w tym samym oknie, liczba wiadomości może być większa od liczby okresów objętych zapisem. Pokrycie nie przekracza 100%, jeśli poprawnie zdefiniowano rozłączne okna i każde liczy się tylko raz.

**🔎 Przykład rozwiązany: fikcyjny dziennik sześciu okien O1–O6.** Wszystkie wartości, nazwy i statusy pochodzą z modelu. Reguła modelowa: aktualna liczba oznaczona jako „sprawdzona technicznie” jest użyteczna dla ćwiczenia; status „nie oceniono” i brak wartości nie są użyteczną liczbą. Nie oznacza to walidacji klinicznej urządzenia. Potwierdzony rekord bez wartości nadal liczy się jako dokumentacja danego okna. Przegląd dotyczy aktualnej wersji, nie kopii.

| Wiadomość | Obserwacja | Okno pomiaru | Okno odbioru | Wersja/status | Przegląd |
|---|---|---|---|---|---|
| M1 | A | O1 | O1 | v1, sprawdzone 70 | tak |
| M2 | A | O1 | O2 | kopia v1, 70 | ten sam przegląd |
| M3 | B | O2 | O2 | v1, sprawdzone 75, później wycofane | nie |
| M4 | C | O3 | O4 | v1, sprawdzone 70 | tak |
| M5 | B | O2 | O4 | v2, brak wartości: błąd danych | nie |
| M6 | D | O4 | O4 | v1, liczba 72, jakości nie oceniono | nie |
| M7 | E | O6 | O6 | v1, sprawdzone 73 | nie |

Krok 1. Odebrano 7 wiadomości. Obserwacji pierwotnych jest pięć: A, B, C, D i E. M2 to kopia A, M5 to korekta B, nie nowy pomiar. C ma tę samą liczbę co A, ale inny identyfikator i inny okres zdarzenia; nie wolno połączyć ich jako duplikatu wyłącznie na podstawie równej wartości.

Krok 2. Pokrycie dokumentacyjne obejmuje O1, O2, O3, O4 i O6, czyli 5/6≈83,3%. O5 nie ma rekordu. Opóźniona wiadomość C została odebrana w O4, ale zdarzenie dotyczy O3. Dwa rekordy otrzymane w O4 nie oznaczają, że obydwa wykonano w O4.

Krok 3. Pokrycie aktualną, sprawdzoną wartością obejmuje O1 (A), O3 (C), O6 (E), czyli 3/6=50%. B v1 zostało wycofane, a v2 zawiera brak wartości. Nie zachowujemy wycofanej liczby jako aktualnej tylko dlatego, że zwiększyłaby wskaźnik. D ma liczbę, lecz brak statusu sprawdzenia wymaganego przez model. O5 nie ma żadnego zapisu. Brak użytecznej wartości w O2, O4 i O5 nie oznacza identycznej przyczyny.

Krok 4. Przegląd aktualnych obserwacji udokumentowano w O1 i O3. Pokrycie przeglądem wynosi 2/6≈33,3%. Kopia M2 nie zwiększa liczby przeglądów. E było technicznie zapisane, ale nie odnotowano przeglądu. Słuchacz nie powinien informować, że „wszystkie odebrane dane zostały ocenione przez personel”.

Krok 5. Zapis końcowy: „Model: 7 przesyłek, 5 identyfikatorów obserwacji, 5/6 okien z dokumentacją, 3/6 okien z aktualną wartością spełniającą regułę ćwiczenia, 2/6 z przeglądem. Brak rekordu O5, korekta bez wartości O2, nieoceniona jakość O4. Wskaźniki odnoszą się wyłącznie do danych, nie do zdrowia i nie do jakości całej opieki”.

**Schemat analizy dziennika:**

```mermaid
flowchart TD
A["Papierowy dziennik transmisji"] --> B["Rozdziel identyfikator wiadomości i obserwacji"]
B --> C["Ustal okno pomiaru, a nie tylko czas odbioru"]
C --> D["Połącz kopie tej samej obserwacji w opisie"]
D --> E["Zachowaj korekty i brakujące wartości"]
E --> F["Policz osobno pokrycie raportem i jakością"]
F --> G["Zapisz ograniczenia i status przeglądu"]
G --> H["Bez wnioskowania o stanie klinicznym"]
```

Alternatywa tekstowa: oddziel wiadomość od obserwacji, ustal jej okno zdarzenia, oznacz kopie i korekty. Zachowaj powody braków osobno. Oblicz pokrycie dokumentacyjne i pokrycie aktualną wartością z tym samym mianownikiem, a status przeglądu zapisuj oddzielnie. Nie interpretuj tych liczb jako stanu zdrowia.

**📝 Praktyka samodzielna (40 minut).** Nie korzystaj z aplikacji ani danych rzeczywistych. Wszystkie okna i statusy są narzucone dla potrzeb rachunków.

1. W czterech oknach odebrano sześć wiadomości: trzy dotyczą jednej obserwacji w O1, dwie odrębnych obserwacji w O2, jedna O4. W żadnej nie występuje korekta. Ile obserwacji i ile okien z dokumentacją istnieje?
2. Obserwacja P ma wartość 71 w O2, odebraną w O4; Q ma wartość 71 w O4, odebraną w O4. Identyfikatory są odrębne. Czy można traktować je jako kopie dlatego, że mają tę samą liczbę i moment odbioru?
3. W pięciu oknach cztery zawierają rekordy, trzy mają aktualne sprawdzone wartości, tylko dwa mają zapis przeglądu. Oblicz trzy wskaźniki pokrycia. Czy 80% dokumentacji oznacza 80% przeglądu?
4. Rekord R v1 zawiera aktualną w chwili zapisu liczbę, R v2 została skorygowana na „brak wartości: błąd”. Jak zachować oba wpisy? Czy R v1 może nadal zwiększać pokrycie aktualnych wartości?
5. W O3 brak jakiejkolwiek wiadomości; w O4 jest rekord z przyczyną „błąd”; w O5 jest liczba, ale brak przeglądu. Napisz trzy oddzielne zdania bez przypisywania wszystkim brakom tej samej przyczyny.
6. Zmień zdanie „siedem przesyłek w sześciu oknach daje ponad 100% monitorowania i dowodzi pełnej kontroli stanu zdrowia”. Podaj dwa ograniczenia.

**✅ Klucz i rubryka.** Zadanie 1: cztery obserwacje, pokrycie dokumentacyjne 3/4=75%. Zadanie 2: nie, odrębne identyfikatory i okna zdarzeń; równa wartość i wspólny odbiór nie oznaczają kopii. Zadanie 3: dokumentacja 4/5=80%, użyteczna wartość 3/5=60%, przegląd 2/5=40%. Zadanie 4: v1 zachować jako wycofaną, v2 jako aktualny brak; v1 nie zwiększa bieżącego pokrycia. Zadanie 5: O3 brak dokumentacji, przyczyna nieznana; O4 dokumentacja bez wartości z podaną przyczyną; O5 liczba bez zapisu przeglądu. Zadanie 6: „Odebrano siedem wiadomości w modelu sześciu okien. Bez sprawdzenia tożsamości obserwacji i pokrycia okien nie można ustalić kompletności. Nawet pełne pokrycie danymi nie dowodzi pełnej kontroli klinicznej”.

Maksymalnie 12 punktów, po jednym za poprawne obliczenie lub status i jednym za uzasadnienie ograniczenia w każdym zadaniu. Nie przyznawaj punktu za zamianę braku na zero, uznanie przesyłki za przegląd lub wniosek o stanie zdrowia. Przy takiej pomyłce prowadzący kieruje uczestnika z powrotem do fikcyjnej karty.

**📚 Źródła i materiały uzupełniające (tytuły i dostępne opisy sprawdzono 25.12.2026):**

1. [WHO, Recommendations on digital interventions for health system strengthening](https://www.who.int/publications/i/item/9789241550505) — kontekst organizacyjny i ograniczenia.
2. [FDA, Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics) — ograniczenia urządzenia i odrębność objawów.
3. [HL7 FHIR R5, Observation definitions](https://www.hl7.org/fhir/R5/observation-definitions.html) — znaczenia pól obserwacji; nie jest instrukcją wdrożenia systemu.
4. 🇪🇺 [WHO Europe, narzędzie wspierające telemedycynę, 2024](https://www.who.int/europe/publications/i/item/WHO-EURO-2024-9548-49320-73720) — znaczenie organizacji, dostępności i oceny usług.
5. 🇵🇱 [Pacjent.gov.pl, przygotowanie do wizyty](https://pacjent.gov.pl/jak-w-pelni-skorzystac-z-wizyty) oraz [edukacyjny film z napisami i audiodeskrypcją o IKP](https://www.youtube.com/watch?v=y0tunP-DJsg) — przykład lokalnej komunikacji i dostępności cyfrowej, nie film o walidacji telemonitoringu. Pełnego nagrania nie oglądano. Nie kopiujemy slajdów, dźwięku ani nagrań, nie stosujemy rzeczywistych aplikacji w ćwiczeniu.

**Zapamiętaj:** liczba przesyłek, liczba obserwacji, pokrycie użytecznymi danymi i udokumentowany przegląd to cztery różne miary. Właściwe rozdzielenie chroni przed fałszywym wnioskiem o ciągłości opieki.


## 4. Pracownia B: sześć sytuacji (25 minut)

| Fikcyjny przypadek | Oczekiwana odpowiedź |
|---|---|
| Pacjent opisuje nasilającą się duszność mimo pozornie prawidłowego odczytu. | Nie uspokajać na podstawie liczby; rozpoznać potrzebę pilnej oceny, a w bezpośrednim zagrożeniu pomocy ratunkowej. |
| Urządzenie ma flagę niewystarczającego sygnału. | Oznaczyć niepewność i przekazać do weryfikacji, nie korygować ręcznie wyniku. |
| Dwa raporty spirometrii pochodzą z różnych urządzeń. | Nie zakładać zamienności; zweryfikować metadane i jakość. |
| Osoba zakłada, że jej aplikacja jest obserwowana całą dobę. | Wyjaśnić godziny obsługi oraz odrębne kanały pilnej pomocy. |
| Opiekun prosi o zwiększenie przepływu tlenu przez aplikację. | Nie zmieniać ustawień; skontaktować się z odpowiednim zespołem zgodnie z planem opieki. |
| System przypisuje wynik do niezweryfikowanej osoby. | Wstrzymać wykorzystanie błędnych danych, zgłosić zdarzenie zgodnie z procedurą. |

## 5. Pracownia C: projekt bezpiecznego monitorowania (30 minut)

Zaprojektuj fikcyjny formularz: data, czas, rodzaj danych, identyfikator syntetyczny, informacja o jakości, zgłoszone objawy, status odczytu przez personel, odpowiedzialna rola i kolejny termin. Uwzględnij możliwość braku sprzętu, łączności i kompetencji cyfrowych. Zapewnij alternatywę w postaci uzgodnionej wizyty lub kontaktu telefonicznego. Dane zdrowotne wymagają szczególnej ochrony na podstawie RODO art. 9; stosuje się minimalizację, kontrolę dostępu i bezpieczeństwo odpowiednie do ryzyka [6]. Nie umieszczaj prawdziwych raportów w publicznych formularzach ani repozytorium.

Ocena: 0–2 pkt za kompletność, jakość danych, matematykę, poprawną eskalację, prywatność i dostępność. Próg 10/12 z zaliczeniem bezpieczeństwa oraz ochrony danych. Nie zastępuje kwalifikacji medycznych.

## Bibliografia

1. Pacjent.gov.pl. [Jak w pełni skorzystać z wizyty](https://pacjent.gov.pl/jak-w-pelni-skorzystac-z-wizyty).
2. Pacjent.gov.pl. [Kiedy wezwać karetkę](https://pacjent.gov.pl/kiedy-wezwac-karetke).
3. FDA. [Pulse Oximeter Basics](https://www.fda.gov/consumers/consumer-updates/pulse-oximeter-basics).
4. Graham BL i wsp. [Standardization of Spirometry 2019 Update. ATS/ERS Technical Statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/). Am J Respir Crit Care Med. 2019;200:e70–e88.
5. Stanojevic S i wsp. [ERS/ATS technical standard on interpretive strategies for routine lung function tests](https://publications.ersnet.org/content/erj/60/1/2101499). Eur Respir J. 2022;60:2101499.
6. UE. [Rozporządzenie 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=PL). Art. 5,9,32.

*Przed publikacją potrzebna niezależna recenzja kliniczna, prawna i próba importu Moodle.*
