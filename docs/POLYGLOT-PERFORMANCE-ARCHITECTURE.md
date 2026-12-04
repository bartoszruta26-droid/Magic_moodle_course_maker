# Architektura wielojęzykowa i program pomiarów wydajności

Data: 2026-12-04. Status: plan projektowy, bez deklaracji uzyskanego przyspieszenia. Stan odczytany: [f986aed024a09e39b94e8d5ecac00b4f017ab693](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/commit/f986aed024a09e39b94e8d5ecac00b4f017ab693).

## 1. Stan rzeczywisty i cele

- Rdzeń magic_moodle jest pakietem Python 3.10+; dotychczasowe CI używa Python 3.12. PHP jest natywną warstwą Moodle. Istnieją trzy launchery POSIX (scripts/builders/build_course.c, build_quiz.cpp, build_mbz.c) i mm_exec.h. Wywołują execvp i delegują do Pythona lub PHP. Makefile kompiluje C11 i C++17 z -O2. To nie jest natywny silnik obliczeniowy.
- W kompletnym drzewie nie ma Cargo.toml, kodu Rust ani .asm/.S. Nie ma pomiarów równoważnych implementacji. Nie przypisujemy launcherom przyspieszenia.
- Potencjalne miejsca pomiarów: gift.py (_extract_questions, _parse_answers, parse_gift); backup_inspect.py (odczyt/inspekcja ZIP/TAR/XML); media_inventory.py (strumieniowe SHA-1/SHA-256); draft_pipeline.py (YAML, manifesty, odczyt pełnych artefaktów do hash); course_layout.py; media_transfer.py (512 KiB, fsync, sieć). Są to kandydaci, nie potwierdzone wąskie gardła.
- Celem jest maksymalizacja zweryfikowanych zadań na godzinę i redukcja czasu przetwarzania materiałów przy zachowaniu poprawności, bezpieczeństwa, licencji, merytoryki i kompatybilności. Zmiana języka nie przyspiesza rozumowania modelu, zdalnych kolejek, sieci ani generacji usługodawcy.

## 2. Warstwy i odpowiedzialność

| Warstwa | Główny język | Kandydaci i granice |
|---|---|---|
| Orkiestracja, CLI, integracje, modele i reguły | Python | Zachować publiczny CLI, Course IR, walidację, komunikaty i kompatybilność. |
| Moodle i backup/restore | PHP / natywne API Moodle | Nie zastępować systemu ocen, uprawnień, archiwizacji ani transakcji własnym C++/Rust. |
| Parsowanie i bezpieczne przetwarzanie dużych zbiorów | Rust | GIFT/UTF-8 skaner, manifesty, inspekcja archiwum, deduplikacja, strumieniowe pliki; wersja opcjonalna i porównanie ze wzorcem Python. |
| Intensywne obliczenia, multimedia, geometria | C++ | Operacje na buforach, renderowanie pomocnicze, geometria, resampling, przetwarzanie obrazu; najpierw sprawdzone biblioteki i profilowanie. |
| Wektoryzacja | C++ intrinsics / Rust SIMD | Przenośna ścieżka skalarna; SSE2/AVX2 na x86-64, NEON/Advanced SIMD na AArch64 po detekcji możliwości. |
| Mikrokernel | C++ + assembler (opcjonalnie .S / inline asm) | Tylko mały, zmierzony fragment obliczeniowy, gdy kompilator i intrinsics nie wystarczą. Nie pisać własnej kryptografii, parsera uprawnień ani całego generatora w ASM. |
| Interaktywny H5P/animacje | HTML/CSS/JS/TS | WebGL, Canvas, SVG, WebAssembly tylko gdy potrzebne i kompatybilne z runtime; PHP nadal odpowiada za osadzenie w Moodle. |
| AI, TTS, ASR i multimedia | ONNX Runtime / biblioteki istniejące | Pomiar CPU/GPU/NPU i dostępnych execution providers na docelowym urządzeniu; brak gwarancji akceleracji przez wtyczkę ChatGPT. |

Najpierw optymalizować algorytm i I/O w istniejącym kodzie: strumienie, ograniczone bufory, unikanie zbędnej serializacji, profilowane cache, ponowne wykorzystanie wyników, wywołania całych partii danych. Python hashlib, kompresja i inne biblioteki już mogą korzystać z kodu natywnego; nie przepisywać ich tylko z powodu języka. Zabezpieczyć semantykę polskiego UTF-8, struktur, punktacji i limitów.

## 3. Kontrakt integracyjny

Proponowana organizacja (nie istniejące pliki):
- native/rust/ (workspace, Cargo.lock, opcjonalny moduł Pythona poprzez PyO3/maturin po weryfikacji dokumentacji);
- native/cpp/ (CMake, C++17/20 według zgodności toolchain, testy; pybind11 lub wąskie C ABI);
- native/cpp/simd/ i native/cpp/asm/{x86_64,aarch64}/ (tylko zatwierdzone kernele);
- magic_moodle/native_backend.py (wybór auto/python/rust/cpp; backend nieobsługiwany zwraca jawny błąd w trybie wymuszonym; tryb auto wraca do zweryfikowanej ścieżki Python);
- benchmarks/fixtures/, benchmarks/runner.*, tests/native/, docs/performance/ (syntetyczne dane, wyniki i decyzje).
Preferować pojedynczy backend produkcyjny dla danego kernela; konkurencyjne prototypy nie muszą wszystkie trafić do dystrybucji. Przekazywać duże bufory lub partie przez jawny interfejs, bez kosztownych wywołań FFI dla każdej linii. Zdefiniować ownership, długości, kodowanie, limity, obsługę błędów i wersję ABI. Rust: bez unsafe poza wyodrębnioną sprawdzoną granicą; C++: RAII, kontrola przepełnień i bounds, ASan/UBSan, fuzzing; asm: ABI, rejestry, wyrównanie, ogon bufora, clobbers, runtime dispatch i testy na docelowej architekturze. Brak sprzętu oznacza nieweryfikowalny wariant, nie potwierdzone wsparcie. Nie używać -march=native w uniwersalnych artefaktach. W razie braku kompilatora instalacja nie jest automatyczna.

## 4. Benchmark porównawczy

| Obciążenie | Dane testowe | Metryki |
|---|---|---|
| GIFT/Markdown/YAML | Polskie teksty, znaki specjalne, błędna składnia, banki 100/1 000/10 000 pytań; produkcyjne limity osobno | Pytania/s, MB/s, p50/p95, RSS, dokładność, błędy |
| Manifesty i skan plików | Syntetyczne katalogi 100/1 000/10 000 plików; zduplikowane pliki, ograniczenia i symlinki | Pliki/s, czas I/O, RSS, poprawność |
| Archiwa H5P/MBZ | Bezpieczne syntetyczne ZIP/TAR, przypadki negatywne i rzeczywiste dozwolone rozmiary | MB/s, p95, limity, brak ekstrakcji poza katalog |
| Multimedia | Bufory 1/16/256 MiB lub jawnie dopuszczalne rozmiary, obrazy, próbki audio | Czas kernela i całości, RSS, deterministyczność/tolerancja numeryczna |
| Pełny pipeline | Ten sam moduł kursu i zestaw artefaktów, identyczne wejście, konfiguracja i zakres | Czas całkowity, zasoby, wynik walidacji i hashe |
| AutoPilot | Porównywalne zadania, zakresy, gałęzie i bramki | Zweryfikowane zadania/h, commity/h pomocniczo, wywołania, koszt, CI, odsetek regresji |

Przed pomiarem zapisać hipotezę i próg, SHA, wersje kompilatorów/bibliotek, architekturę, dostępne instrukcje, limity CPU/RAM, liczbę wątków, rozmiar danych, tryb cache i konfigurację. Rozdzielić cold/warm oraz build/runtime. Porównać Python bazowy, Python zoptymalizowany (biblioteki natywne), Rust release, C++ release (-O2/-O3), C++ intrinsics oraz C++/ASM tylko na tym samym kwalifikującym się kernelu. Minimum 3 rozgrzewki, 10 pomiarów parowanych dla mediany; do wiarygodniejszego p95 co najmniej 30 pomiarów, inaczej wyraźnie oznaczyć estymację o małej próbie. Raportować medianę, p95, peak RSS, build time, rozmiar artefaktu i dokładność wyników. Nie porównywać różnych danych albo poziomów walidacji; nie uznawać wahań współdzielonego CI za sukces. Osobno zmierzyć FFI/koszt uruchomienia procesu i punkt opłacalności wielkości partii.

Proponowane progi kwalifikacji, zatwierdzone dopiero przed eksperymentem:
- Wszystkie wymagane testy różnicowe, negatywne, regresyjne i natywne przechodzą; żadnej utraty semantyki, pominiętych danych ani obniżenia bezpieczeństwa. Hash identyczny tam, gdzie wynik ma być deterministyczny; tolerancje numeryczne ustalone przed pomiarem.
- Nowy natywny backend: co najmniej 1,20× przyspieszenia mediany reprezentatywnego pełnego obciążenia albo co najmniej 25% mniejsze peak RSS przy braku istotnej regresji czasu (proponowany limit 5%). p95 nie pogarsza się o więcej niż 5%; nie pogarszać małych typowych przypadków poza jawnie wyznaczonym progiem dispatch. Jeśli nie — pozostaje Python.
- ASM: porównać z najlepszym kompilatorem i intrinsics, minimum 1,15× na kernelu oraz co najmniej 5% redukcji czasu pełnego reprezentatywnego obciążenia, przy zgodności ABI i testach obu ścieżek. W przeciwnym razie zachować intrinsics/skalar. Nie wymuszać implementacji, gdy profil nie wskazuje takiego kernela.
- Każde GO/NO-GO ma dowód; wynik NO-GO jest wartościowym zakończeniem eksperymentu, nie fałszywą deklaracją funkcji.
- Amdahl: jeśli udział kwalifikującej się części w czasie całości wynosi p, jej przyspieszenie s daje górny model 1/(1-p+p/s) przy braku dodatkowego narzutu. Np. p=0,20 i s=10 daje tylko ok. 1,22×. To przykład teoretyczny, nie benchmark projektu.

## 5. Kompilacja, przenośność i CI

Najpierw testy referencyjne na Python 3.10/3.12, Rust stable z przypiętym toolchain, GCC/Clang, sanitizers; w razie dostępności testy realne Linux x86_64 i AArch64 (Raspberry Pi), później Windows/macOS/Android w zakresie faktycznych wykonawców. Cross-compile nie zastępuje testu wykonania. Budować natywny fallback bez AVX2/NEON założonych z góry; dostarczać koła/biblioteki zgodne z ABI, identyfikować źródło, zależności, licencje i hash. Cargo/CMake cache i kompilacja przyrostowa z kluczem toolchain + lockfile + platforma; opcjonalne LTO/PGO po pomiarze. CI szybkich testów dla dotkniętych modułów to wczesny sygnał, a nie zwolnienie z pełnego wymaganego CI. Rozdzielić koszt build od czasu wykonania. Nie uruchamiać generowania treści AI w GitHub Actions bez autoryzowanego wykonawcy. Nie zamieniać zdalnych limitów, kosztów i uprawnień w obietnicę większej liczby zadań.

## 6. Wykonanie

Etapy 0.2.2 (pomiar i przepustowość), 0.2.3 (Rust), 0.2.4 (C++/SIMD/ASM) zasilają pozostałe wersje. H5P i redakcja nie muszą czekać na opcjonalny eksperyment ASM, gdy mają bezpieczny backend Python i spełnione rzeczywiste zależności. Wersje są kamieniami milowymi rdzenia, nie zmianami numeru dodatku Moodle czy wydaniem wtyczki. Nie wprowadzać nowego backendu domyślnie bez dowodów. Harmonogram: [EXECUTION-SCHEDULE.md](EXECUTION-SCHEDULE.md).
