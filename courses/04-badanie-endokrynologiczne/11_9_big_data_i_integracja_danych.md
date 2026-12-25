# 11.9. Big Data i integracja danych w endokrynologii

> Materiał dydaktyczny do niezależnej recenzji klinicznej, informatycznej i prawnej. Wszystkie dane w tabelach są wymyślone. Nie należy pobierać dokumentacji rzeczywistych pacjentów ani używać tych ćwiczeń do podejmowania decyzji diagnostycznych, terapeutycznych lub finansowania świadczeń.

## 11.9.1. Cele, wyposażenie i plan zajęć

Po zajęciach uczestnik potrafi zaplanować mały rejestr badawczy z jednoznacznym pytaniem, powiązać wyniki laboratoryjne z raportem obrazowym i dokumentacją genetyczną, zidentyfikować błędne jednostki, duplikaty i różnice czasu pomiaru oraz przedstawić ograniczenia wynikające z braków danych i selekcji populacji.

Przygotować arkusz kalkulacyjny offline z poniższymi sztucznymi danymi, słownik zmiennych, dostęp do publicznej dokumentacji standardów i papierową kartę audytu. Czas: 120 minut. Nie łączyć ćwiczenia z produkcyjnym systemem medycznym. Nie wysyłać dokumentacji zdrowotnej do usług zewnętrznych, w tym do czatów.

## 11.9.2. Od dużego zbioru do odpowiedzi na pytanie kliniczne

Duża liczba rekordów nie jest równoznaczna z wysoką jakością danych. W endokrynologii jeden pacjent może mieć wiele wyników w tym samym dniu (np. test dynamiczny), odmienne metody laboratoryjne i kilka wizyt w różnych miejscach. Należy odróżnić liczbę wyników od liczby ludzi i liczbę wizyt od czasu obserwacji.

RWD (real-world data) obejmują informacje powstające przy zwykłym świadczeniu opieki, np. wyniki z dokumentacji, rejestry chorób, rozliczenia lub urządzenia cyfrowe. RWE (real-world evidence) jest dowodem uzyskanym poprzez metodologicznie właściwą analizę takich danych, a nie dowolnym plikiem wyników [1]. EMA zwraca uwagę na przydatność, jakość, plan badania i dobór populacji rejestru [2]. Dane z urządzeń konsumenckich nie stają się automatycznie pomiarami klinicznymi.

W przykładowym rejestrze kontroli czynności tarczycy pytanie może brzmieć: „Ile spośród kwalifikujących się fikcyjnych pacjentów miało udokumentowany wynik badania kontrolnego w ustalonym okresie?”. Nie jest to pytanie o skuteczność leczenia. Przed analizą ustalić kryteria kwalifikacji, datę indeksową, definicję zdarzenia, mianownik, koniec obserwacji i sposób postępowania z brakami.

## 11.9.3. Pracownia I: projekt słownika danych (25 min)

| Pole dydaktyczne | Definicja i kontrola |
|---|---|
| subject_id | Sztuczny identyfikator osoby; nie jest numerem PESEL |
| observation_id | Identyfikator wyniku wraz z systemem źródłowym |
| code | Kod rodzaju badania, w produkcji mapowany i zweryfikowany z terminologią, np. LOINC |
| specimen | Materiał, np. surowica, osocze, próbka moczu; nie łączyć różnych materiałów bez uzasadnienia |
| collection_time | Czas pobrania lub okres pomiaru ze strefą czasową, nie data wydruku |
| issued_time | Czas udostępnienia wersji wyniku |
| value, unit | Liczba oraz jej jednoznaczna jednostka; zachować oryginał |
| status | Wstępny, ostateczny, poprawiony lub błędnie wprowadzony |
| method, reference_interval | Metoda badania i właściwe dla niej, populacji oraz materiału granice |
| report_reference | Odnośnik do raportu, nie bezkrytyczne kopiowanie opisu |
| version, provenance | Źródło, wersja, czas i pochodzenie zmian |
| absent_reason | Przyczyna braku wartości; brak nie jest zerem |

Uczestnik wybiera pola konieczne dla pytania badawczego oraz uzasadnia odrzucenie zbędnych zmiennych. Przykładowo dla oceny kompletności wizyt kontrolnych numer telefonu nie jest potrzebny. Dla badań rzadkich chorób również małe komórki tabel i unikatowe konfiguracje danych mogą zwiększać ryzyko identyfikacji.

## 11.9.4. Pracownia II: walidacja i deduplikacja danych (35 min)

Wszystkie wartości są syntetyczne; nie są normami klinicznymi. Wartości po przeliczeniu służą wyłącznie ćwiczeniu informatycznemu. Przyjmujemy, że w tym przykładzie system A używa mIU/L dla TSH, a system B µIU/mL dla tego samego rodzaju badania i materiału.

| Wiersz | Osoba | Identyfikator źródłowy | Badanie | Pobranie | Wartość | Jednostka | Status |
|---|---|---|---|---|---|---|---|
| 1 | SYN01 | A-001 | TSH | dzień 1 08:00 | 2,4 | mIU/L | final |
| 2 | SYN01 | A-001 | TSH | dzień 1 08:00 | 2,4 | mIU/L | final |
| 3 | SYN02 | B-002 | TSH | dzień 2 07:40 | 3,2 | µIU/mL | final |
| 4 | SYN03 | A-003 | TSH | dzień 2 08:15 | brak | mIU/L | final |
| 5 | SYN04 | A-004 | TSH | dzień 3 08:20 | 2,0 | mIU/L | preliminary |
| 6 | SYN04 | A-004 | TSH | dzień 3 08:20 | 2,2 | mIU/L | corrected |
| 7 | SYN05 | B-005 | TSH | dzień 3 08:00 | 2,9 | brak | final |
| 8 | SYN06 | A-006 | kortyzol | dzień 3 08:00 | 300 | nmol/L | final |
| 9 | SYN06 | A-007 | kortyzol | dzień 3 08:30 | 450 | nmol/L | final |

Zadanie:

1. Ustalić klucz tożsamości zdarzenia: system i identyfikator źródłowy, z weryfikacją osoby, rodzaju badania i czasu pobrania. Nie deduplikować tylko według osoby i dnia.
2. Usunąć drugi identyczny import A-001 z widoku analitycznego, zachowując ślad importu. Nie usuwać pierwotnych danych.
3. Dla A-004 wybrać potwierdzoną wersję poprawioną, pozostawić historię wersji i nie uśredniać 2,0 z 2,2.
4. Rozpoznać brak wartości A-003 i brak jednostki B-005. Wstrzymać wykorzystanie tych wyników w obliczeniach; sprawdzić źródło.
5. Zachować A-006 i A-007 jako odrębne zdarzenia. Różnica 30 minut może wynikać z próby dynamicznej, ale brak kontekstu nie pozwala jej rozpoznać. Nie interpretować tej pary klinicznie.

### Obliczenia i odpowiedzi

- 9 wierszy wejściowych; po usunięciu jednego powtórnego importu i wybraniu jednej aktualnej wersji A-004 pozostaje 7 odrębnych obserwacji.
- Odsetek nadmiarowych wierszy: 2/9 × 100% = 22,22%. Tylko jeden z tych dwóch wierszy jest identycznym duplikatem; drugi to zastąpiona wersja.
- Liczba obserwacji TSH w aktualnym widoku wynosi 5, z czego 3 posiadają zarazem liczbę i jednostkę. Kompletność wartości i jednostki: 3/5 = 60%. Nie jest to kompletność całego rejestru ani odsetek pacjentów leczonych skutecznie.
- 1 µIU/mL odpowiada liczbowo 1 mIU/L: zarówno licznik, jak i mianownik różnią się tysiąckrotnie. Wynik 3,2 µIU/mL = 3,2 mIU/L. Przeliczenie nie gwarantuje porównywalności metod.
- Średnia arytmetyczna trzech poprawnie opisanych wartości TSH z ćwiczenia: (2,4 + 3,2 + 2,2)/3 = 2,6 mIU/L. Jest to opis sztucznej tabeli, nie średnia reprezentatywnej populacji ani cel leczenia.

## 11.9.5. Pracownia III: interoperacyjność (25 min)

FHIR R4 opisuje zasoby reprezentujące informacje medyczne [3]. W ćwiczeniu wynik laboratoryjny mapowany jest do Observation: kod badania, status, identyfikator, czas istotny klinicznie, wartość i jednostka. Raport obrazowy lub laboratoryjny może być powiązany przez DiagnosticReport. Nie utożsamiać daty udostępnienia raportu z datą badania. Dla obrazów zachować odsyłacz i metadane badania; dla danych genetycznych zachować m.in. wersję genomu referencyjnego, identyfikację wariantu, metodę i źródło interpretacji. Nie wnioskować o patogenności z samego wystąpienia wariantu.

UCUM umożliwia jednoznaczne kodowanie jednostek [4]. Kod rodzaju badania (np. LOINC) i kod jednostki to dwa odrębne elementy. Przed wdrożeniem uzgodnić wersję FHIR, profile krajowe, słownik kodów, jednostki i reguły walidacji. Przykładowe mapowanie poniżej nie jest pełną instancją FHIR ani dowodem interoperacyjności produkcyjnej.

| Pole wejściowe | Pole docelowe |
|---|---|
| Identyfikator zdarzenia | Observation.identifier |
| Kategoria i kod badania | Observation.code |
| Czas pobrania/pomiaru | Observation.effective[x] po potwierdzeniu znaczenia |
| Data wydania | Observation.issued |
| Wynik liczbowy | Observation.valueQuantity.value |
| Jednostka i jej kod | Observation.valueQuantity.unit, system, code |
| Przyczyna braku wyniku | Observation.dataAbsentReason, jeśli właściwa |
| Powiązanie z raportem | DiagnosticReport.result |

```mermaid
flowchart TD
 A[Laboratorium] --> D[Warstwa importu ze śladem pochodzenia]
 B[Raport obrazowy] --> D
 C[Raport genetyczny] --> D
 D --> E[Walidacja tożsamości, czasu, jednostek i wersji]
 E --> F{Czy rekord spełnia kryteria?}
 F -->|Tak| G[Zatwierdzony widok analityczny]
 F -->|Nie| H[Kolejka wyjaśnień, bez zgadywania]
 G --> I[Analiza zbiorcza z kontrolą prywatności]
```

Opis alternatywny: trzy źródła trafiają do warstwy importu, następnie rekordy przechodzą kontrolę. Niepewne dane są odseparowane od widoku zatwierdzonego. Żaden etap nie stawia rozpoznania klinicznego.

## 11.9.6. Pracownia IV: epidemiologia cyfrowa i jakość dowodów (35 min)

W sztucznym rejestrze 120 osób spełnia kryteria obserwacji: 96 ma zarejestrowaną kontrolę, 24 nie ma informacji. Ośrodek A: 48/60, ośrodek B: 48/60. Wynik 80% oznacza udokumentowanie kontroli, a nie 80% osób z prawidłowym wynikiem. Brak danych może oznaczać badanie poza ośrodkiem, wyjazd, brak dostępu albo brak importu. Nie przypisywać jednej przyczyny bez dowodu.

W innej fikcyjnej obserwacji grupy korzystające z różnych metod leczenia mają różny wiek i nasilenie choroby. Proste porównanie wyników może być obciążone konfuzją ze wskazania, różnym czasem obserwacji lub selekcją pacjentów. Uczestnik wskazuje potrzebę protokołu, ustalonej definicji punktu końcowego, kontroli czynników zakłócających i analiz wrażliwości. Nie zaleca leczenia na podstawie tej demonstracji.

### Sześć sytuacji do omówienia

| Przypadek | Odpowiedź modelowa |
|---|---|
| Dwa laboratoria stosują różne metody TSH | Zachować metody i zakresy; nie scalać automatycznie tylko na podstawie jednostki. |
| Próbki kortyzolu mają ten sam dzień, lecz różną godzinę | Zachować odrębne pomiary i wyjaśnić kontekst. |
| Import starej wersji nadpisuje poprawiony wynik | Wstrzymać aktualizację; sprawdzić wersje i źródło. |
| Brak danych z jednej placówki | Opisać niekompletność; nie wpisywać zera. |
| Użytkownik próbuje eksportować listę pacjentów z identyfikatorami | Wstrzymać eksport; ocenić cel, podstawę prawną, uprawnienia i minimalizację. |
| Rzadki wariant w małej grupie pozwala rozpoznać osobę | Ograniczyć udostępnianie i skonsultować ryzyko identyfikacji; nie publikować tabeli bez oceny. |

## 11.9.7. Prywatność i kontrola odbioru

RODO, w szczególności art. 5, 6, 9, 32 i 35, wymaga oceny celu i podstaw przetwarzania, szczególnej ochrony danych zdrowotnych, właściwych środków bezpieczeństwa i w uzasadnionych przypadkach oceny skutków [5]. Sama pseudonimizacja nie jest anonymizacją. Rozdzielać uprawnienia do importu, korekty, analizy i publikacji. Przechowywać ślad dostępu i zmian zgodnie z ustalonymi zasadami; określić retencję, szyfrowanie, kopie bezpieczeństwa oraz obsługę incydentów. Nie przechowywać danych pacjentów w publicznym repozytorium. Projekt produkcyjny wymaga osobnego audytu i decyzji administratora danych.

Karta odbioru: poprawny słownik (3 pkt), deduplikacja i wersjonowanie (4), obliczenia (4), mapowanie (3), uzasadnienie ograniczeń analizy (3), bezpieczeństwo (3). Razem 20 pkt. Błąd krytyczny: publikacja danych rzeczywistych, automatyczna diagnoza, zmiana terapii, nieuzasadnione łączenie wyników lub traktowanie braku jako zera. W razie błędu powtórzyć ćwiczenie.

## Bibliografia (Vancouver)

1. Food and Drug Administration. Real-World Evidence. https://www.fda.gov/science-research/science-and-research-special-topics/real-world-evidence
2. European Medicines Agency. Guideline on registry-based studies. EMA/426390/2021. https://www.ema.europa.eu/en/scientific-guidelines/guideline-registry-based-studies
3. HL7 International. FHIR R4, Observation. v4.0.1. https://hl7.org/fhir/R4/observation.html
4. UCUM. Unified Code for Units of Measure. Specification. https://ucum.org/ucum
5. Parlament Europejski i Rada. Rozporządzenie (UE) 2016/679. https://eur-lex.europa.eu/eli/reg/2016/679

Źródła sprawdzono 25.12.2026. Materiał nie był walidowany z systemem klinicznym. Recenzja kliniczna, informatyczna, prawna i test importu Moodle pozostają otwarte.
