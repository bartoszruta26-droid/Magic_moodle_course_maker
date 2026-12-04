# Roadmap Magic Moodle Course Maker — wersje i kolejka rozwojowa

Data: 2026-12-04. Bazowy commit: [798137d](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/commit/798137d08f1420d127063cd3fd5e3af01cca59ab). Audyt: [PLUGIN-AND-MULTIMEDIA-AUDIT-20261204](docs/PLUGIN-AND-MULTIMEDIA-AUDIT-20261204.md). Kolejka strukturalna: [development-backlog.json](docs/development-backlog.json).

## Cel i status

15 planowanych wydań rdzenia, 45 prac, 135 zadań. Zachowano wszystkie 108 wcześniejszych ID i dodano 27 technicznych zadań. Nie są to numery opublikowanych wersji. Rdzeń 0.2.0, dodatek Moodle local_magicmoodle 0.1.19 alpha, pakiet ChatGPT w repozytorium 0.2.0 — trzy oddzielne strumienie wersjonowania. Zachować osobną numerację dodatku (monotoniczne version.php), pakietu ChatGPT i rdzenia; planowana numeracja poniżej dotyczy kamieni milowych rdzenia. Wydanie faktyczne wymaga odrębnej kontroli i autoryzacji.

Profil AutoPilot 0.41.2-1: domyślnie 1 przebieg × 3 kolejne wersje × 3 prace × 3 zadania × do 3 merytorycznych commitów (27 zadań, do 81 commitów), 180 s budżetu/commit, VERBOSE 4 / DEBUG 4. Jawne polecenie ma pierwszeństwo. Nie tworzyć sztucznych commitów; plan nie daje zgody na płatne wywołania, instalację, zmianę uprawnień, merge, publikację ani produkcyjne wdrożenie. Nie zmieniać istniejących harmonogramów ani checkpointów. Każde zadanie ma stabilny ID i kryterium odbioru; JSON jest statycznym backlogiem, nie drugim checkpointem. READY oznacza brak wymienionych zależności, nie zgodę na działanie ani wykonanie. BLOCKED oczekuje konkretnych poprzedników w DAG, nie całego wcześniejszego łańcucha. Uzgodnić aktualne dowody, checkpoint, uprawnienia i zakres; brak wykonawcy lub opcjonalny eksperyment nie blokuje niezależnej pracy. Stan DONE wyłącznie po odczycie zapisu i wymaganym CI lub weryfikacji artefaktu.

## Uzgodnienie starych wytycznych

| Dokument historyczny | Stan i przeniesienie |
|---|---|
| docs/CORE-ENGINE.md; docs/audyt-i-plan-konwersji-md-do-mbz.md | Rdzeń IR, MD, JSON, GIFT/XML i natywny backup już istnieją; pełny import kursu, przypisy, kotwice, folder/forum i restore obu profili pozostają otwarte (0.3, 0.11, 1.0). |
| docs/THIRD_STAGE_AUDIT.md; docs/SECOND_STAGE_AUDIT_AND_WEBUI.md | Część zabezpieczeń, manifest i testy natywne istnieją; regresje, minimalne uprawnienia, współbieżność i awarie nadal wymagają testów (0.2.1, 0.11, 0.12). |
| docs/COURSE_SYNC_PHASE1.md; docs/PUBLISH_RESUME_STATE.md; docs/moodle-activity-contract-matrix.md | Istnieją ograniczone aktualizacje i mapowania, nie pełna synchronizacja; chronić ręczne treści, próby, oceny, pliki (0.2.1, 0.11). |
| docs/COURSE-LAYOUT-AUDIT-20261204.md; docs/MAGIC-MOODLE-PLUGIN-PILOT.md | Szablon i część szkiców przygotowane, osobne gałęzie autorskie, nie wszystkie tematy i zasoby gotowe (0.3, 1.0). |
| docs/SCRIPT-AUDIT-20261204.md | Brak pustych skryptów/templates; wrappery i zakres konwersji nie są pełną implementacją wszystkich funkcji (0.2.1, 0.3, 0.10). |
| docs/REMOTE-COURSE-EDIT.md; docs/NATIVE-COURSE-BACKUP.md | Stronicowanie, selektywny download i native full/compact przygotowane; duże Book, upload, readback i odtworzenie compact otwarte (0.6, 0.11). |
| docs/architecture/GUI_PLATFORM_ARCHITECTURE.md; docs/architecture/API_V1.md | Wspólne API, GUI i drafty jako podstawa; edytor, historia, Android i publikacja zatwierdzana (0.12). |
| docs/04-AUTOMATION-AND-ETHICS.md; README.md | Zachować recenzję, prawa, dostępność, rozdzielenie źródeł i generowania; nie certyfikować przez heurystykę. |

Bazowy CI: 293 testy Python na 798137d, natywny Moodle 11 testów/82 asercje na 9a06367; inspektor backupu zmieniono później i wymaga aktualnego natywnego testu. Wszystkie historyczne dokumenty pozostają w repozytorium; roadmapa porządkuje dalsze zadania, nie usuwa ich historii. H5P jest priorytetem po zabezpieczeniu rdzenia i źródeł. Przewidywane funkcje opisują cele, nie istniejące funkcje.

## Wydajność wielojęzykowa i harmonogram

[Architektura Python/Rust/C++/SIMD/ASM](docs/POLYGLOT-PERFORMANCE-ARCHITECTURE.md) | [Harmonogram i podaż zadań](docs/EXECUTION-SCHEDULE.md). Trzy nowe wersje 0.2.2–0.2.4 obejmują profilowanie, porównawcze prototypy i selekcję na podstawie benchmarków. Nie zastępują PHP Moodle ani kanonicznego Course IR. Nie wymuszać natywnego backendu bez przewagi w rzeczywistym obciążeniu. H5P i redakcja mogą używać stabilnej ścieżki Python. Wyniki NO-GO są decyzjami eksperymentalnymi, nie potwierdzeniem funkcji.

## Wersje i funkcje

| Wersja | Kamień milowy | Prace | Zadania |
|---|---|---:|---:|
| 0.2.1 | Stabilizacja i odbiór istniejącego rdzenia | 3 | 9 |
| 0.2.2 | Profilowanie, benchmarki i przepustowość AutoPilot | 3 | 9 |
| 0.2.3 | Rust: bezpieczne przyspieszenie rdzenia | 3 | 9 |
| 0.2.4 | C++, SIMD i assembler: obliczenia oraz multimedia | 3 | 9 |
| 0.3.0 | Silnik redakcyjny i kompletność kursów | 3 | 9 |
| 0.4.0 | H5P: odbiór, walidacja i adapter Interactify | 3 | 9 |
| 0.5.0 | Natywna produkcja H5P i import Moodle | 3 | 9 |
| 0.6.0 | Manifest i niezawodny obieg multimediów | 3 | 9 |
| 0.7.0 | Diagramy, atlasy i ilustracje | 3 | 9 |
| 0.8.0 | Animacje 2D/3D i symulatory | 3 | 9 |
| 0.9.0 | Audio, filmy i modele generatywne | 3 | 9 |
| 0.10.0 | Dokumenty, prezentacje i materiały pomocnicze | 3 | 9 |
| 0.11.0 | Pełniejsza synchronizacja i odzyskiwanie Moodle | 3 | 9 |
| 0.12.0 | Wspólny interfejs API, WebUI, TUI, DesktopGUI i Android | 3 | 9 |
| 1.0.0 | Odbiór całości i wydanie stabilne | 3 | 9 |

## Harmonogram przebiegów

| Przebieg | Wersje | Zadania | Commity maks. |
|---:|---|---:|---:|
| 1 | 0.2.1 → 0.2.2 → 0.2.3 | 27 | 81 |
| 2 | 0.2.4 → 0.3.0 → 0.4.0 | 27 | 81 |
| 3 | 0.5.0 → 0.6.0 → 0.7.0 | 27 | 81 |
| 4 | 0.8.0 → 0.9.0 → 0.10.0 | 27 | 81 |
| 5 | 0.11.0 → 0.12.0 → 1.0.0 | 27 | 81 |

## Kolejka wykonawcza — kryteria odbioru

### 0.2.1 — Stabilizacja i odbiór istniejącego rdzenia

#### MM-0.2.1-1 — Bramki CI i kompatybilność

Kandydaci implementacyjni: Python/PHP. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.1-1.1 | Powtórzyć natywny backup po zmianie inspektora | Uruchomić Moodle 4.1 na aktualnym SHA, potwierdzić full/compact, site SHA i round-trip; przypisać run ID. | — |
| MM-0.2.1-1.2 | Macierz Python/PHP/Moodle | Testy Python 3.10 i 3.12 oraz udokumentowane zgodne PHP/Moodle; docelowa wersja produkcji tylko po odczycie. | — |
| MM-0.2.1-1.3 | Uzgodnić wersje i instrukcje | Oddzielne wersje rdzenia, dodatku Moodle i wtyczki ChatGPT; poprawić sprzeczne instrukcje i deklaracje funkcji. | MM-0.2.1-1.2 |

#### MM-0.2.1-2 — Odporność zapisów

Kandydaci implementacyjni: Python/PHP. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.1-2.1 | Zweryfikować dziennik .pending i wznowienie | Test awarii przed i po zapisie, atomowy raport i kontrolowane sprzątanie; brak ponownego zdalnego zapisu. | — |
| MM-0.2.1-2.2 | Stabilne identyfikatory źródłowe | Zmiana nazwy lub kolejności tematu nie tworzy duplikatu; test migracji istniejących idnumber i chapter ID. | — |
| MM-0.2.1-2.3 | Spójność blokad i operacji edycji | Test wyścigu, brakujące html nie zeruje treści, niejednoznaczny wynik wstrzymuje operację. | MM-0.2.1-2.1 |

#### MM-0.2.1-3 — Bezpieczeństwo i regresje

Kandydaci implementacyjni: Python/PHP. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.1-3.1 | Minimalne uprawnienia REST | Test kont bez prawa do kursu/aktywności i konta ograniczonego, nie tylko administratora. | MM-0.2.1-2.3 |
| MM-0.2.1-3.2 | Test rzeczywistych ocen GIFT | Natywne próby quizu 0/50/100, wielokrotny wybór, odpowiedzi częściowe i przedział liczbowy; nie zmieniać semantyki. | — |
| MM-0.2.1-3.3 | Weryfikacja dokumentacji i stanu wydania 0.2.0 | Odczyt stanu pakietu i zgodność plików; publikacja tylko po osobnej zgodzie. | MM-0.2.1-1.3 |

### 0.2.2 — Profilowanie, benchmarki i przepustowość AutoPilot

#### MM-0.2.2-1 — Pomiar referencyjny

Kandydaci implementacyjni: Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.2-1.1 | Inwentaryzacja wąskich gardeł Python | Profil CPU/I/O/RSS dla GIFT, Markdown, YAML, archiwów i manifestów na jawnych danych; rozdzielić sieć od CPU; zapisać baseline i SHA. | — |
| MM-0.2.2-1.2 | Powtarzalny harness benchmarków | Syntetyczne fixture, jawne rozmiary, warm/cold, 3 rozgrzewki, 10 pomiarów parowanych, p95 z 30 lub oznaczony jako estymacja; automatyczny raport JSON. | MM-0.2.2-1.1 |
| MM-0.2.2-1.3 | Testy różnicowe i bramka GO/NO-GO | Wzorzec Python, równoważne wyniki, limity, błędy UTF-8/GIFT, fuzzing; progi wydajności i pamięci ustalone przed pomiarem. | MM-0.2.2-1.2 |

#### MM-0.2.2-2 — Optymalizacja istniejącego kodu

Kandydaci implementacyjni: Python + CI. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.2-2.1 | Strumieniowanie, algorytmy i cache Python | Zmniejszyć zbędne odczyty/serializacje tylko w zmierzonych miejscach; kontrola pamięci, hashy, poprawności i p95. | MM-0.2.2-1.1, MM-0.2.2-1.3 |
| MM-0.2.2-2.2 | Przyrostowe testy i kompilacja | Graf wpływu zmian, cache zależności, szybki test wstępny i nadal pełne wymagane CI; zmierzyć osobno czas build i runtime. | MM-0.2.2-1.2 |
| MM-0.2.2-2.3 | Porównanie Python bazowy/zoptymalizowany | Raport wyników i decyzja o najlepszym wzorcu dla Rust/C++; brak przyspieszenia oznaczyć uczciwie. | MM-0.2.2-2.1, MM-0.2.2-1.3 |

#### MM-0.2.2-3 — Przepustowość zadań

Kandydaci implementacyjni: Python + AutoPilot. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.2-3.1 | Miernik zweryfikowanych zadań na godzinę | Zapisać obserwowany czas ścienny, unikalne DONE, VERIFY, CI, koszty, liczbę wywołań; nie liczyć commitów jako zadań. | — |
| MM-0.2.2-3.2 | DAG i adaptacyjna podaż READY | Walidacja cykli, stanów, priorytetów i izolacji; planować zadania niezależne podczas zewnętrznych bramek bez omijania kontroli. | MM-0.2.2-3.1 |
| MM-0.2.2-3.3 | Pomiar trzech porównywalnych okien | Zebrać baseline przepustowości i porównać zmiany organizacji; brak zegara lub wykonawcy oznaczyć UNKNOWN. | MM-0.2.2-3.2 |

### 0.2.3 — Rust: bezpieczne przyspieszenie rdzenia

#### MM-0.2.3-1 — Podstawa natywna

Kandydaci implementacyjni: Rust/Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.3-1.1 | Workspace Rust i ABI | Cargo.lock, przypięty toolchain, interfejs buforów i błędów; opcjonalny backend bez zmiany CLI; test kompilacji. | MM-0.2.2-1.3 |
| MM-0.2.3-1.2 | Adapter Python–Rust i pomiar FFI | Sprawdzić PyO3/maturin lub proces CLI; batch, ownership, Unicode, błędy, fallback i punkt opłacalności. | MM-0.2.3-1.1, MM-0.2.2-1.2 |
| MM-0.2.3-1.3 | Testy przenośności i bezpieczeństwa Rust | Linux x86_64/AArch64 tam, gdzie jest wykonawca; fuzzing, limity wejścia, audyt unsafe/FFI, odczyt rzeczywistych testów. | MM-0.2.3-1.2 |

#### MM-0.2.3-2 — Prototypy mierzone

Kandydaci implementacyjni: Rust/Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.3-2.1 | Skaner GIFT/UTF-8 w Rust | Porównać parser etapowy z Pythonem dla poprawnych i błędnych danych; zachować pełną semantykę pytań; native wyłącznie po GO. | MM-0.2.3-1.2, MM-0.2.2-2.3, MM-0.2.1-3.2 |
| MM-0.2.3-2.2 | Manifesty, deduplikacja i strumienie w Rust | Prototyp ograniczonych buforów i skanowania plików; nie osłabić walidacji ścieżek, symlinków ani limitów. | MM-0.2.3-1.2, MM-0.2.2-2.3 |
| MM-0.2.3-2.3 | Inspekcja ZIP/TAR/H5P w Rust | Porównać bezpieczną inspekcję, złośliwe fixture i pamięć; nie zastępować natywnego backupu Moodle. | MM-0.2.3-1.2, MM-0.2.2-2.3, MM-0.2.1-1.1 |

#### MM-0.2.3-3 — Decyzja i integracja

Kandydaci implementacyjni: Rust/Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.3-3.1 | Benchmark Rust kontra Python | Identyczne obciążenia i wynik, mediana, p95, RSS, FFI i build; progi architektury GO/NO-GO. | MM-0.2.3-2.1, MM-0.2.3-2.2, MM-0.2.3-2.3, MM-0.2.3-1.3 |
| MM-0.2.3-3.2 | Opcjonalny wybór backendu Rust | Włączyć tylko zatwierdzone kernele; tryb auto/fallback, wymuszony backend jawnie błędny gdy niedostępny; testy różnicowe. | MM-0.2.3-3.1 |
| MM-0.2.3-3.3 | Pakowanie i dowody Rust | Test instalacji bez kompilatora z fallbackiem i opcjonalnego wheel/CLI, ABI, licencje, hash; zapisać decyzję NO-GO jeśli brak korzyści. | MM-0.2.3-3.2 |

### 0.2.4 — C++, SIMD i assembler: obliczenia oraz multimedia

#### MM-0.2.4-1 — Natywny backend C++

Kandydaci implementacyjni: C++/Python/Rust. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.4-1.1 | CMake i ABI C++/Python | C++17/20 według toolchain, wersjonowany interfejs partii buforów, RAII i fallback; nie zastępować launcherów fałszywym silnikiem. | MM-0.2.2-1.3 |
| MM-0.2.4-1.2 | Kernele skalarne C++ | Wybrać zmierzony fragment skanowania danych, obrazu/audio/geometrii, najpierw sprawdzone biblioteki i poprawność. | MM-0.2.4-1.1, MM-0.2.2-2.3 |
| MM-0.2.4-1.3 | Porównanie C++ i Rust z najlepszym Pythonem | Te same dane i kontrakt, -O2/-O3, porównanie pełnego pipeline i kosztu FFI; bez wymuszenia migracji. | MM-0.2.4-1.2, MM-0.2.3-3.1 |

#### MM-0.2.4-2 — SIMD oraz C++ z ASM

Kandydaci implementacyjni: C++ intrinsics/ASM. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.4-2.1 | Intrinsics x86-64/AArch64 | SSE2/AVX2 oraz NEON tylko przy wsparciu CPU; test scalar fallback, wyrównania, ogonów i granic buforów. | MM-0.2.4-1.2 |
| MM-0.2.4-2.2 | Eksperyment C++ + ASM | Opcjonalny mały niekryptograficzny kernel po profilowaniu, .S lub inline asm, ABI i dispatch; jeśli brak kandydata, udokumentować NO-GO. | MM-0.2.4-2.1, MM-0.2.4-1.3 |
| MM-0.2.4-2.3 | Bramka SIMD/ASM i sanitizers | ASan/UBSan, fuzz, test rzeczywistej architektury, >=1.15x kernel i >=5% pełna redukcja czasu dla ASM; inaczej odrzucić. | MM-0.2.4-2.2 |

#### MM-0.2.4-3 — Wdrożenie optymalizacji

Kandydaci implementacyjni: C++/Rust/Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.2.4-3.1 | Selekcja najlepszego backendu per kernel | Wynik porównawczy Python/Rust/C++/intrinsics/ASM, próg rozmiaru partii, brak degradacji i utraty przenośności. | MM-0.2.4-1.3, MM-0.2.4-2.3, MM-0.2.3-3.2 |
| MM-0.2.4-3.2 | Kompilacja przyrostowa, LTO/PGO i pakowanie | Porównać koszt budowy i wykonania, bez -march=native w uniwersalnych buildach; opcjonalne artefakty i test fallback. | MM-0.2.4-3.1 |
| MM-0.2.4-3.3 | Benchmark pełnego kursu i raport decyzji | Mierzalne E2E, pamięć, p95, zgodność i CI na tym samym SHA; zastosować tylko potwierdzone przyspieszenia. | MM-0.2.4-3.2 |

### 0.3.0 — Silnik redakcyjny i kompletność kursów

#### MM-0.3.0-1 — Źródła i konspekty

Kandydaci implementacyjni: Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.3.0-1.1 | Inwentaryzacja aktywnych gałęzi kursowych | Odczyt pełnego SHA i course.md każdego kursu; brakujące tematy i numeracja bez zgadywania. | — |
| MM-0.3.0-1.2 | Standardy redakcyjne per kurs | Wczytanie rzeczywistych wymagań, długości, tabel, diagramów, źródeł i pytań; brak uniwersalnego nadpisania. | MM-0.3.0-1.1 |
| MM-0.3.0-1.3 | Szablony i uzupełnianie szkiców | Audyt dziewięciu kursów, bezpieczne uzupełnianie wyłącznie zatwierdzonych braków; szablony niepublikowalne. | MM-0.3.0-1.2 |

#### MM-0.3.0-2 — Autorstwo i recenzja

Kandydaci implementacyjni: Python/ChatGPT. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.3.0-2.1 | Integracja Book Parser X | Weryfikowalny podział, recenzja fragmentów i scalenie z hashami; bez utraty tabel i źródeł. | MM-0.3.0-1.2 |
| MM-0.3.0-2.2 | Badania i bibliografia | Zweryfikowane odnośniki/DOI, rozróżnienie dowodów od interpretacji, Vancouver gdy wymagany; raport luk. | MM-0.3.0-1.2 |
| MM-0.3.0-2.3 | Redakcja, dostępność i case studies | Kontrola merytoryczna, językowa, dydaktyczna i odpowiedni recenzent; rzeczywiste studia przypadków i pytania. | MM-0.3.0-2.2 |

#### MM-0.3.0-3 — Przygotowanie treści

Kandydaci implementacyjni: Python; optional Rust. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.3.0-3.1 | Markdown i semantyczny HTML | Testy tabel, matematyki, przypisów, kotwic, Mermaid i sanitacji; bez cichej utraty treści. | — |
| MM-0.3.0-3.2 | Powiązanie quizów per temat | Mapowanie stabilnych ID, wykrycie osieroconych lub podwójnych banków i zachowanie punktacji. | MM-0.2.1-2.2, MM-0.2.1-3.2, MM-0.3.0-1.1 |
| MM-0.3.0-3.3 | Eksport modułowy z manifestem | Przygotować odrębne katalogi, raport braków i source SHA, kurs ukryty (visible=0); import pełnego zakresu tylko po walidacji. | MM-0.3.0-1.3, MM-0.3.0-3.1, MM-0.3.0-3.2 |

### 0.4.0 — H5P: odbiór, walidacja i adapter Interactify

#### MM-0.4.0-1 — Model i bezpieczeństwo

Kandydaci implementacyjni: Python; optional Rust. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.4.0-1.1 | Model aktywności H5P | Loader, schema h5p.yaml, Course IR i jawne reguły publikacji; pusty pakiet blokuje. | MM-0.3.0-3.1 |
| MM-0.4.0-1.2 | Walidator archiwum H5P | Testy zip-slip, duplikatów, symlinków, limitów rozpakowania, h5p.json/content.json i zależności. | MM-0.4.0-1.1 |
| MM-0.4.0-1.3 | Rejestr typów i bibliotek | Sprawdzać mainLibrary, semantykę i wersje zależności, licencje oraz zgodność z Moodle. | MM-0.4.0-1.1 |

#### MM-0.4.0-2 — Integracja Interactify

Kandydaci implementacyjni: Python/JS. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.4.0-2.1 | Adapter dziewięciu typów H5P | Mapować wejście/wyjście i limity; Quiz, Book, Video, Accordion, Cards, Blanks, DragText, Single Choice, Crossword. | MM-0.4.0-1.1, MM-0.4.0-1.3 |
| MM-0.4.0-2.2 | Próbny odbiór rzeczywistego pakietu | Autoryzowany test .h5p, pełne bajty i hash, nie URL; przy braku transferu HANDOFF_READY. | MM-0.4.0-1.2, MM-0.4.0-2.1 |
| MM-0.4.0-2.3 | Kontrola dydaktyczna H5P | Feedback, dostępność, odpowiedzi i timestampy z rzeczywistego filmu; bool nie zastępuje wag GIFT. | MM-0.4.0-2.1, MM-0.3.0-2.3 |

#### MM-0.4.0-3 — Import lokalny

Kandydaci implementacyjni: Python/JS. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.4.0-3.1 | H5P w planie i raportach | Sprawdzony plik i manifest, capability check, jawny stan niewspierany bez adaptera. | MM-0.4.0-1.2 |
| MM-0.4.0-3.2 | Eksport SCORM i granice | Zweryfikować realny pakiet SCORM tylko jeśli dostępny; nie deklarować eksportu symulacji ról. | MM-0.4.0-2.1 |
| MM-0.4.0-3.3 | Testy rzeczywistego odtwarzacza | Odtworzyć syntetyczny pakiet w zgodnym testowym runtime, sprawdzić klawiaturę i wyniki; bez produkcji. | MM-0.4.0-1.2, MM-0.4.0-1.3 |

### 0.5.0 — Natywna produkcja H5P i import Moodle

#### MM-0.5.0-1 — Generowanie offline

Kandydaci implementacyjni: Python/JS; optional Rust. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.5.0-1.1 | Generator bazowego H5P | Użyć rzeczywistych zgodnych bibliotek, h5p.json/content.json i licencji; odtwarzalny pakiet. | MM-0.4.0-1.2, MM-0.4.0-1.3 |
| MM-0.5.0-1.2 | Fiszki, quizy i książki | Sprawdzić trzy reprezentatywne biblioteki i odczyt wyników, zachować klucze odpowiedzi. | MM-0.5.0-1.1 |
| MM-0.5.0-1.3 | Bank typów zaawansowanych | Sprawdzić biblioteki Drag and Drop, Image Hotspots, Branching Scenario, Virtual Tour 360; implementować wyłącznie potwierdzone. | MM-0.5.0-1.1 |

#### MM-0.5.0-2 — Integracja Moodle

Kandydaci implementacyjni: PHP/Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.5.0-2.1 | Adapter natywnego importu H5P | Potwierdzić publiczne/uprawnione API, Content bank i mod_h5pactivity w Moodle 4.1; brak dostępności blokuje tylko wdrożenie. | MM-0.4.0-3.1, MM-0.5.0-1.1, MM-0.2.1-3.1 |
| MM-0.5.0-2.2 | Idempotencja H5P i wersjonowanie | Stałe ID, hash pakietu, konflikt rewizji, brak nadpisania historii ocen. | MM-0.5.0-2.1, MM-0.2.1-2.2 |
| MM-0.5.0-2.3 | Oceny i ukończenie aktywności | Test natywny prób, ocen, completion oraz zachowania wcześniejszych prób przy aktualizacji. | MM-0.5.0-2.2 |

#### MM-0.5.0-3 — Walidacja i odzyskiwanie

Kandydaci implementacyjni: PHP/JS/Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.5.0-3.1 | Backup/restore H5P | Odtworzyć kurs z H5P, bibliotekami i mediami na izolowanej instancji, sprawdzić odtwarzanie. | MM-0.5.0-2.3, MM-0.2.1-1.1 |
| MM-0.5.0-3.2 | Zabezpieczenia H5P i CSP | Ograniczenia zaufanych bibliotek, importu, nieautoryzowanych skryptów i połączeń; test negatywny. | MM-0.5.0-2.1 |
| MM-0.5.0-3.3 | Raport zgodności i test pilota | Jeden reprezentatywny pakiet medyczny i katechetyczny po recenzji, wynik wersji Moodle i runtime. | MM-0.5.0-1.2, MM-0.5.0-3.1, MM-0.5.0-3.2, MM-0.4.0-2.3 |

### 0.6.0 — Manifest i niezawodny obieg multimediów

#### MM-0.6.0-1 — Rejestr materiałów

Kandydaci implementacyjni: Python; optional Rust. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.6.0-1.1 | Schemat media-manifest | Stabilny ID, topic, source SHA, dostawca, MIME, rozmiar, licencja, SHA-256, recenzja, alt/transkrypt. | — |
| MM-0.6.0-1.2 | Magazyn adresowany treścią | Plan i deduplikacja, autoryzowane trwałe referencje; brak dużych binariów i sekretów w Git. | MM-0.6.0-1.1 |
| MM-0.6.0-1.3 | Odbiór plików od dostawców | Rzeczywiste bytes i MIME, hash, TTL linków, quarantine; brak publicznego udostępniania bez zgody. | MM-0.6.0-1.2, MM-0.6.0-3.1 |

#### MM-0.6.0-2 — Transfery

Kandydaci implementacyjni: Python/PHP; optional Rust. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.6.0-2.1 | Pobieranie wznawialne i blokady | Weryfikacja zerowych plików, awarii, symlinków, dzienników i hash końcowy; brak duplikatów. | MM-0.6.0-1.2 |
| MM-0.6.0-2.2 | Duże uploady do Moodle | Uprawnione staging/draft i File API, limity serwera, test fragmentów i odczyt końcowy; nie zakładać REST. | MM-0.6.0-2.1, MM-0.2.1-3.1 |
| MM-0.6.0-2.3 | Synchronizacja cache i repozytorium | Raport missing/verified/conflict, wznowienie i kontrola praw; bez automatycznego kasowania. | MM-0.6.0-1.2, MM-0.6.0-2.1 |

#### MM-0.6.0-3 — Kontrole wspólne

Kandydaci implementacyjni: Python/Rust. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.6.0-3.1 | Kontrola MIME, formatów i archiwów | Dekodowanie, ograniczenia rozmiaru, pliki uszkodzone i niezgodne; raport bezpieczny. | MM-0.6.0-1.1 |
| MM-0.6.0-3.2 | Kontrola kosztu i autoryzacji | Przed płatną generacją model, limit budżetu, cena i zgoda; identyfikator zlecenia do pojedynczego rozliczenia. | MM-0.6.0-1.1 |
| MM-0.6.0-3.3 | Licencje, RODO i dostępność | Pochodzenie, prawo do użycia, zgoda na głos/wizerunek, napisy, alt; blokada niejasnych praw. | MM-0.6.0-1.1 |

### 0.7.0 — Diagramy, atlasy i ilustracje

#### MM-0.7.0-1 — Diagramy strukturalne

Kandydaci implementacyjni: Mermaid/SVG/JS. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.7.0-1.1 | Adapter Mermaid | Render z .mmd, walidacja składni i eksport; zachować źródło oraz hash. | MM-0.6.0-1.1 |
| MM-0.7.0-1.2 | Adapter SVG Diagram i Lucid | Przetestować przekazanie danych strukturalnych i odbiór SVG/PNG; wygasające URL nie są plikiem. | MM-0.6.0-1.3 |
| MM-0.7.0-1.3 | Biblioteka diagramów kursowych | Algorytmy medyczne, mapy pojęć, schematy sakramentalne z potwierdzonymi źródłami. | MM-0.7.0-1.1, MM-0.3.0-2.2 |

#### MM-0.7.0-2 — Ilustracje

Kandydaci implementacyjni: Python/SVG; optional C++. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.7.0-2.1 | Adapter SVG.new | Wektoryzacja autoryzowanego obrazu, kontrola ścieżek, kolorów i utraty detali. | MM-0.6.0-1.3 |
| MM-0.7.0-2.2 | Canva i grafiki generatywne | Szablony plansz, infografik i okładek; kontrola praw, kosztów i prawidłowości treści. | MM-0.6.0-1.3, MM-0.6.0-3.2, MM-0.6.0-3.3 |
| MM-0.7.0-2.3 | Atlas anatomii i znakowanie | Zweryfikowane struktury i podpisy, referencje do źródeł, alternatywy tekstowe. | MM-0.7.0-1.3, MM-0.6.0-3.3 |

#### MM-0.7.0-3 — Publikowalne zasoby

Kandydaci implementacyjni: Python/JS. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.7.0-3.1 | Sanitacja SVG i eksport PNG | Odrzucić skrypty i niebezpieczne referencje; test wyświetlania na Moodle. | MM-0.6.0-3.1 |
| MM-0.7.0-3.2 | Spójność stylistyczna kursów | Palety, typografia, kontrast, szablony; test w trybach jasnym i ciemnym. | MM-0.6.0-3.3 |
| MM-0.7.0-3.3 | Pilotaż pakietu ilustracji | Zatwierdzony zestaw grafik i diagramów z rejestrem, test poprawnego osadzenia w Book. | MM-0.7.0-1.3, MM-0.7.0-3.1, MM-0.7.0-3.2 |

### 0.8.0 — Animacje 2D/3D i symulatory

#### MM-0.8.0-1 — Deterministyczne animacje

Kandydaci implementacyjni: JS/TS/WebGL; optional C++/Wasm. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.8.0-1.1 | Generator SVG/CSS | Sterowalne animacje, pauza, prefers-reduced-motion i alternatywa statyczna. | MM-0.7.0-3.1 |
| MM-0.8.0-1.2 | Canvas i wykresy interaktywne | Test jednostek, osi, wartości i zakresów, responsywność i klawiatura. | MM-0.6.0-1.1 |
| MM-0.8.0-1.3 | WebGL/Three.js i modele 3D | Zweryfikowany glTF/GLB, kontrola geometrii, ograniczenia sprzętu i fallback. | MM-0.6.0-3.1 |

#### MM-0.8.0-2 — Symulatory dydaktyczne

Kandydaci implementacyjni: JS/TS; optional C++/Rust. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.8.0-2.1 | Symulator neurologiczny | Przypadki syntetyczne, odruchy i decyzje z recenzją kliniczną, nie narzędzie diagnostyczne. | MM-0.8.0-1.1, MM-0.3.0-2.2 |
| MM-0.8.0-2.2 | Symulator pulmonologiczny | Krzywe przepływ–objętość i parametry syntetyczne, test matematyczny oraz recenzja. | MM-0.8.0-1.2, MM-0.3.0-2.2 |
| MM-0.8.0-2.3 | Symulator endokrynologiczny i biomechaniczny | Modele sprzężeń i ruchu z jawnymi uproszczeniami i sprawdzonymi zakresami. | MM-0.8.0-1.2, MM-0.3.0-2.2 |

#### MM-0.8.0-3 — Integracja i QA

Kandydaci implementacyjni: JS/HTML/CSS/Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.8.0-3.1 | Bezpieczny hosting symulacji | Izolowany sandbox, CSP, offline lub uprawniony hosting; nie wstrzykiwać JS do Moodle. | MM-0.8.0-1.1, MM-0.8.0-1.2 |
| MM-0.8.0-3.2 | Testy UX i dostępności | Replit/UX Pilot lub dostępny wykonawca; sprawdzenie mobile, klawiatury, animacji i wydajności. | MM-0.8.0-3.1 |
| MM-0.8.0-3.3 | Animacje katechetyczne | Witraże, światło, symbolika i chronologia, recenzja i wersja bez ruchu. | MM-0.8.0-1.1, MM-0.3.0-2.2 |

### 0.9.0 — Audio, filmy i modele generatywne

#### MM-0.9.0-1 — Audio

Kandydaci implementacyjni: Python/ONNX/C++; optional SIMD. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.9.0-1.1 | Adapter Piper/ONNX | Sprawdzić rzeczywiste modele PL, execution providers i licencję; pomiar czasu i jakości. | MM-0.6.0-1.1 |
| MM-0.9.0-1.2 | Adapter ElevenLabs | Scenariusz, wybór aktualnego głosu, estymacja kosztu i zatwierdzenie; jedno zlecenie i odbiór. | MM-0.6.0-1.3, MM-0.6.0-3.2, MM-0.6.0-3.3 |
| MM-0.9.0-1.3 | Audiobook i napisy | Segmenty z kontrolą ciągłości, oryginalny sample rate/bit depth, transkrypt i VTT/SRT; brak fikcyjnego Hi-Res. | MM-0.6.0-3.3, MM-0.3.0-2.3 |

#### MM-0.9.0-2 — Filmy

Kandydaci implementacyjni: Python/FFmpeg. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.9.0-2.1 | Adapter RunComfy | Wybrać model i cenę, zgoda, jednorazowe zlecenie, zweryfikować odbiór filmu. | MM-0.6.0-1.3, MM-0.6.0-3.2, MM-0.6.0-3.3 |
| MM-0.9.0-2.2 | Adapter Morphix i Creative Studio | Warianty modelu i eksport, kontrola kosztów, rzeczywiste metadane; bez duplikatów. | MM-0.6.0-1.3, MM-0.6.0-3.2, MM-0.6.0-3.3 |
| MM-0.9.0-2.3 | Film instruktażowy | Storyboard, narracja, napisy i recenzja anatomii/techniki, bez fałszywych demonstracji klinicznych. | MM-0.9.0-3.2, MM-0.3.0-2.3 |

#### MM-0.9.0-3 — Multimedia złożone

Kandydaci implementacyjni: Python/C++; optional SIMD. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.9.0-3.1 | Modele 3D z generatorów | Weryfikacja geometrii, wymiarów i licencji; generatywne modele nie zastępują atlasu. | MM-0.8.0-1.3, MM-0.6.0-3.3 |
| MM-0.9.0-3.2 | Montaż i transkodowanie | Zweryfikowane pliki MP4/WebM/WAV/FLAC, wersja lekka i napisy; porównanie jakości. | MM-0.6.0-3.1 |
| MM-0.9.0-3.3 | Wideo interaktywne | Rzeczywiste timestampy i dostępność napisów, H5P w zgodnym runtime, tylko autoryzowany materiał. | MM-0.4.0-2.1, MM-0.4.0-2.3, MM-0.9.0-3.2 |

### 0.10.0 — Dokumenty, prezentacje i materiały pomocnicze

#### MM-0.10.0-1 — Dokumenty

Kandydaci implementacyjni: Python; optional native libs. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.10.0-1.1 | Eksport DOCX | Źródło kanoniczne, style, przypisy, tabele, ilustracje i test otwarcia. | MM-0.3.0-3.1 |
| MM-0.10.0-1.2 | Eksport PDF | Weryfikacja układu, czcionek, polskich znaków, linków i dostępności w możliwym zakresie. | MM-0.3.0-3.1 |
| MM-0.10.0-1.3 | Eksport arkuszy i kart oceny | Wzory, walidacja jednostek i obliczeń, dane syntetyczne; brak danych pacjentów. | MM-0.3.0-2.3 |

#### MM-0.10.0-2 — Prezentacje

Kandydaci implementacyjni: Python/JS. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.10.0-2.1 | Adapter SlideForge | Preflight przed kosztem, edytowalny PPTX, weryfikacja slajdów i hash. | MM-0.6.0-1.3, MM-0.6.0-3.2 |
| MM-0.10.0-2.2 | Adapter Canva | Szablony dydaktyczne, prawa, rzeczywisty eksport i kontrola zgodności ze źródłem. | MM-0.6.0-1.3, MM-0.6.0-3.2 |
| MM-0.10.0-2.3 | Scenariusze wykładowe | Powiązanie slajdów z celami i źródłami, wersje dla wykładowcy i słuchacza. | MM-0.3.0-2.3 |

#### MM-0.10.0-3 — Materiały pomocnicze

Kandydaci implementacyjni: Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.10.0-3.1 | Fiszki, formularze i zadania | Interactify/Jotform tylko odpowiedni typ i zakres; Moodle jako źródło ocen. | MM-0.4.0-2.1, MM-0.3.0-2.3 |
| MM-0.10.0-3.2 | Pakiet dla nauczyciela | Klucze odpowiedzi, wskazówki i kryteria oceny z odrębnymi uprawnieniami. | MM-0.3.0-3.2 |
| MM-0.10.0-3.3 | Eksport wieloformatowy | Jedno źródło, manifest pochodnych i test zgodności treści; wersje językowe po recenzji. | MM-0.10.0-1.1, MM-0.10.0-1.2, MM-0.10.0-1.3, MM-0.10.0-2.3, MM-0.10.0-3.2 |

### 0.11.0 — Pełniejsza synchronizacja i odzyskiwanie Moodle

#### MM-0.11.0-1 — Odczyt i konflikty

Kandydaci implementacyjni: Python/PHP; optional Rust. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.11.0-1.1 | Stronicowanie rozdziałów dużej Book | Dzielić pojedynczą aktywność przekraczającą limit; test kompletności i stabilności kursu. | MM-0.2.1-2.1 |
| MM-0.11.0-1.2 | Porównanie trójstronne local/base/remote | Wykryć ręczne zmiany, identyfikatory, revision i no-op; bez automatycznego nadpisania. | MM-0.2.1-2.2 |
| MM-0.11.0-1.3 | Zgodność rewizji i dzienników | Test edycji i przerwanych operacji z zachowaniem CMID/instance ID oraz odczytem HTML. | MM-0.11.0-1.2, MM-0.2.1-2.3 |

#### MM-0.11.0-2 — Rozszerzenie adapterów

Kandydaci implementacyjni: PHP/Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.11.0-2.1 | Book/Glossary/Assignment | Jawne dozwolone pola, zachowanie ręcznych treści, prac i ocen; testy natywne. | MM-0.11.0-1.3, MM-0.2.1-3.1 |
| MM-0.11.0-2.2 | Quiz/Resource/H5P | Zachowanie prób i plików, wersjonowanie pytań; test braku duplikacji. | MM-0.11.0-1.3, MM-0.5.0-2.3, MM-0.6.0-2.2 |
| MM-0.11.0-2.3 | Folder/Forum/pozostałe aktywności | Sprawdzić dostępne API i dodać tylko zweryfikowane typy; brak wsparcia jawnie raportować. | MM-0.2.1-3.1 |

#### MM-0.11.0-3 — Kopie i przywracanie

Kandydaci implementacyjni: PHP/Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.11.0-3.1 | Odtworzenie full i compact oddzielnie | Dwa natywne restore na izolowanej instancji, zachowanie struktury, brak danych uczestników. | MM-0.2.1-1.1 |
| MM-0.11.0-3.2 | Odtworzenie pominiętych Resource | Manifest wszystkich plików, sekcji, ustawień i hash; brak automatycznego nadpisania. | MM-0.11.0-3.1, MM-0.6.0-2.3 |
| MM-0.11.0-3.3 | Plan awaryjny i test przerwania | Kontrola świeżości backupu, wersji witryny, rollback i rejestr awarii. | MM-0.11.0-3.2, MM-0.11.0-1.3 |

### 0.12.0 — Wspólny interfejs API, WebUI, TUI, DesktopGUI i Android

#### MM-0.12.0-1 — API i kolejka

Kandydaci implementacyjni: Python. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.12.0-1.1 | Historia wersji roboczych | API z rewizją, konflikt 409, bezpieczny rollback i testy kontraktowe. | MM-0.2.1-2.2 |
| MM-0.12.0-1.2 | Status zadań i artefaktów | Wspólny model kolejki, bez deklaracji autonomicznego hosta, śledzenie dowodów i kosztu. | MM-0.6.0-1.1, MM-0.2.2-3.2 |
| MM-0.12.0-1.3 | Role, uwierzytelnienie i prywatność | Least privilege, lokalny bind domyślnie, kontrola sesji, brak sekretów w logach. | MM-0.12.0-1.1 |

#### MM-0.12.0-2 — Interfejsy

Kandydaci implementacyjni: JS/TS/Python/Kotlin. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.12.0-2.1 | WebUI edytor i podgląd | Podgląd Markdown, H5P, diagramów i animacji, izolacja aktywnej treści. | MM-0.12.0-1.3, MM-0.4.0-3.3 |
| MM-0.12.0-2.2 | TUI i DesktopGUI | Wspólne usługi, testy wersji roboczych, raportów i konfliktów. | MM-0.12.0-1.3 |
| MM-0.12.0-2.3 | AndroidGUI offline | Ustalić platformy, minimalną wersję Android, Room i synchronizację konfliktów; nie zakładać gotowej aplikacji. | MM-0.12.0-1.3 |

#### MM-0.12.0-3 — QA i publikacja

Kandydaci implementacyjni: Python/JS/PHP. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-0.12.0-3.1 | Testy przeglądarkowe i mobilne | Weryfikacja autoryzowanego środowiska, klawiatury i responsywności. | MM-0.12.0-2.1, MM-0.12.0-2.2 |
| MM-0.12.0-3.2 | Przepływ publikacji zatwierdzanej | Plan, backup, jawna zgoda, odczyt kontrolny; brak produkcyjnego zapisu w testach. | MM-0.12.0-1.3, MM-0.11.0-3.3 |
| MM-0.12.0-3.3 | Instrukcje operacyjne i migracja | Spójna dokumentacja, backup ustawień, macierz wersji i rollback. | MM-0.12.0-3.2 |

### 1.0.0 — Odbiór całości i wydanie stabilne

#### MM-1.0.0-1 — Pilotaże

Kandydaci implementacyjni: Python/PHP/JS. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-1.0.0-1.1 | Pilotaż kursu medycznego | Rzeczywisty wybrany moduł, Book, quiz, H5P, grafiki, audio i symulator, recenzja kliniczna. | MM-0.5.0-3.3, MM-0.8.0-2.1, MM-0.7.0-3.3, MM-0.9.0-1.3 |
| MM-1.0.0-1.2 | Pilotaż katechetyczny | Zgodność z zatwierdzonym konspektem i recenzją, książka, H5P i narracja. | MM-0.5.0-3.3, MM-0.8.0-3.3, MM-0.9.0-1.3 |
| MM-1.0.0-1.3 | Pilotaż dużego kursu | Kontrola wszystkich modułów, rozmiarów, kompletności, migracji i stabilnych identyfikatorów. | MM-0.3.0-3.3, MM-0.11.0-3.3 |

#### MM-1.0.0-2 — Kryteria końcowe

Kandydaci implementacyjni: Python/Rust/C++/PHP/JS. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-1.0.0-2.1 | Natywne testy importu i restore | Test aktualnego SHA, jawne wersje Moodle i PHP, powtórzenie importu bez duplikacji. | MM-1.0.0-1.1, MM-1.0.0-1.2, MM-1.0.0-1.3, MM-0.5.0-3.1 |
| MM-1.0.0-2.2 | Bezpieczeństwo, dostępność i recenzje | Przegląd uprawnień, licencji, testy technologii asystujących; nierozwiązane krytyczne braki blokują. | MM-1.0.0-2.1, MM-0.12.0-3.1 |
| MM-1.0.0-2.3 | Wydajność i koszt | Zmierzony baseline, porównanie czasu i kosztów, limity oraz ponowienia; bez obietnic procentów. | MM-0.2.4-3.3, MM-0.2.2-3.3, MM-1.0.0-1.3 |

#### MM-1.0.0-3 — Wydanie

Kandydaci implementacyjni: Python/CI. Ostateczny wybór zależy od zgodności i pomiarów.

| ID | Zadanie | Kryterium odbioru | Zależności |
|---|---|---|---|
| MM-1.0.0-3.1 | Przygotować spójne pakiety | Reproducible build, sumy SHA-256, changelog i macierz kompatybilności trzech komponentów. | MM-1.0.0-2.2, MM-1.0.0-2.3, MM-0.12.0-3.3 |
| MM-1.0.0-3.2 | Przegląd i autoryzacja scalenia | Wymagane CI, aktualna baza i HEAD, zgoda; nie obchodzić ochrony gałęzi. | MM-1.0.0-3.1 |
| MM-1.0.0-3.3 | Wydanie i odbiór hosta | Odrębnie autoryzowane publikacje GitHub/ChatGPT i wdrożenie Moodle, odczyt wersji i pakietu. | MM-1.0.0-3.2 |

## Procedura realizacji i bramki wydania

Przed pracą: aktualny HEAD, reguły, stan checkpointu, rzeczywiste narzędzia. Plan → merytoryczna zmiana → zapis warunkowy → odczyt → test → dowody. Jedna aktywna operacja zapisu na współdzielonym ref; przy niezależnych autoryzowanych wykonawcach osobne gałęzie i koordynacja. CI oczekujące oznacza VERIFY; nie liczyć jako DONE. Nie powtarzać nieznanej mutacji bez uzgodnienia skutku. Wydanie zachowuje kolejność i oddzielne bramki autoryzacji; brak dostawcy nie jest dowodem gotowości. Pierwsze zadanie: MM-0.2.1-1.1. KPI główny: unikalne zweryfikowane zadania na godzinę obserwowanego czasu; nie same commity. Nie aktywowano harmonogramów ani wydania.
