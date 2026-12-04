# Harmonogram rozwoju i podaż zadań — AutoPilot

Data: 2026-12-04. Tryb: plan, nie aktywacja automatyzacji. Kontynuacja na istniejącej gałęzi zadaniowej; bez zmiany harmonogramów, checkpointów, uprawnień i publikacji. Źródło: ROADMAP.md i docs/development-backlog.json; ten dokument nie jest osobną kolejką.

## Cele i pięć przebiegów wersji

| Przebieg | Wersje | Tematy | Zadania | Commity (maks. planistyczne) |
|---|---|---|---:|---:|
| I | 0.2.1 → 0.2.2 → 0.2.3 | Stabilizacja, pomiary, Rust | 27 | 81 |
| II | 0.2.4 → 0.3.0 → 0.4.0 | C++/SIMD/ASM, redakcja, H5P | 27 | 81 |
| III | 0.5.0 → 0.6.0 → 0.7.0 | H5P Moodle, obieg mediów, grafika | 27 | 81 |
| IV | 0.8.0 → 0.9.0 → 0.10.0 | Animacje, audio/wideo, dokumenty | 27 | 81 |
| V | 0.11.0 → 0.12.0 → 1.0.0 | Synchronizacja, GUI, odbiór | 27 | 81 |
| Razem | 15 wersji | 45 prac | 135 | 405 |

Zachować poprzednią numerację 12 wersji i 108 identyfikatorów. Każda wersja obejmuje trzy prace po trzy zadania. Przyjęty profil AutoPilot: do 3 merytorycznych commitów na zadanie, maks. 180 s budżetu na commit, VERBOSE 4 / DEBUG 4. To granice, nie obowiązek wypełnienia czasu/commitów ani gwarancja wydajności. Przy pełnym wykorzystaniu limitu 81 × 180 s to 243 min samego budżetu commitów; nie jest to czas rzeczywistej sesji, CI ani obietnica ukończenia przebiegu.

## Model jednostki czasu i adaptacja

| Okno jawnie zlecone przez użytkownika | Budżet organizacyjny (propozycja) | Działanie |
|---|---|---|
| 6 min | 360 s | Krótkie zadanie, praca nad kodem lub odzyskanie VERIFY; wybór według pomiarów. |
| 15 min | 900 s | Kilka małych niezależnych zadań, jeśli przechodzą bramki. |
| 30 min | 1800 s | Kolejne zadania jednej lub kilku prac z bieżącym zapisem. |
| 60 min | 3600 s | Proponowana jednostka porównania wydajności i planowania podaży; nie oznacza aktywnego harmonogramu godzinowego. |

Nie wymuszać upływu okna ani zapełniania liczby commitów. Deadline ustalony z rzeczywistego zegara i jawnego polecenia obowiązuje całą sesję, nie jest resetowany przy ponowieniu. Przed mutacją zachować rezerwę na odczyt kontrolny (propozycja: 10% pozostałego budżetu, minimum 30 s, jeżeli pozwala na to rzeczywista sesja). Jeśli host nie udostępnia obserwacji czasu, nie deklarować dokładnego deadline ani liczby minut pracy. Nie rozpoczynać operacji, której wynik nie będzie możliwy do bezpiecznego uzgodnienia w dostępnym zakresie. CI, transkodowanie i zadania zewnętrzne mogą być dłuższe; odnotować VERIFY z rzeczywistym ID i nie liczyć jako DONE. Nie obiecywać pracy po zamknięciu sesji.

## Podaż prac i usuwanie sztucznej serializacji

- Jeden kanoniczny backlog i istniejący autoryzowany checkpoint. Uzgodnić ACTIVE/VERIFY przed wyborem nowej pracy. Zachować ID i dowody.
- Uzupełniać pulę z trzech kolejnych kamieni milowych: ranking krytyczności, gotowości, odblokowań, wpływu i nakładu. Konkretne zależności DAG zamiast globalnego łańcucha 135 pozycji. Pierwszeństwo 0.2.1-1.1 oraz naprawy istniejących błędów; po uruchomieniu weryfikacji dozwolona niezależna praca z tej samej wersji lub kolejnych planowanych, gdy zakres i dowody pozwalają.
- Odrębne bramki wydania i wykonania. Rozwój niezależnych funkcji nie musi czekać na dostawcę płatnego, nieweryfikowalne urządzenie lub opcjonalny ASM; oznaczyć brak i nie omijać wymaganych kryteriów. Wydania nadal w planowanej kolejności, z kompletem wymaganych bramek i decyzji.
- Grupować niezależne odczyty źródeł po pełnym SHA, deduplikować, ograniczać kontekst do potrzebnych fragmentów. HEAD/CI/PR/uprawnienia odświeżać. Dobierać najmniejszy wystarczający test szybki, nie pomijać wymaganych pełnych testów.
- Domyślnie jeden wykonawca zapisów na ref; jeżeli są rzeczywiście dostępni niezależni autoryzowani wykonawcy, osobne gałęzie, wyłączne claims, koordynator i weryfikacja. Bez dowodu izolacji — sekwencyjnie. Nie mnożyć sesji w celu obchodzenia limitów.
- Budować przewidywalne artefakty lokalnie lub w autoryzowanym CI, reużywać cache według źródeł, toolchain i konfiguracji. Nie kompilować całego Rust/C++ dla każdej drobnej zmiany dokumentacji. Nie powtarzać płatnych zleceń po nieznanym skutku.
- Jeśli zadanie blokuje CI, koszt, prywatność lub brak narzędzia, zachować dokładny powód i wybrać inne gotowe zadanie. Bez obejścia wymaganego potwierdzenia. Maksymalnie trzy autoryzowane próby, z uzgodnieniem skutku przed replay.

## Mierniki rzeczywistej przepustowości

KPI główny: verified_tasks_per_hour = 3600 × liczba nowych unikalnych DONE / obserwowany czas ścienny w sekundach. Osobno: commity potwierdzone, zadania VERIFY, czas na CI, oczekiwanie zewnętrzne, koszt, liczba wywołań narzędzi, regresje, liczba artefaktów zaakceptowanych. Dla czasu zero/nieznanego nie obliczać wskaźnika. Nie liczyć jednego zadania za każdy commit. Porównywać podobny zakres, trudność i bramki. Dla pierwszych trzech porównywalnych okien zebrać baseline, następnie proponować dostosowanie liczby READY w oparciu o medianę, p95 i odsetek blokad. Cel zwiększania podaży oznacza utrzymywanie wystarczającej liczby niezależnych READY, a nie narzucenie liczby zakończonych zadań. Nie deklarować pomiaru, którego nie wykonano.

## Bramki

Przyjęcie planu nie nadaje zgody na merge, publikację wtyczki, instalację, zmiany na Moodle, płatną generację ani aktywację harmonogramu. Przed każdym wydaniem: bieżący HEAD i diff, komplet dowodów wymaganych testów, właściwa wersja wszystkich komponentów, licencje, bezpieczeństwo, osobna autoryzacja i odczyt kontrolny. Każda nowa wersja ma jawny zakres i kryteria, a nie automatyczny numer po commicie. Wyniki porównania języków mogą zakończyć się NO-GO i pozostawieniem istniejącego kodu.
