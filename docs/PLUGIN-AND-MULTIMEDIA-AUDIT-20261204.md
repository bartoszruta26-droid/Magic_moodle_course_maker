# Audyt integracji produkcji kursów i multimediów — 2026-12-04

## Zakres i dowody

Repozytorium: `bartoszruta26-droid/Magic_moodle_course_maker`, gałąź `feature/magic-moodle-course-maker-plugin-20261204`, stan źródłowy [798137d08f1420d127063cd3fd5e3af01cca59ab](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/commit/798137d08f1420d127063cd3fd5e3af01cca59ab), tree `2b586f147409c97e609d337f1804e67e34104c35` (rekurencyjne drzewo kompletne). AutoPilot: odczytana umiejętność github-batch-operator 0.41.2-1. Audyt dotyczy funkcji, nie prywatnej konfiguracji konta. Nie przechowuje tokenów, kluczy, identyfikatorów kont, danych uczestników ani list prywatnych zasobów.

Dowody CI:
- Core: [47372962416](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47372962416), 293 zaliczone testy, smoke test wrapperów; pozostałe trzy workflow walidacji na tym SHA zakończone sukcesem.
- Natywna integracja Moodle: [47372593858](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47372593858), SHA 9a06367718e8e89a97da3c4afb7cdb6985b7363b, 11 testów / 82 asercje, round-trip Book + Resource + Quiz i inspekcja full/compact. Nie jest to dowód odtworzenia obu profili ani działania na produkcji. Zmiana inspektora backupu po tym SHA wymaga ponownego testu natywnego.
- Rdzeń Python deklaruje 0.2.0; local_magicmoodle 0.1.19 / 2026120403 / MATURITY_ALPHA; pakiet prywatnej wtyczki w repozytorium 0.2.0 jest kandydatem, nie potwierdzonym wydaniem w ChatGPT.
- H5P: drzewo zawiera jedynie katalog courses/01-prawda-i-natura/sections/01-wprowadzenie/h5p-01 z pustymi content.h5p i h5p.yaml. Brak adaptera H5P w magic_moodle, scripts, templates i moodle-plugin. Nie należy traktować pustych plików jako aktywności.
- Brak pustych plików w scripts i templates na tej rewizji nie oznacza pełnej implementacji: wrappery delegują do rdzenia, część szablonów to podglądy, nie generatory MBZ.

## Macierz integracji

Status "narzędzie ujawnione" oznacza odczyt interfejsu w sesji audytu, a nie potwierdzenie autoryzacji każdego działania, salda, transferu plików czy wykonania. "Umiejętność odczytana" oznacza instrukcję, nie autonomiczny wykonawca. Pełny wykaz prywatnych wtyczek nie został zwrócony prawidłowo. Zawsze odnów rozpoznanie dla konkretnego zadania, bez instalowania i podłączania kont automatycznie.

| Integracja | Możliwość | Dowód/ograniczenie | Wynik do przechowania |
|---|---|---|---|
| GitHub AutoPilot | Kolejka, checkpoint, warunki zapisu, dobór narzędzi | Odczytane skills course-production-engine, multimedia-production, plugin-composer, plugin-discovery-engine | Plan, zweryfikowane commity i stan |
| GitHub | Wersjonowanie, PR i CI | Odczyt i zapisy potwierdzone; tekstowe API nie jest dowodem transferu binariów | SHA, manifest, wyniki CI |
| Book Parser X — Document Studio | Redakcja źródłowych dokumentów, fragmenty do 12000 znaków, scalanie | Odczytana umiejętność; wymaga rzeczywistych plików i wykonawcy | Markdown, raport recenzji, hash |
| Magic Moodle Course Maker | Import MD, plan, walidacja, REST, MBZ | Repozytorium i testy; prywatny pakiet niepotwierdzony na hoście | Course IR, plan, kopia MBZ |
| Dyslex.ai | Czytelność, korekta, dostępność poznawcza | Umiejętności ujawnione; bez certyfikacji WCAG | Recenzja językowa |
| Superpowers / Codex Dev Workflows | Testy, debugging, QA, recenzja | Umiejętności ujawnione; test wymaga faktycznego wykonania | Wynik testu i dowód |
| Context7 | Dokumentacja bibliotek i Moodle | Narzędzie ujawnione; nie jest medyczną bazą dowodów | Źródła techniczne i wersje |
| Manus | Opracowania badawcze, slajdy, film | Narzędzia ujawnione; zweryfikować kompletność i koszty | Opracowanie i pliki po odbiorze |
| Interactify Beta | Dziewięć typów H5P, symulowane rozmowy | Interfejsy i trzy umiejętności odczytane; eksport H5P/SCORM deklarowany, nie wykonany | Oryginalny .h5p po odbiorze i weryfikacji |
| Mermaid Chart | Render i edycja diagramów Mermaid | Narzędzie ujawnione | .mmd, opcjonalny SVG/PNG |
| Lucid | Diagramy, import Mermaid, eksport PNG | Narzędzia ujawnione | Specyfikacja i zweryfikowany eksport |
| SVG.new | Wektoryzacja, upraszczanie, zmiana kolorów, usuwanie tła | Odczytana umiejętność; wymaga obrazu, może zużywać kredyty | SVG |
| SVG Diagram | Render diagramów z danych | Narzędzie deklaruje bezpłatny render; URL z terminem ważności | SVG po pobraniu |
| Canva | Plansze, infografiki, prezentacje, okładki | Katalog potwierdził installed=true; kredyty i funkcje planu zależne od konta | Eksport + projekt źródłowy |
| RunComfy | Obraz do wideo, Seedance/Kling/Veo/Wan, modele 3D | Interfejsy i skill odczytane; zgodny model, dostępny URL, zgoda na koszt | MP4/WebM/glTF/GLB jeśli zweryfikowane |
| Morphix | Generowanie obrazów, wideo i audio, upscale | Narzędzia ujawnione; płatne; model i format trzeba ustalić | Odebrane pliki i metadane |
| ElevenLabs | TTS, dubbing, Scribe, izolacja, efekty, muzyka, Creative Studio | Odczytana umiejętność; rozliczenie kredytów, identyfikator głosu z aktualnego odczytu | Audio, napisy, transkrypt |
| Replit / Code / Build Web Apps | Programowalne animacje SVG/CSS/Canvas/WebGL i symulatory | Replit narzędzia ujawnione; nie jest potwierdzonym lokalnym wykonawcą dowolnego kodu | Kod, testy, kontrolowany build |
| UX Pilot | Projektowanie interfejsu lekcji i symulatorów | Narzędzia ujawnione, eksport wymaga odrębnej weryfikacji | Projekt i specyfikacja |
| SlideForge | Edytowalne PPTX | Interfejs udostępnia bezpłatny preflight, render rozliczany za slajd | PPTX |
| Documents / PDF / Spreadsheets | Podręczniki i tabele | Umiejętności ujawnione | DOCX/PDF/XLSX po kontroli |
| Jotform | Ankiety i quizy pomocnicze | Narzędzia ujawnione; nie zastępuje natywnego dziennika ocen Moodle | Definicje formularzy, tylko autoryzowane dane |
| Browser / BrowserAct / Browser Use | Weryfikacja rzeczywistej strony i dostępności | Umiejętności ujawnione, interakcja zależy od hosta i autoryzacji | Dowód przeglądu i testu |
| Plugin Creator | Pakiet prywatnej wtyczki | Odrębna bramka wydania; nie jest rendererem | Wersja, pakiet, odczyt kontrolny |
| Piper / ONNX | Lokalna synteza mowy | Docelowy adapter, brak potwierdzonego wykonawcy w tej sesji | WAV/FLAC/MP3 i metadane |

## H5P — kontrakt i granice

Interactify ujawnia: Interactive Book (1–12 rozdziałów, 1–12 akapitów/rozdział), Question Set (1–20 pytań, 2–8 odpowiedzi, flagi correct), Interactive Video (realny URL YouTube dostarczony przez użytkownika, 1–20 interakcji), Accordion, Dialog Cards, Fill in the Blanks, Drag the Words, Single Choice Set, Crossword. Symulacje ról są odtwarzane w czacie i nie mają obecnie eksportu LMS. Generator książki jest tekstowy. Nie udostępnia jawnych wag 0/50/100 na odpowiedź; nie konwertować automatycznie takich quizów do boolowskich flag. Wagi zachować w GIFT/XML i testować faktyczną ocenę. Interaktywne wideo wymaga rzeczywistych znaczników czasu i napisów źródłowych; bez wymyślania URL. Brak osobnego generatora przeciągania na obraz, Virtual Tour 360 i zaawansowanego rozgałęzienia: osobny lokalny adapter z licencjonowanymi bibliotekami, sprawdzeniem wersji i natywnym importem.

## Architektura

Jedno kanoniczne źródło Markdown + zatwierdzony konspekt i standard kursu → recenzja źródeł → plan dodatków → wytwarzanie niezależnych artefaktów → odbiór rzeczywistych bajtów → kontrola semantyczna i techniczna → Course IR → ukryty kurs testowy → natywny backup/restore → odrębnie zatwierdzona publikacja.

Preferować deterministyczne SVG/Canvas/WebGL dla anatomii, biomechaniki, fizjologii, wykresów i symulacji klinicznych. Generatywne filmy są ilustracją, nie dowodem poprawnego badania. Lektor: Piper/ONNX do masowej produkcji po weryfikacji wykonawcy, ElevenLabs do zatwierdzonych nagrań ekspresyjnych. Nie utożsamiać resamplingu z wyższą natywną jakością. Przechowywać Markdown, scenariusze, kod i rejestr w Git; duże binaria w zatwierdzonym magazynie z hashem. Nie publikować prywatnych materiałów przez publiczny URL w celu wymuszenia transferu.

## Profile dydaktyczne (zalecenia, nie nadpisują standardu kursu)

| Artefakt | Podstawowy | Rozszerzony | Premium |
|---|---:|---:|---:|
| Markdown | 1 | 1 | 1 |
| Ilustracje | 3 | 8 | 15 |
| Diagramy | 2 | 5 | 10 |
| Animacje | 1 | 4 | 8 |
| Filmy | 1 | 2 | 4 |
| Pytania | 10 | 20 | 40 |
| H5P | 1 | 3 | 6 |
| Symulatory / modele 3D | 0 | 1 | 3 |
| Audiobook | 1 | 1 | 2 |
| Studia przypadków | 2 | 5 | 10 |

Rozdziały podlegają własnym wymaganiom redakcyjnym (np. długość, tabele, diagramy, studia przypadków, bibliografia, rejestr mediów). Nie stosować uniwersalnej normy wbrew course.md. Cytowania Vancouver tam, gdzie przyjęto ten standard. Materiały medyczne wymagają recenzji klinicznej, teologiczne odpowiedniej recenzji, a dostępność testów z klawiaturą i technologią asystującą. Profile są celami warunkowymi, nie licznikiem wykonania.

| Kurs | Priorytety |
|---|---|
| Neurologia | Odruchy, nerwy, wywiad, algorytmy i filmy badania |
| Pulmonologia | Wentylacja, spirometria, interpretacja krzywych |
| Endokrynologia | Osie hormonalne, sprzężenia zwrotne i diagnostyka |
| MED.10 | Palpacja, mięśnie, biomechanika, bezpieczeństwo |
| Naturopatia | Atlasy, krytyczne porównania dowodów, fiszki |
| Katecheza | Symbolika sakramentów, historia, witraże, interaktywne księgi |
| Uwolnienie | Narracja, studia przypadków, bezpieczna recenzja merytoryczna |

## Kontrakt artefaktów

Proponowana organizacja przy zachowaniu istniejących ścieżek kursu: lesson.md / lesson.yaml / bibliography.yaml; diagrams/, images/, animations/, models-3d/, videos/, audio/, subtitles/, presentations/, h5p/, assessments/ i media-manifest.json. Nie przenosić automatycznie istniejących źródeł; importer tworzy oddzielny katalog wynikowy. Każdy materiał ma stabilny ID, source_sha, powiązanie z tematem, generator i wersję, rozmiar, MIME, SHA-256, licencję, pochodzenie, tekst alternatywny/transkrypcję, wynik kontroli i status recenzji. Przy pliku zewnętrznym zapisać tylko autoryzowaną trwałą referencję bez sekretów. Podgląd, ID zadania lub wygasający URL nie są plikiem.

## Zasady wykonawcze

- Bez fikcyjnych linków, źródeł, wyników, obrazów i pakietów; brak dowodów oznacza VERIFY/BLOCKED.
- Weryfikować format, treść, dostępność, bezpieczeństwo, prawa i koszt przed kolejnym etapem. Nie uruchamiać płatnych zadań na podstawie samej roadmapy.
- Dla H5P/HTML/SVG/SCORM sprawdzać archiwa, ścieżki, bibliotekę i wersję, zasoby, skrypty i zależności; żadnych niezweryfikowanych skryptów w treści Moodle. Import tylko przez oficjalnie dostępne i uprawnione mechanizmy.
- Każda mutacja produkcji, publikacja wtyczki, merge, instalacja dodatku lub zmiana uprawnień ma odrębną bramkę.
- Brak H5P w silniku jest najważniejszą luką funkcjonalną; bezpieczeństwo synchronizacji, tożsamość MBZ i ponowne CI są wymaganymi poprzednikami.
- Niniejszy audyt nie wykonuje generacji, eksportu, instalacji, publikacji ani zmian na produkcji.

Dalsza kolejka: [ROADMAP.md](../ROADMAP.md) i [development-backlog.json](development-backlog.json).
