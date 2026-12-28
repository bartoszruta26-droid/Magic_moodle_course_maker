# 2.1. Znaczenie wywiadu lekarskiego

[Program](../../course.md) · [Praktyka](praktyka.md) · [Prowadzący](prowadzacy.md) · [Multimedia](media.md)

> Projekt do niezależnej recenzji klinicznej i dydaktycznej; wyłącznie fikcyjne przypadki. Nie jest protokołem diagnozowania ani zastępstwem konsultacji medycznej.

## Rola anamnezy

Wywiad służy zgromadzeniu informacji o tym, czego doświadcza pacjent, w jakim kontekście i od kiedy. Jest niezbędny do rozumowania klinicznego, ale nie jest samodzielnym potwierdzeniem rozpoznania. Rozpoznanie wymaga integracji danych, odpowiednio dobranych badań oraz oceny przez osobę mającą stosowne kwalifikacje. W [AHRQ Toolkit for Engaging Patients To Improve Diagnostic Safety][1] podkreślono wartość pozwolenia pacjentowi na przedstawienie historii własnymi słowami, a dopiero później pogłębienia jej pytaniami. Nie ma obowiązku stosowania mechanicznego limitu wypowiedzi; pilne zagrożenie wymaga priorytetowej reakcji.

W [NICE CG138, 1.1][2] zwrócono uwagę na indywidualne okoliczności i obawy pacjenta. To źródło brytyjskie dotyczące doświadczenia opieki, nie polska norma kompetencyjna. Wywiad dobrej jakości zachowuje kolejność zdarzeń, odróżnia wypowiedź od informacji zweryfikowanej w dokumentacji, nie pomija tego, co ważne dla osoby, a w razie sprzeczności zaznacza niepewność.

| Pole | Funkcja | Typowy błąd |
|---|---|---|
| Powód zgłoszenia | Problem i oczekiwanie osoby | Zastępowanie wypowiedzi rozpoznaniem |
| Oś czasu | Kolejność zdarzeń | Utożsamianie daty zgłoszenia z początkiem |
| Kontekst | Wpływ na funkcjonowanie | Wnioskowanie o przyczynie z jednego zdarzenia |
| Braki i dalsze pytania | Zachowanie niepewności | Wypełnianie luk domysłem |

~~~mermaid
flowchart TD
 A[Historia osoby] --> B[Porzadkowanie informacji]
 B --> C[Potwierdzenie rozumienia]
 C --> D[Braki i sprzecznosci]
 D --> E[Przekazanie do kompetentnej oceny]
~~~

Opis alternatywny: historia pacjenta, uporządkowanie, sprawdzenie rozumienia, opis braków i przekazanie do właściwej oceny. Nie jest to algorytm rozpoznania.

## Wywiad jako część przebiegu diagnostycznego

AHRQ w przewodniku *Calibrate Dx* [3] proponuje ocenę procesu diagnostycznego z uwzględnieniem informacji dostępnych w danym momencie i późniejszego rozwoju sytuacji. Odróżnia pytania o proces (np. wywiad, dostępność informacji, dalszy kontakt) od pytań o wyniki. Późniejsze ustalenie rozpoznania nie oznacza automatycznie, że można je było ustalić podczas pierwszego spotkania; równocześnie poprawny wynik końcowy sam w sobie nie dowodzi rzetelnego zebrania historii. W dydaktyce taki model pomaga uniknąć oceny z perspektywy wiedzy uzyskanej później. Nie przeprowadzamy rzeczywistych audytów medycznych ani oceny pracy konkretnych klinicystów.

| Pole | Pierwsza notatka | Następna notatka |
|---|---|---|
| Dostępne informacje | Relacja i jej źródło w chwili pierwszego kontaktu | Nowe źródło lub udokumentowane ustalenia |
| Pytanie otwarte | Co pozostało niejasne? | Czy odpowiedź została już potwierdzona? |
| Odpowiedzialność | Komu przekazano pytanie? | Czy ustalono dalszy kontakt? |

W modelu nie zastępujemy pierwszej wersji późniejszym zapisem, lecz zachowujemy ślad zmiany. Dzięki temu osoba dokonująca przeglądu może odtworzyć stan wiedzy w obu chwilach. [Stacja D–E](praktyka.md#stacja-d-pierwsza-i-następna-notatka) służy ćwiczeniu tej różnicy, bez samodzielnego rozpoznawania przyczyn dolegliwości.

## Plan rozmowy a informacja, która nie została jeszcze wyjaśniona

Narzędzia AHRQ wspierające komunikowanie potrzeb pacjentów obejmują przygotowanie przed wizytą listy własnych pytań i ważnych tematów [4]. Plan wizyty powinien jednak pozostawiać miejsce na nowe wątpliwości; nie jest zamkniętym katalogiem objawów ani sposobem na wymuszenie określonej odpowiedzi. Przy wielu zgłaszanych sprawach zachowujemy rozróżnienie między tematem ważnym dla osoby, ustaleniem wymagającym profesjonalnej oceny i organizacyjnym pytaniem pozostającym otwartym. Nagłe ciężkie zagrożenie wymaga pilnej pomocy, niezależnie od wcześniej przyjętego planu.

W fikcyjnej karcie zapisujemy temat, własne słowa osoby, uzgodniony dalszy krok i stan odpowiedzi. Odróżniamy zaznaczenie tematu od jego faktycznego omówienia, a omówienie od rozstrzygnięcia klinicznego. Nie oceniamy zdrowia ani przekonań uczestników. [Stacja F–G](praktyka.md#stacja-f-lista-pytań-i-jej-granice) ćwiczy zachowanie tematów bez automatycznych wniosków.

## Wywiad z udziałem tłumacza a samodzielna wypowiedź osoby

NHS England w dokumencie z 2025 r. dotyczącym poprawy dostępności tłumaczeń w ochronie zdrowia [5] opisuje ryzyka wynikające z zastępowania profesjonalnego tłumacza osobą bliską lub automatycznym narzędziem. Dotyczą one m.in. kompletności przekazu oraz możliwości przedstawienia wrażliwych informacji w warunkach poufności. W wywiadzie należy odróżniać wypowiedź własną osoby, jej przekład i odrębną relację osoby towarzyszącej. Sama obecność bliskiego nie oznacza uprawnienia do udostępniania mu informacji ani zdolności do profesjonalnego tłumaczenia. Właściwe wsparcie powinno odpowiadać potrzebom komunikacyjnym i preferencjom, z zachowaniem obowiązujących norm lokalnych.

W [stacji H–I](praktyka.md#stacja-h-trzy-głosy-w-jednym-zapisie) ćwiczymy odnotowanie języka i źródła, a także tego, czy udało się potwierdzić znaczenie przekazanej informacji. Wywiad nie jest wiarygodniejszy tylko dlatego, że brzmi płynnie. Nie tłumaczymy realnych dokumentów klinicznych aplikacją, nie utrwalamy wypowiedzi uczestników i nie ujawniamy prywatnych danych.

## Sprawdzenie zrozumienia a sprawdzenie relacji

AHRQ w trzecim wydaniu *Health Literacy Universal Precautions Toolkit*, narzędzie 5 [6], opisuje teach-back jako sprawdzenie, czy informacja została przekazana w zrozumiały sposób. W wywiadzie rozróżniamy dwa kierunki: podsumowanie przez prowadzącego tego, co usłyszał od osoby, oraz wypowiedź osoby własnymi słowami o otrzymanej informacji. Pierwsze pomaga wykryć błędne odczytanie historii; drugie pozwala ujawnić rozbieżności w rozumieniu komunikatu. Nie są to testy inteligencji, pamięci ani zgody na leczenie. Jeżeli odpowiedź wskazuje nieporozumienie, zmienia się wyjaśnienie i ponownie pyta o jego rozumienie, zamiast wymagać mechanicznego powtórzenia.

W [stacjach J–K](praktyka.md#stacja-j-dwa-kierunki-weryfikacji) używamy wyłącznie fikcyjnych ustaleń organizacyjnych, bez przepisywania zaleceń klinicznych. Zapis zachowuje treść wyjaśnienia, odpowiedź osoby, ewentualne nieporozumienie oraz zakres pozostający do wyjaśnienia. Brak możliwości uzyskania odpowiedzi nie oznacza odmowy współpracy. W realnym nagłym zagrożeniu nie opóźnia się pomocy w celu przeprowadzenia takiej kontroli.

## Wywiad jako początek kolejnego kontaktu

AHRQ w opracowaniu o bezpieczeństwie diagnostycznym, sekcja 3.8.3 [7], opisuje domknięcie obiegu informacji jako przejście od wysłania wyniku przez jego odbiór i potwierdzenie do adekwatnej reakcji, z uwzględnieniem zrozumiałej komunikacji z pacjentem. W narzędziu 6 podręcznika *Health Literacy Universal Precautions Toolkit*, wyd. 3 [8], zwraca uwagę na określenie odpowiedzialności za dalszy kontakt, jego cel i bezpieczny sposób przekazania informacji. W wywiadzie ustalenie, że wcześniejsze badanie wykonano, nie wystarcza do potwierdzenia, że wynik odczytano, omówiono lub że uzgodniono następne kroki. Są to osobne etapy dokumentacji, nie synonimy. Nie przenosimy amerykańskich reguł organizacyjnych bezpośrednio na obowiązki w Polsce.

W modelu zajęć osoba opisuje wcześniejszy kontakt oraz informuje, że nadal oczekuje wyjaśnienia. Uczestnik odróżnia wypowiedź od faktu potwierdzonego w przekazanej fikcyjnej karcie. Wskazuje, czego brakuje: daty, potwierdzenia odbioru, osoby odpowiedzialnej lub sposobu dalszego kontaktu. Nie nakłada na pacjenta wyłącznej odpowiedzialności za śledzenie wyniku; właściwy zespół ma stosowną rolę w zamknięciu obiegu informacji. W przypadku ciężkiego nagłego pogorszenia uzyskanie pilnej pomocy ma pierwszeństwo, niezależnie od statusu dokumentacji.

[Stacje L–M](praktyka.md#stacja-l-dokumentacja-etapów-przekazu) służą wyłącznie analizie fikcyjnego obiegu informacji. Nie uzyskujemy dostępu do realnych wyników i nie komunikujemy ich osobom trzecim. Nie wykorzystujemy przypadków z życia uczestników ani nie próbujemy odtwarzać leczenia na podstawie wyników.

## Źródła

1. AHRQ. [Toolkit for Engaging Patients To Improve Diagnostic Safety][1], EN; część dotycząca historii pacjenta.
2. NICE. [Patient experience in adult NHS services, CG138][2], EN; zalecenia 1.1.

[1]: https://www.ahrq.gov/diagnostic-safety/tools/engaging-patients-improve.html
[2]: https://www.nice.org.uk/guidance/cg138/resources/patient-experience-in-adult-nhs-services-improving-the-experience-of-care-for-people-using-adult-nhs-services-35109517087429

3. AHRQ. [Calibrate Dx, przewodnik, część przeglądu procesu diagnostycznego](https://www.ahrq.gov/sites/default/files/publications2/files/calibrate-dx-guide.pdf#page=23), EN, odczyt 28.12.2026. Odsyłacz bez reprodukcji dokumentu.

4. AHRQ. [Strategy 6H: Tools To Help Patients Communicate Their Needs](https://www.ahrq.gov/cahps/quality-improvement/improvement-guide/6-strategies-for-improving/communication/strategy6htools.html), EN, odczyt 28.12.2026. Odsyłacz do źródła, bez reprodukcji formularzy.

5. NHS England. [Improvement framework: community language translation and interpreting services](https://www.england.nhs.uk/long-read/improvement-framework-community-language-translation-and-interpreting-services/), 27.05.2025, aktualizacja 16.06.2025, EN; odsyłacz do źródła, brytyjski kontekst organizacyjny, odczyt 28.12.2026.

6. AHRQ. [Health Literacy Universal Precautions Toolkit, 3rd ed., narzędzie 5](https://www.ahrq.gov/health-literacy/improve/precautions/tool5.html), EN, odczyt 28.12.2026; odsyłacz bez reprodukcji dokumentu.

7. AHRQ. [Current State of Diagnostic Safety, §3.8.3](https://www.ahrq.gov/diagnostic-safety/resources/issue-briefs/dxsafety-current-state3.html), EN.
8. AHRQ. [Health Literacy Universal Precautions Toolkit, wyd. 3, narzędzie 6](https://www.ahrq.gov/health-literacy/improve/precautions/tool6.html), EN. Odczyt obu 28.12.2026; odsyłacze bez reprodukcji dokumentów.

Odczyt 28.12.2026. Odsyłacze, nie reprodukcja materiałów. Dalsza rozbudowa do 2500–3500 słów.
