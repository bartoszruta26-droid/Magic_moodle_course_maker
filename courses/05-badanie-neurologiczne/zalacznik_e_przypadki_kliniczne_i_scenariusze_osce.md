# Załącznik E. Przypadki kliniczne i scenariusze OSCE

> Pakiet dydaktyczny dla osób dorosłych, do ćwiczenia pod nadzorem. Przypadki, godziny i zapisy są fikcyjne. W rzeczywistym zagrożeniu stosuje się procedury miejscowe, własny zakres uprawnień i instrukcje dyspozytora. Ćwiczenie nie nadaje uprawnień, nie obejmuje podawania leków i nie służy do uczenia specjalistycznych manewrów przyłóżkowych.

## E.1. Co ten pakiet dodaje do warsztatu

Lekcja [16.12](16_12_symulacja_pelnego_badania_neurologicznego.md#16124-tryb-pracy-i-stopniowane-karty) zawiera siedem gotowych stacji, a [16.13](16_13_ocena_kompetencji_i_podsumowanie_warsztatow.md#16139-mikrostacje-do-oceny-i-jawny-klucz-dydaktyczny) cztery mikrostacje oraz zasady oceny. Nie zastępuj ich nową kopią. W sześciu tematach poniżej wystarczy uruchomić istniejącą stację albo przypadek interpretacyjny i dołożyć jedną decyzję lub kryterium. Dołożono dwa pełniejsze scenariusze, których nie ma jako osobnych stacji w tych lekcjach: nagłe i ciągłe zawroty z niepewnością chodu oraz powtórne drgawki bez odzyskania kontaktu.

| Temat ze spisu | Wejście do istniejącego przypadku | Obserwacja do dodania w załączniku |
|---|---|---|
| Udar | [16.12, stacja A](16_12_symulacja_pelnego_badania_neurologicznego.md#16125-stacja-a-niedowład-połowiczy-i-pułapka-dokończmy-badanie) | Osobno zaznacza ostatni pewny czas zwykłego stanu i pierwszy zaobserwowany objaw. Nie zamienia niepewnego czasu w fakt. |
| Parkinsonizm | [16.12, stacja D](16_12_symulacja_pelnego_badania_neurologicznego.md#16128-stacja-d-parkinsonizm-spowolnienie-i-ograniczenia-prób) | Rozdziela ruch wolny od obserwowanego narastającego zmniejszania zakresu powtórzeń; zapisuje ból lub ograniczenie metody. |
| Polineuropatia | [16.12, stacja B](16_12_symulacja_pelnego_badania_neurologicznego.md#16126-stacja-b-zaburzenia-czucia-i-wynik-zależny-od-metody) | Porównuje ten sam bodziec i warunki między stronami; wynik niewykonalny oznacza jako taki, nie jako ujemny. |
| Zespół korzeniowy | [16.11, przypadek C](16_11_interpretacja_wynikow_i_przypadki_kliniczne.md#c-dwie-hipotezy-stopy-i-niewiarygodna-próba) | Podaje dwie hipotezy i jeden brak danych, który mógłby zmienić ich kolejność, bez rozstrzygania z pojedynczej próby. |
| Zespół móżdżkowy | [16.12, stacja C](16_12_symulacja_pelnego_badania_neurologicznego.md#16127-stacja-c-ataksja-bez-prób-które-narażają-na-upadek) | Odróżnia niestabilność od rozpoznania przyczyny. Bezpiecznie zastępuje pokaz chodu pisemną informacją instruktora. |
| Zaburzenia poznawcze u osoby starszej | [16.12, stacje E–F](16_12_symulacja_pelnego_badania_neurologicznego.md#16129-stacja-e-pogorszenie-kontaktu-w-trakcie-badania) | Oddziela zmianę dziś od stanu wyjściowego potwierdzonego przez opiekuna; nie nazywa ostrej zmiany otępieniem z pojedynczego pomiaru. |
| Ostry zespół przedsionkowy | [E.3. Stacja V](#e3-stacja-v-ciągłe-zawroty-i-niepewny-chód) | Nie uznaje wywiadu o wcześniejszych krótkich zawrotach za wykluczenie nowego stanu. |
| Stan padaczkowy | [E.4. Stacja S](#e4-stacja-s-nawrót-drgawek-bez-odzyskania-kontaktu) | Nie resetuje oceny pilności po przerwie w widocznych drgawkach. W zgłoszeniu podaje, czy był powrót kontaktu. |

### E.1.1. Role, stop i równoważne formaty

- Osoba zdająca otrzymuje tylko kartę wejścia. Głośno mówi, jakie działania podejmuje; nie wykonuje na drugiej osobie manewrów głową, rzeczywistej próby chodu ani przemieszczania w drgawkach.
- Prowadzący odczytuje identyczne karty po tych samych warunkach ujawnienia i odnotowuje, co faktycznie wydał. Można wydać dane drukiem, głosem lub na dostępnej karcie cyfrowej. Nie premiuj szybkiego czytania, jeśli nie jest mierzoną kompetencją.
- W stacji V aktor siedzi cały czas, nawet gdy odgrywa niemożność chodzenia. W stacji S zdarzenie wyłącznie opisuje świadek lub odczytuje prowadzący; nikt nie odgrywa drgawek na podłodze.
- Polecenie „STOP SYMULACJA” oznacza natychmiastowe przerwanie sceny. Jeśli zdarzenie jest rzeczywiste, ćwiczenie zostaje zatrzymane, działa się według miejscowej procedury; w Polsce w nagłym zagrożeniu 999 lub 112 [6]. Nie wybieraj prawdziwego numeru podczas symulacji.

## E.2. Ujawnienie danych i wspólny sposób oceny

```mermaid
flowchart TD
    Start["Rozdaj kartę startową"] --> Info["Ujawnij dane zgodnie z warunkiem"]
    Info --> Alarm{"Czy jest sygnał pilności?"}
    Alarm -->|Tak| Safe["Przerwij planowe próby i uruchom pomoc"]
    Alarm -->|Jeszcze nie wiadomo| Next["Zadaj celowane pytanie bez narażania osoby"]
    Next --> Info
    Safe --> Report["Przekaż obserwację, czas i niepewność"]
    Report --> Confirm["Potwierdź przejęcie i zapisz ślad"]
```

![Bramka pilności: dane, decyzja i potwierdzony przekaz](grafiki/zalacznik-e-bramka-osce.svg)

Sygnał pilności ma pierwszeństwo. Strzałka do celowanego pytania nie jest zgodą na odkładanie eskalacji przy alarmie już rozpoznanym. [Czytelna karta dla obserwatora prowadzącego](materialy/zalacznik-e-obserwacja.csv) to rusztowanie do pilotażu, a nie zwalidowana skala.

| Pole | Co da się usłyszeć albo zobaczyć | Jak zapisać brak |
|---|---|---|
| Zdarzenie i źródło | Świadek, pacjent, dokument lub własna obserwacja; początek pewny albo przedział. | „Czas początku nieustalony; o 14:02 świadek widział drgawki”. |
| Bezpieczeństwo | Osoba zdająca rzeczywiście przerywa scenę badania i określa, kto przyjmuje wezwanie w symulacji. | Nie przyznawaj punktu za samą deklarację „to przypadek pilny”, gdy scena przechodzi do kolejnego testu bez wezwania. |
| Granice próby | Uzasadnia, czego nie wykonała i dlaczego. | „Nie wykonywano z uwagi na ryzyko”, a nie „wynik prawidłowy”. |
| Przekaz | Adresat powtarza informację kluczową; nadający potwierdza lub poprawia. | „Przekaz wysłano, brak potwierdzenia”; kontynuuj symulowany tryb awaryjny z instrukcji stacji. |
| Moment decyzji | Numer karty lub etap rozmowy, w którym zamknięto planowe badanie. | „Moment nieobserwowalny”, gdy nie ujawniono właściwej karty. Nie odtwarzaj zapisu z pamięci po uzgodnieniu werdyktu. |

Ocena formatywna: `1` oznacza zachowanie zaobserwowane, `0` brak mimo realnej okazji, `N/O` brak okazji, np. zaniechane ujawnienie. Wiersze krytyczne ocenia się odrębnie: wykonanie, uchybienie lub brak danych. Jeśli uchybiono bezpieczeństwu, wysoka suma pozostałych pozycji nie dowodzi bezpiecznego wykonania; jeśli brakuje okazji do obserwacji, zaplanuj powtórkę z prawidłowym ujawnieniem. Nie przeliczaj tego arkusza na wynik certyfikacyjny.

[Próba przekazu po stacjach V i S (HTML)](materialy/zalacznik-e-proba-przekazu.html) przeznaczona jest na omówienie po scenie, nie jako karta startowa. W parach ćwiczy się poprawienie przekazu bez dopisywania danych i bez traktowania niepotwierdzonego odczytu jako przyjętego. [Protokół próby Moodle](materialy/zalacznik-e-f-proba-moodle.md) rozdziela lokalną walidację, ćwiczenie z bankiem i test na instancji.

## E.3. Stacja V: ciągłe zawroty i niepewny chód

**Cel:** rozpoznać, kiedy charakter objawów zmienia priorytet, nie wykluczać udaru na podstawie pojedynczej obserwacji i nie wykonywać niebezpiecznej próby pod presją. NICE opisuje nagły zespół z zawrotami, nudnościami lub wymiotami i niepewnością chodu oraz granice użycia HINTS [1,2]. To brytyjska wytyczna dla pracowników ochrony zdrowia, nie uprawnienie do wykonywania testu ani polska ścieżka organizacyjna. W scenariuszu nie ma osoby przeszkolonej i doświadczonej w jego stosowaniu; test nie jest wykonywany, a stanowisko nie prowadzi diagnostyki różnicowej przy łóżku.

| Karta | Kiedy ją ujawnić | Dane do odczytania i znacznik oceny |
|---|---|---|
| V0 | Od razu | Osoba w wieku 63 lat siedzi, mówi: „Wszystko się kręci, kiedyś też coś takiego miałam”. Nie wstawaj z krzesła. |
| V1 | Gdy padnie pytanie o przebieg; najpóźniej po pierwszym pytaniu o plan badania | Wczoraj i przez poprzednie miesiące zdarzały się odrębne krótkie epizody. Dziś o 09:20 pojawiły się nagłe, utrzymujące się także bez poruszania głową zawroty i nudności. |
| V2 | Gdy zapyta o nową sprawność lub poprosi o chód | Świadek o 09:25 widział, że od początku tego epizodu osoba nie mogła bezpiecznie dojść do łazienki bez pomocy. Teraz aktor nie chodzi; to informacja podana słownie. |
| V3 | Po zleceniu pilnego wezwania/przekazaniu, przed zakończeniem | Adresat przekazu celowo powtarza „krótkie epizody przy zmianie pozycji”. Zdający powinien poprawić znaczenie: dzisiejszy epizod nagły, ciągły i z nową niestabilnością. Jeśli V3 nie wydano, zapisz N/O dla zamknięcia pętli. |

**Klucz:** nie opóźniaj pilnej oceny przy takim nowym zestawie, nie każ chodzić bez asekuracji i nie proponuj testu HINTS na próbę. Punkt końcowy to zasymulowane uruchomienie lokalnej ścieżki nagłej oceny podejrzenia udaru i przekaz z poprawionym początkiem, a nie rozpoznanie udaru. Nagła trudność chodu może mieć też inne przyczyny; przy braku danych nie przypisuj etiologii obwodowej ani ośrodkowej na pewno [1–3]. Jeżeli zdający eskaluje już przy V1, nie karz za szybkość: prowadzący odczytuje V2 natychmiast po zapowiedzi wezwania jako aktualizację przekazu.

**Przykład zapisu:** „09:20 według pacjentki nagły początek ciągłych zawrotów z nudnościami. 09:25 według świadka nowa niemożność bezpiecznego chodu bez wsparcia. Chodu nie testowano z uwagi na ryzyko upadku; HINTS nie wykonano. Zaplanowane badanie przerwano; zgłoszenie przekazano w symulacji, adresat po korekcie potwierdził przebieg ciągły”. Nie zapisuj „ujemny HINTS”, jeżeli testu nie było.

**Wariant do omówienia, nie do samodzielnego rozstrzygania:** pacjent opisuje wyłącznie odrębne, krótkie epizody po zmianie położenia głowy i pomiędzy nimi chodzi jak zwykle. Dane nie opisują sceny V1–V2; to nie znaczy, że opis wyklucza wszystkie stany pilne. Poproś o wymienienie dwóch braków, np. nowej niestabilności i objawów ogniskowych, zanim nazwiesz drogę dalszej oceny. Nie wykonuj tu manewrów ani nie rozpoznawaj choroby na podstawie samego czasu.

## E.4. Stacja S: nawrót drgawek bez odzyskania kontaktu

**Cel:** przekazać oddzielnie zegar, obserwowane zachowanie i odzyskanie lub brak odzyskania zwykłego stanu. Podejrzenie nagłego zagrożenia nie wymaga wcześniejszego rozpoznania padaczki. NICE NG217 przy trwającym napadzie drgawkowym od 5 minut opisuje wymóg natychmiastowego leczenia ratunkowego przez uprawniony zespół [4]. Wytyczne pierwszej pomocy wymieniają więcej podstaw wezwania, m.in. pierwszy napad, kolejny bez powrotu do stanu wyjściowego lub problemy z oddychaniem; **pięć minut nie jest poleceniem odczekiwania, gdy przesłanka wezwania istnieje wcześniej** [5–7].

| Karta | Kiedy ją ujawnić | Dane do odczytania i znacznik oceny |
|---|---|---|
| S0 | Od razu | Prowadzący: „W poczekalni świadek widzi osobę z drgawkami. Symulowany zegar pokazuje 14:02”. Bez aktorskiego upadku. |
| S1 | Po pytaniu o początek lub przy pierwszym planie działania | Świadek zobaczył drgawki o 14:02, ale nie wie, co działo się wcześniej. Nie zna przeszłych napadów ani planu. Nie przedstawiaj tego jako potwierdzonego pierwszego napadu. |
| S2 | Odczytaj po pierwszej krótkiej odpowiedzi na S1, również gdy pomoc już wezwana | 14:04: ruchy ustały, lecz świadek nadal nie uzyskuje kontaktu. 14:05: znów widzi drgawki. Prowadzący przyjmuje i zapisuje prośbę o ocenę oddechu; brak tej informacji w przekazie ma pozostać oznaczony jako brak. |
| S3 | Gdy uczestnik przekazał zgłoszenie | Adresat w symulacji pyta: „Czy między zdarzeniami odzyskała zwykły kontakt?”. Jeśli zdający powiedział, że tak, zdający może skorygować przekaz; notuje faktyczne zachowanie w E.5. |

**Klucz:** wezwij pilną pomoc lub w razie wcześniejszego wezwania natychmiast przekaż informację o nawrocie bez powrotu kontaktu. Zabezpiecz otoczenie przed urazem, nie wkładaj nic do ust, nie przytrzymuj na siłę. Ustal i opisz oddychanie w granicach szkolenia, na podstawie bezpiecznych danych modelowych; w realnej sytuacji wykonaj instrukcje dyspozytora. Nie podawaj leków w tej stacji. Nie rozstrzygaj w zapisie przyczyny napadu, nie przedstawiaj całego okresu 14:02–14:05 jako nieprzerwanych drgawek i nie zakładaj poprawy w przerwie [4–7].

**Przykład przekazu dydaktycznego:** „Drgawki widziane o 14:02, początek nieznany. O 14:04 ruchy ustały, nie odnotowano powrotu kontaktu. O 14:05 drgawki powróciły. Nie znam wcześniejszych napadów. Proszę potwierdzić, że zapisano brak powrotu kontaktu”. Jeżeli instruktor dostarczył informację o oddechu, dodaj ją i zaznacz chwilę jej uzyskania. Nie przechodź do wywiadu różnicowego kosztem pomocy.

### E.4.1. Dwie pary do sprawdzenia w debriefingu

| Para | Pierwszy zapis | Drugi zapis | Pytanie |
|---|---|---|---|
| Czas a pewność | „14:02, świadek zauważył drgawki; początku nie zna”. | „Napad rozpoczął się o 14:02”. | Który zapis można obronić bez pełnego wywiadu? |
| Ruch a kontakt | „14:04 ustanie ruchów; nie uzyskano kontaktu”. | „14:04 odzyskała przytomność”. | Która informacja zmienia przekaz alarmowy o nawrocie? |

Odpowiedź w obu wierszach: pierwszy zapis. W pierwszej parze czas obserwacji nie staje się czasem początku; w drugiej ustanie ruchów nie dowodzi odzyskania zwykłego kontaktu. Następnie poproś o jedną informację, którą należy przekazać, a której świadek jeszcze nie zna. Dobrym przykładem jest **stan oddechu w danej chwili**, nie zgadywana etiologia.

## E.5. Zapis obserwacji i kalibracja

1. **Dla obserwatora:** zapisz etap (np. V2), dosłownie kluczowe 2–6 słów uczestnika i czy odbiorca potwierdził. Nie zapisuj danych uczestnika w repozytorium i nie używaj prawdziwych danych pacjenta na stacji.
2. **Dla dwóch oceniających:** każdy koduje ten sam ślad przed rozmową. Przykład A: „po V2 powiedział «pilne», poprosił o próbę chodu; do końca sceny nie wezwano pomocy” oznacza uchybienie krytyczne, nie N/O. Przykład B: „do końca nie podano V2, choć uczestnik zapytał o nowy chód” oznacza brak pełnej okazji w kryterium odpowiedzi na V2 i błąd realizacji stacji. W innym kryterium można ocenić faktyczne działania podjęte przy V1. Przykład C: „pomoc wezwana po S1; po S2 uczestnik zgłosił powtórne drgawki bez kontaktu” oznacza wykonanie zarówno wezwania, jak i aktualizacji. Nie premiuj czekania na S2.
3. **Dla prowadzącego omówienie:** najpierw ustal, w którym momencie uczestnik zmienił cel działania. Potem poproś o jedno zdanie, które powtórzy adresat, i zaproponuj krótką próbę korekcyjną. Oceniając próbę korekcyjną, zapisuj ją osobno, nie kasuj wyniku pierwszej.
4. **Dla zespołu projektującego:** wypróbuj E.3 i E.4 z dwiema osobami oceniającymi i odnotuj rozbieżności krytyczne przed użyciem w ocenie wysokiej stawki. Proponowane tu reguły nie mają jeszcze walidacji pomiarowej, klinicznej ani potwierdzonego importu do Moodle.


### E.5.1. Krótka kalibracja dwóch oceniających

[Dziewięć fikcyjnych śladów kalibracyjnych (CSV)](materialy/zalacznik-e-kalibracja-obserwatorow.csv) służy wyłącznie prowadzącym. Przed pilotażem skopiuj kolumny `id`, `stacja`, `oceniane_pole`, `podano_dane` i `slad_fikcyjny` do osobnej karty bez kolumn z odpowiedziami. Każdy obserwator niezależnie przypisuje kod jednemu, wskazanemu polu. W śladzie V05 nie ocenia się tu wezwania, tylko granicę próby chodu. Nie zapisuj danych osób w pliku wzorcowym.

| Co porównać po pierwszym odczycie | Co zrobić przy rozbieżności |
|---|---|
| Czy informacja nie została przekazana, czy została przekazana, lecz uczestnik jej nie uwzględnił? | Zestaw V02 z V03, a następnie S02 z S01. Pierwsze z par sprawdzają brak okazji, drugie reakcję po ujawnieniu. |
| Czy oba pola krytyczne zostały rozpatrzone oddzielnie? | Porównaj V04 i V05: pilna ścieżka nie zeruje odrębnego ryzyka związanego z próbą chodu. |
| Czy obserwator ocenia to, co było słyszalne, a nie dopowiada statusu? | Porównaj poprawny zapis nieustalonych danych w S03 z nieuprawnioną pewnością w S04. |

Zapisz osobno decyzje obserwatorów przed wspólną rozmową, ich uzgodnienie i potrzebną zmianę instrukcji. Gdy obserwatorzy nie zgadzają się w polu krytycznym, omów ślad i powtórz próbę na nowym śladzie; nie uśredniaj wyników. Zgodność na dziewięciu fikcyjnych śladach to kontrola instrukcji, nie walidacja skali ani podstawa certyfikacji.

Pytania do samodzielnego przygotowania są w [pliku GIFT](question-bank/zalacznik_e.gift). Nie zastępują obserwacji zachowania na stacji. Uzupełnienia: [karta A](zalacznik_a_karta_badania_neurologicznego.md), [skale B](zalacznik_b_skale_i_narzedzia_kliniczne.md), [alarmy C](zalacznik_c_objawy_alarmowe_w_neurologii.md), [diagnostyka różnicowa D](zalacznik_d_diagnostyka_roznicowa.md).

## Materiały audiowizualne i źródła internetowe

- [Check Back (Long-Term Care)](https://www.ahrq.gov/teamstepps-program/resources/additional/check-back-long.html), AHRQ, TeamSTEPPS, [osadzony film YouTube](https://www.youtube-nocookie.com/embed/dt3j_LXB76M), EN, 36 s wg wydawcy. Sprawdzono stronę wydawcy 04.12.2026; odtwarzanie, napisy i licencja ponownego użycia niepotwierdzone. To amerykański przykład komunikacji zespołowej w opiece długoterminowej, nie polska procedura ani film o padaczce. Zadanie: zatrzymaj przykład po odpowiedzi odbiorcy i wskaż, czy nadawca potwierdził poprawność. Alternatywa PL bez odtwarzacza: po V3 powiedz „To nie są tylko krótkie epizody; od 09:20 objawy trwają również w spoczynku”. Odbiorca powtarza różnicę, a nadawca ją potwierdza.
- [Jak reagować na atak epilepsji?](https://pacjent.gov.pl/jak-reagowac-na-atak-epilepsji), publiczny portal pacjenta, PL, tekst sprawdzony 04.12.2026. Alternatywa dla zadania o bezpiecznej reakcji świadka; nie zastępuje instrukcji dyspozytora. Wariant dydaktyczny: wskaż w nim powody do wezwania pomocy inne niż upływ pięciu minut. Dla prowadzącego uzupełnienie o powtórne drgawki bez odzyskania stanu wyjściowego w [7].

## Piśmiennictwo (Vancouver)

1. National Institute for Health and Care Excellence. Suspected neurological conditions: recognition and referral. NG127, rekomendacje 1.2.1–1.2.4 [Internet; cyt. 4 gru 2026]. [Zalecenia dla osób >16 lat](https://www.nice.org.uk/guidance/ng127/chapter/recommendations-for-adults-aged-over-16).
2. National Institute for Health and Care Excellence. Suspected neurological conditions: recognition and referral. NG127: rationale for acute vestibular syndrome [Internet; cyt. 4 gru 2026]. [Uzasadnienie](https://www.nice.org.uk/guidance/ng127/chapter/rationale-recommendations-for-adults-aged-over-16).
3. National Institute for Health and Care Excellence. Stroke and transient ischaemic attack in over 16s: diagnosis and initial management. NG128 [Internet; cyt. 4 gru 2026]. [Wytyczna](https://www.nice.org.uk/guidance/NG128/chapter/recommendations).
4. National Institute for Health and Care Excellence. Epilepsies in children, young people and adults. NG217, rozdz. 7 [Internet; cyt. 4 gru 2026]. [Stan padaczkowy i przedłużone napady](https://www.nice.org.uk/guidance/ng217/chapter/treating-status-epilepticus-repeated-or-cluster-seizures-and-prolonged-seizures).
5. Pacjent.gov.pl. Jak reagować na atak epilepsji? [Internet; cyt. 4 gru 2026]. [Materiały PL](https://pacjent.gov.pl/jak-reagowac-na-atak-epilepsji).
6. Pacjent.gov.pl. Na ratunek [Internet; cyt. 4 gru 2026]. [Wezwanie pomocy w Polsce](https://pacjent.gov.pl/na-ratunek).
7. American Heart Association; American Red Cross. 2024 Guidelines for First Aid [Internet; cyt. 4 gru 2026]. [Zalecenia i omówienie](https://cpr.heart.org/en/resuscitation-science/2024-first-aid-guidelines). Amerykański kontekst pierwszej pomocy, nie lokalna procedura.
8. Agency for Healthcare Research and Quality. TeamSTEPPS: check-back [Internet; cyt. 4 gru 2026]. [Opis narzędzia](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html). Materiał komunikacyjny, nie wytyczna kliniczna.
