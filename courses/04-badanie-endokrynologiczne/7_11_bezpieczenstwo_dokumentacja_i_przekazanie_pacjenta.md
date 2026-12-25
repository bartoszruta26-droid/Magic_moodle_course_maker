# 7.11. Bezpieczeństwo, dokumentacja i przekazanie pacjenta

> Wersja robocza do niezależnej recenzji klinicznej. Przykłady uczą przekazu i odpowiedzialności za otwarte zadanie, nie wyznaczają progów klinicznych ani schematów leczenia.

## 7.11.1. Cele i moment przekazania

Uczestnik odróżnia czas zdarzenia od czasu odczytu, rozpoznaje status wyniku i nazywa odbiorcę, który rzeczywiście przyjął odpowiedzialność za następny krok. Nie utożsamia wpisu w systemie z uzyskaniem odpowiedzi. Jeśli stan pacjenta wskazuje na nagłe zagrożenie, uruchomienie pomocy zgodnie z miejscowym trybem ma pierwszeństwo przed kompletowaniem historii; poza placówką w Polsce pogotowie można wezwać pod 999 lub 112 [1].

## 7.11.2. Karta wyników z więcej niż jedną godziną

| Pole | Co przekazać | Błąd, którego unikać |
|---|---|---|
| Zdarzenie | Początek objawu, jeśli ustalony; w przeciwnym razie godzinę zauważenia i źródło relacji. | Przybliżonej godziny nie nazywaj pewnym początkiem. |
| Pobranie | Czas pobrania i istotny kontekst zapisany w źródle, np. po jakim zdarzeniu albo przed jaką czynnością. | Nie zastępuj czasu pobrania godziną wydruku. |
| Status | Oczekujący, wstępny, ostateczny lub skorygowany, tylko jeśli źródło potwierdza status. | Nie zamieniaj wyniku oczekującego w prawidłowy. |
| Odczyt | Nazwę oznaczenia, jednostkę, metodę lub źródło, jeśli istotne i dostępne; zakresy przytaczaj z raportu, nie z pamięci. | Nie porównuj samych liczb z różnych raportów bez sprawdzenia jednostki i warunków. |
| Przekaz | Czas wysłania i potwierdzenia, odbiorcę, uzgodniony krok oraz co zrobić, gdy nikt nie potwierdzi. | Nie zastępuj odbiorcy listą adresatów ani domniemaniem przejęcia. |

Do zgłoszenia używaj tylko zatwierdzonego kanału i zakresu danych potrzebnych odbiorcy. Fikcyjne ćwiczenia nie wymagają prawdziwych identyfikatorów. Karta z kursu nie zastępuje wymogów dotyczących dokumentacji medycznej ani sposobu wprowadzania sprostowań w systemie placówki.

## 7.11.3. Wynik oczekujący w chwili zmiany zespołu

Stosuj małą listę otwartych pozycji: **czego oczekujemy**, **kto sprawdzi**, **kiedy według procedury lub uzgodnienia** i **jaka jest droga eskalacji przy braku potwierdzenia**. Jeśli zmiana stanu jest już znana, przekaz zaczyna się od niej, a nie od kolejki badań. Lista jest pomocą w rozmowie z odbiorcą: jeśli osoba nie może przejąć pozycji, potrzebny jest inny uzgodniony odbiorca według zasad miejsca. Brak przypisania to osobna informacja, nie powód do wpisania dowolnego nazwiska.

Przegląd AHRQ dotyczący przejść między oddziałem a opieką ambulatoryjną opisuje wyniki oczekujące w chwili wypisu jako problem bezpieczeństwa [2]. Przenosimy do ćwiczenia potrzebę wskazania odpowiedzialności, ale nie zagraniczne warunki organizacyjne, czasy reakcji ani wymagania prawne. Właściwe terminy i funkcje określa miejscowa procedura oraz okoliczności pacjenta.

## 7.11.4. Odczyt, decyzja i działanie to trzy różne ślady

Powtórzenie zwrotne według TeamSTEPPS polega na tym, że odbiorca odtwarza najważniejszą informację, a nadawca potwierdza albo koryguje odczyt [3]. W ćwiczeniu sprawdza się nazwę oznaczenia, status raportu i zamierzony następny krok. Powtórzenie jednostki przez odbiorcę nie dowodzi wykonania działania; podobnie potwierdzenie odbioru nie jest interpretacją wyniku. Sprostowanie powiąż z poprzednią wersją w sposób widoczny dla osób, do których trafiła, z użyciem procedury placówki. Nie usuwaj śladu w karcie ćwiczeniowej.

```mermaid
flowchart TD
    A["Wynik dostępny lub nadal oczekiwany"] --> B["Zapisz status, czas i źródło"]
    B --> C["Przekaż wskazanemu odbiorcy"]
    C --> D{"Czy odbiór i następny krok potwierdzono?"}
    D -->|Nie| E["Zastosuj uzgodnioną ścieżkę eskalacji"]
    D -->|Tak| F["Oddziel potwierdzenie odbioru od wykonania"]
    E --> C
    F --> G["Zapisz rzeczywiste działanie lub pozostaw zadanie otwarte"]
```

Alternatywa tekstowa: zapisz stan wyniku i jego źródło, przekaż informację odbiorcy, poproś o potwierdzenie i uzgodnij następny krok. Przy braku potwierdzenia zastosuj miejscową eskalację. Nie zamykaj zadania na podstawie samego odbioru.

## 7.11.5. Warsztat: ustal, co jeszcze jest otwarte

| Scena fikcyjna | Właściwy zapis w ćwiczeniu |
|---|---|
| A. Wysłano prośbę do zespołu o sprawdzenie oczekiwanego raportu. Nie ma odpowiedzi. | Wysłano, brak potwierdzenia przejęcia; potrzebna miejscowa ścieżka przy braku odpowiedzi. |
| B. W raporcie skorygowano jednostkę oznaczenia, a oddział zna tylko pierwszą wersję. | Zapisz wersję i czas korekty; wskaż ponowny przekaz do właściwego odbiorcy oraz potwierdzenie. |
| C. Dwa dokumenty podają tę samą liczbę, lecz pomiar miał miejsce o innych porach. | Odtwórz pochodzenie i kontekst obu wyników; nie opisuj bez sprawdzenia jako kontynuacji tego samego pomiaru. |
| D. Odbiorca prawidłowo powtórzył treść, lecz nie potwierdził przyjęcia dalszej oceny. | Potwierdzono poprawne zrozumienie, nie przejęcie zadania; uzgodnij odpowiedzialność. |

[Karta ćwiczeń CSV](materialy/7_11_karta_otwartych_wynikow.csv). W parach zaproponuj pierwsze zdanie przekazu, określ jedną niewiadomą i zapisz, na jakiej podstawie zadanie pozostaje otwarte albo jest zamykane. Warunek zaliczenia: czas, źródło i następny krok są odtwarzalne, a zapis nie obiecuje wykonania, którego nie potwierdzono.

## 🧷 7.11.12. Lista leków i preparatów: różnica między zleceniem, wydaniem, deklaracją i rzeczywistym przyjęciem

**Cel:** uczestnik potrafi odróżnić cztery typy informacji o preparacie podczas przekazywania dokumentacji, sklasyfikować rozbieżności w fikcyjnych listach, rozpoznać wielokrotne kopie jednego źródła i zachować jawne niewiadome. Rozumie różnicę między uzgodnieniem danych a decyzją terapeutyczną, potrafi wskazać w modelu odpowiedzialnego odbiorcę, lecz sam nie wybiera ani nie modyfikuje leczenia. Pracuje na syntetycznej tabeli, bez kontaktu z pacjentami, prawdziwymi lekami, opakowaniami, dokumentacją medyczną, wartościami klinicznymi lub systemami placówki.

> ⚠️ W stanach nagłych uzyskanie właściwej pomocy zgodnie z procedurą ma pierwszeństwo przed pracą z formularzem. Ta lekcja nie wskazuje kryteriów kwalifikacji do leczenia, nie zawiera dawkowania, czasu lub techniki podawania, przeliczania, zmiany, wstrzymywania czy odstawiania jakiegokolwiek preparatu. Nie jest listą zaleceń ratunkowych. Każdy kod A–F jest fikcyjnym znacznikiem dokumentu, a nie powszechnym skrótem nazwy leku lub hormonu. W realnej opiece uzgodnienie terapii i weryfikacja dokumentacji należą do właściwie uprawnionych osób.

### A. Teoria: koncyliacja jako proces bezpieczeństwa informacji

W opiece nad osobą z chorobą endokrynologiczną informacja o preparatach może znajdować się w dokumentacji z różnych okresów i miejsc. Zapis ambulatoryjny może opisywać ówczesny plan klinicysty, wydruk apteczny może dotyczyć wydania produktu, a wypowiedź osoby może opisywać rzeczywisty sposób stosowania. Są to powiązane, ale nie tożsame informacje. W przejściu między zespołami istotna jest jakość porównania i wyjaśnienia różnic, ponieważ samo skopiowanie listy nie zapewnia pełnej informacji o tym, co naprawdę pozostaje uzgodnione. WHO w raporcie dotyczącym bezpieczeństwa lekowego podczas przechodzenia pomiędzy miejscami opieki wskazuje znaczenie ustrukturyzowanych procesów, jakości i dostępności informacji oraz współpracy z osobą leczoną [K1]. To ramy organizacyjne, a nie upoważnienie do podejmowania decyzji klinicznych przez uczestnika kursu.

Koncyliacja lekowa jest procesem, w którym uprawniony zespół pozyskuje możliwie wiarygodną informację o dotychczasowym stosowaniu i porównuje ją z odpowiednim planem opieki, a różnice poddaje wyjaśnieniu. W literaturze występuje skrót BPMH, odnoszący się do możliwie najlepszej historii lekowej. ISMP Canada opisuje pozyskiwanie jej z ustrukturyzowanej rozmowy oraz dodatkowego wiarygodnego źródła [K2]. W dydaktyce rozpoznajemy, że odczyt wyłącznie jednego wykazu nie zastępuje tego procesu. Polskie Towarzystwo Farmacji Klinicznej w standardzie koncyliacji lekowej opisuje zadania farmaceutów przy przyjęciu, przeniesieniu i wypisaniu pacjenta oraz współpracę z zespołem [K3]. Zakres kompetencji poszczególnych osób i miejscowe procedury muszą być ustalone niezależnie od naszego kursu.

Znaczenie informacji o preparatach nie ogranicza się do leków na receptę. W praktyce klinicznej ocenia się także preparaty dostępne bez recepty, suplementy czy inne produkty zgłaszane przez osobę. O ich znaczeniu i ewentualnych interakcjach orzeka właściwy specjalista. W ćwiczeniu nie występują rzeczywiste nazwy ani dawki; analizujemy wyłącznie to, czy preparat został ujęty w odpowiednim rodzaju zapisu. Brak wskazania konkretnego produktu pozostaje brakiem danych, a nie dowodem, że produkt nie istnieje lub nie był stosowany.

| Rodzaj zapisu | Odpowiada na pytanie | Sam nie pozwala ustalić |
|---|---|---|
| Zlecenie lub uzgodniony plan | Co zapisano jako zamierzoną czynność w określonym kontekście i wersji? | Że czynność wykonano |
| Wydanie | Co odnotowano jako przekazane do dyspozycji? | Że preparat rzeczywiście przyjęto |
| Deklaracja osoby | Co osoba komunikuje, że stosuje lub czego nie pamięta? | Że mamy pełną, niezależnie potwierdzoną historię |
| Zapis podania | Co właściwy dokument określa jako faktyczne zdarzenie w danym epizodzie? | Że ustalono cały plan dalszej opieki |

Źródło może zawierać więcej niż jeden rodzaj informacji. Na przykład karta wypisowa bywa jednocześnie opisem wcześniejszych zdarzeń i dokumentem zawierającym plan dalszej opieki. Wtedy nie traktuj całej strony jako jednorodnej odpowiedzi. Każdy wiersz klasyfikujemy zgodnie z jego rzeczywistym znaczeniem, statusem i czasem. Data utworzenia pliku nie zawsze jest datą opisanego zdarzenia. W pracowni karta ze starszego okresu zachowuje wartość historyczną, ale nie staje się automatycznie aktualnym wykazem. Nowszy dokument może być kopią starszego, dlatego data eksportu sama nie czyni go niezależnym źródłem.

### B. Różnica pomiędzy zgodnością tekstu a wyjaśnieniem rozbieżności

W typowym błędzie edukacyjnym dwa wiersze mają podobny kod, więc uczestnik uznaje je za dwie zgodne informacje. Jeśli oba wiersze pochodzą z tego samego pierwotnego dokumentu, są co najwyżej dwiema reprezentacjami jednej informacji. W naszej tabeli kopia zachowuje jawny identyfikator dokumentu źródłowego. Nie ma potrzeby odwiedzania kont, sprawdzania produktów czy używania narzędzi do wnioskowania z danych. Pozycje łączymy tylko wtedy, gdy karta modelowa wskazuje wspólne pochodzenie lub jednoznaczne powiązanie. Podobieństwo kodu, wyglądu lub nazwy nie wystarcza do ustalenia tożsamości.

Rozbieżność nie zawsze jest błędem medycznym. Może odzwierciedlać zamierzoną zmianę planu z odpowiednim wyjaśnieniem, różne okresy obserwacji albo różne znaczenie dokumentów. Może także pozostać hipotezą wymagającą weryfikacji. Narzędzia AHRQ dotyczące bezpieczeństwa przekazu rozróżniają pozycje zgodne oraz zmiany, których celowość została wyjaśniona, od rozbieżności wymagających dalszej oceny [K4]. W naszym modelu nie kwalifikujemy rozbieżności jako zdarzeń niepożądanych, nie obliczamy ryzyka klinicznego i nie rozstrzygamy, czy zmiana jest poprawna. Dla każdej pozycji pytamy tylko: co źródło dokumentuje, czy wiadomo, do jakiego okresu się odnosi, czy różnicę wyjaśniono w udostępnionej karcie i co jeszcze pozostaje nierozstrzygnięte.

Stosujemy robocze etykiety szkoleniowe: Z — zgodność określonej cechy w porównywalnych zapisach, W — różnica wyjaśniona w karcie przez właściwego fikcyjnego autora, O — pytanie otwarte, BD — brak danych, ND — brak porównywalnego pola. Z oznacza zgodność tylko w zadeklarowanym wymiarze, nie stwierdzenie prawidłowości terapii. W oznacza, że karta podaje wyjaśnienie różnicy, a nie że uczeń zweryfikował decyzję medyczną. O wskazuje potrzebę ustalenia informacji; BD wskazuje, że nie ma wartości do porównania; ND wyłącza nieporównywalne pole z danego pytania, nie usuwa całej pozycji. Te oznaczenia nie są kodami dokumentacji klinicznej.

### C. 🗂️ Stanowisko dydaktyczne: papier, trzy fikcyjne źródła i karta rozbieżności

Prowadzący daje wszystkim uczestnikom wyłącznie tabelę podaną niżej. Praca jest indywidualna lub w parach, bez rozmów o osobistym leczeniu. Przygotuj kolumny: identyfikator pozycji, rodzaj informacji, autor/wersja źródła, okres, status, pytanie do właściwego odbiorcy. Okresy t1 i t2 nie odpowiadają rzeczywistym godzinom lub terminom klinicznym. Słowa „plan”, „wydanie”, „deklaracja” i „podanie” są wyłącznie opisem charakteru fikcyjnych kartek.

```mermaid
flowchart TD
 A["Papierowe zestawienie źródeł"] --> B["Co źródło opisuje: zlecenie, wydanie, relację, podanie?"]
 B --> C["Powiąż pozycje tylko przy potwierdzonym identyfikatorze"]
 C --> D["Porównaj zakres, czas, wersję i pochodzenie"]
 D --> E{"Rozbieżność wyjaśniona w karcie?"}
 E -->|Nie| F["Pozostaw pytanie otwarte"]
 E -->|Tak| G["Zapisz zakres wyjaśnienia"]
 F --> H["Przekaż właściwemu fikcyjnemu odbiorcy"]
 G --> H
 H --> I["Nie formułuj zleceń ani decyzji terapeutycznych"]
```

**Tekst alternatywny:** zacznij od syntetycznych źródeł i określ, jaką informację dokumentuje każde z nich. Nie łącz pozycji bez potwierdzonego wspólnego identyfikatora. Porównaj znaczenie, czas i pochodzenie. Jeśli w modelu podano wyjaśnienie, zapisz jego zakres; jeśli nie, pozostaw pytanie otwarte. W obu przypadkach przekaz dotyczy informacji i odbywa się do oznaczonego fikcyjnego odbiorcy, nie prowadzi do zlecania czynności ani rozstrzygania leczenia.

### D. Rozwiązany przykład: sześć pozycji, trzy typy dokumentów

Karta szkoleniowa R jest hipotetycznym fragmentem przekazu między dwoma zespołami. Źródło P to historia uzgodnień w wersji pierwszej, źródło Q to kartka z deklaracją, a źródło S to oddzielne zapisy wydania lub podania wskazane w tabeli. Dodatkowo P-kopia jest wydrukiem P, a nie odrębnym autorem. W przypadku pozycji B karta zawiera jawne wyjaśnienie fikcyjnego zespołu, że różnica dotyczy dwóch okresów. Nie podano żadnego znaczenia klinicznego zmiany. W przypadku pozycji D zapis Q nie obejmuje tego pola. Nie wolno dopisać brakującego przyjęcia lub odmowy.

| Kod | P | Q | S | Dodatkowy ślad |
|---|---|---|---|---|
| A | Plan t1, oznaczenie X | Deklaracja t1, X | Brak | P-kopia powiela X |
| B | Plan t1, Y | Deklaracja t2, Z | Brak | Karta autora wyjaśnia różne okresy |
| C | Plan t2, X | Deklaracja t2, Z | Brak | Nie ma wyjaśnienia |
| D | Plan t2, Y | Brak pola | Brak | Nie ma odpowiedzi |
| E | Brak | Deklaracja t2, F | Wydanie t2, F | Brak zapisu podania |
| F | Brak | Brak | Zapis podania t1, J | Nie ma dalszego planu |

X, Y, Z, F i J to symboliczne etykiety stanu wpisu, nie wartości pomiarowe, ilości lub nazwy preparatów. Krok pierwszy: sprawdź, które porównania w ogóle mają oba potrzebne pola. A, B i C zawierają plan i deklarację; D nie zawiera deklaracji. E ma deklarację i wydanie, a F zapis podania. Te dwie pozycje nie mają pary plan–deklaracja. Krok drugi: A jest zgodna w zakresie oznaczenia X w tym samym modelowym okresie. Ta zgodność nie dowodzi podania. Kopia P nie dodaje wiarygodności przez samą liczbę wydruków. Krok trzeci: dla B autor karty wyjaśnił, że wpisy dotyczą odrębnych okresów i nie opisują sprzecznych twierdzeń o tej samej chwili. Zapisujemy W w odniesieniu do różnicy czasu, nie potwierdzamy decyzji terapeutycznej. Krok czwarty: C to O — dwie różne etykiety w tym samym okresie, bez wyjaśnienia w karcie. Krok piąty: D to BD, E i F są ND dla wybranego porównania, ale zachowują własną wartość informacyjną.

| Kod | Status porównania plan–deklaracja | Poprawny zapis roboczy |
|---|---|---|
| A | Z | X w planie i deklaracji; P-kopia nie jest dodatkowym źródłem |
| B | W | Wyjaśniono różny okres; brak decyzji autora ćwiczenia |
| C | O | Różnica nierozstrzygnięta, wymaga wyjaśnienia właściwego odbiorcy |
| D | BD | Nie ma pola deklaracji; nie uznajemy za odmowę |
| E | ND | Deklaracja i wydanie to odrębne ślady; brak planu i podania |
| F | ND | Podanie t1 nie ustala dalszego planu |

Krótki przekaz do fikcyjnego odbiorcy R2: „Mam sześć kodów referencyjnych, cztery pozycje z planem t1 lub t2 i trzy z zapisaną deklaracją odnoszącą się do tych kodów. A ma zgodne oznaczenia, B ma udokumentowane wyjaśnienie okresu, C jest nierozstrzygnięta, D nie ma deklaracji. E zawiera deklarację i wydanie, F zapis podania wcześniejszego epizodu. Nie wyznaczono dalszego postępowania w arkuszu”. Odbiorca może potwierdzić zrozumienie treści, ale nie oznacza to, że dokonał koncyliacji albo zmiany leczenia. Nie zamykaj zadania na podstawie samego potwierdzenia odbioru.

### E. Obliczenie dotyczące wyłącznie wypełnienia kart

Celem pierwszego wskaźnika jest udział pozycji z deklaracją w zbiorze czterech kodów mających pole planu. Mianownik wynosi 4 (A–D), licznik 3 (A–C), czyli 75%. W tym odsetku mieści się B z różnymi okresami; jest to wskaźnik obecności pola, nie porównywalności czasu i nie zgodności. Jeśli pytamy o udział kart z wyjaśnioną różnicą wśród dwóch kart, w których etykiety planu i deklaracji tekstowo się różnią (B i C), otrzymujemy 1/2 = 50%. Nie oznacza to, że rozwiązano połowę problemów medycznych. B dotyczy wyłącznie wyjaśnienia zachowanej w modelu różnicy czasu. Obecność zapisu podania w F to inna miara i nie może powiększyć żadnego z tych liczników. Liczenie kopii P jako odrębnego źródła także zniekształciłoby wynik.

### F. 🎓 Ćwiczenia, samokontrola i klucz

1. W arkuszu T pozycja M ma zlecenie t1 i wpis wydania t1. Nie ma informacji o przyjęciu. Które twierdzenia można zapisać?
2. Pozycja N ma trzy wydruki tego samego rekordu, każdy ze wspólnym kodem źródłowym. Czy są to trzy niezależne potwierdzenia?
3. Pozycja O ma różne etykiety w dwóch porównywalnych dokumentach z tego samego okresu. Notatka nie wyjaśnia rozbieżności. Wybierz kod statusu i zapisz jedno neutralne pytanie do fikcyjnego zespołu.
4. Z pięciu kart z polem planu cztery zawierają także deklarację; jedna z czterech deklaracji dotyczy innego okresu, a trzy tego samego okresu co plan. Oblicz wskaźnik obecności deklaracji i udział porównywalnych okresów wśród kompletnych par. Czy można z tego ustalić skuteczność leczenia?

**Klucz:** 1. Wiemy, że model zawiera zapis zlecenia i wydania, brak informacji o faktycznym przyjęciu. 2. Nie, trzy dokumenty powielają jedno źródło. 3. O; pytanie: „Czy właściwy autor może wyjaśnić różnicę między dwoma zapisami z tego okresu?”. Nie sugerujemy terapii. 4. 4/5 = 80%; 3/4 = 75% wśród kompletnych par. Nie są to dowody skuteczności klinicznej, bo nie opisują wyniku zdrowotnego.

Rubryka (12 pkt): rozróżnienie czterech śladów 2, pochodzenie i kopie 2, warunki porównywalności 2, jawny status niewiadomych 2, prawidłowe mianowniki 2, granice kompetencji i neutralny przekaz 2. Błędy krytyczne: samodzielna interpretacja kliniczna, udawanie potwierdzenia rzeczywistego przyjęcia, modyfikacja leków na podstawie arkusza, wykorzystanie danych rzeczywistych lub opóźnianie pomocy w stanie nagłym. W takim przypadku powtarzamy wyłącznie ćwiczenie papierowe po wyjaśnieniu zasad.

**Słownik:** koncyliacja — ustrukturyzowany proces porównania i wyjaśniania informacji o lekach w odpowiednich punktach opieki; BPMH — możliwie najlepsza historia lekowa; kopia zależna — kolejna reprezentacja tego samego pierwotnego źródła; rozbieżność — różnica wymagająca określenia kontekstu i statusu wyjaśnienia; mianownik — liczba pozycji spełniających wcześniej określone warunki porównania.

### G. 🌍 Źródła i otwarte materiały

- [K1] WHO, 20.06.2019, [Medication safety in transitions of care](https://www.who.int/publications/i/item/WHO-UHC-SDS-2019.9), międzynarodowy raport techniczny, ang. Wyjaśnia znaczenie procesów bezpieczeństwa informacji przy zmianie zespołu.
- [K2] ISMP Canada i Health Quality Ontario, 2015, [BPMH i koncyliacja w opiece podstawowej](https://ismpcanada.ca/courses/medication-reconciliation-and-obtaining-a-best-possible-medication-history-bpmh-in-primary-care/), Kanada, ang. Publiczny opis edukacyjny, bez udziału w kursie. Nie przenosimy uprawnień kanadyjskich do Polski.
- [K3] Polskie Towarzystwo Farmacji Klinicznej, [Koncyliacja lekowa, wydanie I](https://dia.oia.gov.pl/wp-content/uploads/2021/11/PTFK_standard_koncyliacji_lekowej_wydanie-I.pdf), Polska, pol., dokument standardu zawodowego udostępniony przez Dolnośląską Izbę Aptekarską. Porównaj etap opieki i rolę osoby uprawnionej; nie utożsamiaj standardu z samodzielnym uprawnieniem słuchacza.
- [K4] AHRQ, [MATCH Toolkit, tabela 1](https://www.ahrq.gov/patient-safety/settings/hospital/match/table-1.html), USA, ang., strona instytucjonalnego narzędzia do porównania i wyjaśniania różnic. Rozważ pojęcia informacji i statusu, nie zalecenia leczenia.
- [M1] ISMP Canada, 18.09.2024, [Med Safety Exchange, publiczne nagranie](https://www.youtube.com/watch?v=tjpAiBmCOfA) oraz [archiwum instytucjonalne](https://ismpcanada.ca/resource/med-safety-exchange/). Kanada, ang., webinarium obejmujące m.in. zagadnienie możliwie najlepszej historii lekowej. Przeanalizuj sam opis programu i wskaż pytanie o pochodzenie źródła; materiał nie jest dowodem skuteczności konkretnej terapii.

Linki i dostępne opisy sprawdzono 25.12.2026. Pełnego odtworzenia nagrania i praw ponownego użycia nie potwierdzono; nie kopiujemy multimediów. Kolejne regiony dobieramy w innych lekcjach po weryfikacji, nie uzupełniamy listy przypadkowymi filmami. Przed zastosowaniem materiału wymagana jest niezależna recenzja kliniczna i zawodowa.

## Bibliografia

1. Ministerstwo Zdrowia. System Państwowe Ratownictwo Medyczne [Internet; cyt. 4 gru 2026]. [Zasady wezwania pomocy w Polsce](https://www.gov.pl/web/zdrowie/system-panstwowe-ratownictwo-medyczne).
2. Agency for Healthcare Research and Quality. Inpatient-to-Outpatient Transitions [Internet; cyt. 4 gru 2026]. [Przegląd bezpieczeństwa przekazu](https://www.ahrq.gov/diagnostic-safety/resources/issue-briefs/dxsafety-care-transitions5.html).
3. Agency for Healthcare Research and Quality. TeamSTEPPS: Check-Back (or Repeat-Back) [Internet; cyt. 4 gru 2026]. [Instrukcja metody](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html).
