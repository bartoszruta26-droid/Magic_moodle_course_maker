# 115.8. Mapa zależności między rozdziałami

## 🧩 Pracownia pojęciowa: połączenie, które tworzy czytelne zdanie

*Pomoce kursowe — edukacyjna analiza metod mapowania pojęć. Opracowanie do recenzji dydaktycznej.*

Na kartce można umieścić wiele prostokątów, strzałek i podpisów. Taki rysunek może być atrakcyjny, lecz niekoniecznie wyjaśnia, w jaki sposób przedstawione treści są ze sobą powiązane. W kursie składającym się z licznych lekcji przydatna jest umiejętność formułowania związków między ich tematami w postaci twierdzeń, które można odczytać i sprawdzić. Samo pokazanie, że dwa zagadnienia są umieszczone obok siebie, nie odpowiada jeszcze na pytanie o charakter związku.

W tym rozdziale korzystamy z edukacyjnej koncepcji map pojęć Josepha D. Novaka i Alberta J. Cañasa. Nie oceniamy na jej podstawie stanu wiedzy, dojrzałości ani wiary realnego człowieka. Nie zmieniamy programu kursu, jego kolejności, systemu ocen ani konfiguracji platformy. Wszystkie przykłady dotyczą wymyślonego katalogu plansz o neutralnej tematyce. Nie przedstawiają doktryny religijnej, hierarchii kościelnej czy prawdziwych dokumentów osób. Nie wykonujemy badań naukowych ani nie przypisujemy uczącym się cech na podstawie przygotowanego rysunku.

Po lekcji uczestnik potrafi:

- odróżnić etykietę pojęcia od wyrażenia na linii łączącej dwa pojęcia;
- odczytać połączenie jako sensowne zdanie i sprawdzić, czy zdanie znajduje potwierdzenie w zadanym opisie;
- wskazać, dlaczego identyczny układ prostokątów i linii może przedstawiać odmienne twierdzenia;
- odróżnić znaczenie relacji od kierunku odczytu i mechanicznego odwrócenia wyrazów;
- rozpoznać, czy dana propozycja związku odpowiada na przyjęte pytanie przewodnie;
- opracować krótką mapę papierową wraz z dostępną alternatywą tekstową.

## 1. Od etykiety do jednostki znaczenia

Techniczny raport Novaka i Cañasa *The Theory Underlying Concept Maps and How to Construct and Use Them* [1], oznaczony jako IHMC CmapTools 2006-01 Rev 01-2008, pochodzi z 2008 roku. Autorzy przedstawiają mapy pojęć jako narzędzia porządkowania i reprezentowania wiedzy. W ich ujęciu węzeł reprezentujący pojęcie jest oznaczony etykietą, a przy linii między pojęciami umieszcza się słowo lub wyrażenie określające charakter ich powiązania. Z połączenia powstaje jednostka znaczenia, którą można odczytać jako twierdzenie.

Zwróćmy uwagę, że nie opisujemy jedynie geometrii rysunku. Jeżeli w jednej wersji mapy pomiędzy słowami „plan” i „karta” pojawia się wyrażenie „wymienia”, a w drugiej „zastępuje”, obie wersje mają te same etykiety oraz podobną linię. Jednak wypowiadają o prezentowanych pojęciach dwie odmienne rzeczy. To, czy któraś z relacji jest potwierdzona, zależy od danych źródłowych. W przykładach kursowych słowa „plan” i „karta” odnoszą się wyłącznie do jawnie zadanych modeli papierowych.

Wspomniani autorzy wiążą konstrukcję mapy z pytaniem, na które mapa ma pomóc odpowiedzieć. Pytanie przewodnie określa kontekst doboru zagadnień i relacji. Nie wszystko, co wiemy o badanej dziedzinie, musi znaleźć się w jednym rysunku. Przy pytaniu o zawartość katalogu interesują nas inne twierdzenia niż przy pytaniu o miejsce przechowywania katalogu. Zależność od celu nie oznacza, że istniejący fakt staje się nieprawdziwy. Oznacza, że nie każdy prawdziwy fakt jest odpowiedzią na każde pytanie.

### 2. Cztery elementy karty roboczej

| Oznaczenie | Element | Zadanie |
|---|---|---|
| P | pojęcie lub etykieta pojęcia | wskazać o czym mowa |
| L | wyrażenie łączące | nazwać konkretny rodzaj związku |
| Z | zdanie odczytane z układu P–L–P | sprawdzić sens i podstawę stwierdzenia |
| Q | pytanie przewodnie | ustalić czy Z wnosi istotną odpowiedź |

Oznaczenia P, L, Z i Q są naszymi pomocami dydaktycznymi, a nie odrębnymi terminami raportu. W ujęciu Novaka i Cañasa jednostka znaczenia może obejmować więcej niż dwa pojęcia. Na początek pracujemy z parami, gdyż pozwala to łatwo odczytać i sprawdzić każdą relację osobno.

Dwa zdania można skonstruować poprawnie językowo i jednocześnie otrzymać różne wyniki weryfikacji. W zdaniu „pudełko zawiera kartę” czasownik łączy dwa pojęcia. Zdanie „karta zawiera pudełko” także jest poprawną konstrukcją językową, ale nie opisuje tej samej sytuacji. Jeżeli w modelu karta znajduje się w pudełku, pierwsze zdanie znajduje potwierdzenie, drugie mu przeczy. Poprawną odwróconą postać relacji można zapisać „karta znajduje się w pudełku”. Istotna jest zmiana wyrażenia, a nie samo zmienienie kierunku strzałki.

Mapa pojęć może uwzględniać stosunki nadrzędności i bardziej szczegółowe pojęcia, ale linia na diagramie nie jest zawsze relacją nadrzędności. Wyrażenia „jest odmianą”, „zawiera”, „opisuje” i „ma kolor” wyrażają różne twierdzenia. Nie zamieniamy ich wszystkich na wspólne „wiąże się z”. To ostatnie może być punktem wyjścia przy roboczej notatce, lecz nie daje wystarczająco określonej podstawy do późniejszego sprawdzenia treści mapy.

### 3. Mapa odpowiadająca na pytanie

W dodatkowym materiale IHMC dotyczącym pytania przewodniego [2] zwrócono uwagę na problem map, które pozostają tematycznie związane z dziedziną, lecz nie odpowiadają dokładnie na postawione pytanie. To ważne rozróżnienie w planie edukacyjnym. Można narysować bardzo rozbudowaną planszę opisującą przedmioty, tymczasem pytanie ma dotyczyć określonej relacji między nimi.

Dla naszego całkowicie fikcyjnego katalogu Q brzmi: „Jakie dokumenty tworzą jeden zestaw papierowy i jak się do siebie odnoszą?”. Przyjmujemy, że istnieje zestaw kart, spis kart oraz opis zestawu. W zadaniu określono, że zestaw obejmuje karty i spis, a spis wymienia karty. Nie podano żadnego dodatkowego związku dotyczącego autora czy miejsca przechowywania.

```mermaid
flowchart TD
 Z["Zestaw papierowy"] -->|obejmuje| K["Karty"]
 Z -->|obejmuje| S["Spis"]
 S -->|wymienia| K
```

**Podpis i alternatywa tekstowa:** autorski model trzech twierdzeń. Zestaw papierowy obejmuje karty. Zestaw papierowy obejmuje spis. Spis wymienia karty. Etykieta na linii jest niezbędna do odczytu każdej relacji. Schemat nie pochodzi z rysunku Novaka i Cañasa; wykorzystuje wyłącznie opis fikcyjnego zestawu.

Dodanie kolejnej strzałki od kart do spisu z podpisem „tworzą” mogłoby wyglądać elegancko. Nie mamy jednak informacji potwierdzającej tę konkretną relację. W ramach zadania właściwe jest rozróżnienie między twierdzeniem potwierdzonym, sprzecznym z danymi i jeszcze nieustalonym. Nie oznacza to, że trzeba usuwać wszelkie niepewne pomysły z notatki. Możemy zachować je jako pytania wymagające sprawdzenia, oddzielone od potwierdzonej mapy.

## 4. 📝 Przykład rozwiązany: trzy identyczne linie

W fikcyjnym modelu arkusz A przedstawia zawartość zestawu B. Wiadomo, że zestaw B nie przedstawia arkusza A, a jedynie zawiera trzy inne kartoniki. Na stole znajdują się trzy wersje fragmentu mapy:

- A — przedstawia → B;
- A — zawiera → B;
- B — przedstawia → A.

W pierwszej wersji zdanie odpowiada danej informacji. Druga wersja ma identyczną liczbę połączeń i ten sam kierunek, ale wyraża inne twierdzenie. Nie podano informacji, że arkusz zawiera zestaw, więc takiego zdania nie można potwierdzić. Trzecia wersja odwraca kierunek odczytu bez odpowiedniej zmiany czasownika. W zadaniu określono wprost, że opisana relacja nie zachodzi.

Wszystkie trzy wersje wykorzystują te same dwie etykiety. To oznacza, że zgodność wykazu pojęć nie rozstrzyga jeszcze o zgodności map. Uczestnik powinien umieć odczytać każdy z trzech napisów jako osobne zdanie i wskazać, którą informację przywołuje na jego uzasadnienie.

Jeżeli pytanie Q dotyczy tego, który arkusz opisuje zestaw, pierwsza relacja wnosi bezpośrednio potrzebną odpowiedź. Aby odwrócić kierunek przy zachowaniu tego znaczenia, można sformułować zdanie „Zestaw B jest przedstawiany przez arkusz A”. Wówczas zmianie kolejności etykiet towarzyszy odpowiednia zmiana relacji. Nie oznacza to, że dowolne odwrócenie strzałki zawsze ma taki skutek.

## 5. 🔎 Sześć stacji papierowych

Do wykonania pracowni potrzeba jedynie kartek. Na jednej sporządź tabelę, w której każde połączenie otrzymuje osobny wiersz z polami: początek, łącznik, koniec, odczytane zdanie, uzasadnienie oraz powiązanie z Q. Zamiast odwzorowywania rysunku można zawsze podać same wiersze.

### Stacja A. Uzupełnij brakujące wyrażenie

Model katalogu opisuje trzy fakty: spis wymienia karty, okładka osłania katalog, karta przedstawia symbol. Nie podano innych związków. Mapa robocza zawiera pary spis → karty, okładka → katalog i karta → symbol, ale żadna linia nie ma opisu.

1. Dobierz do każdej linii odpowiednie wyrażenie i odczytaj wynik jako pełne zdanie. Nie dopisuj informacji o przeznaczeniu przedmiotu, jeśli nie ma jej w opisie.
2. Zastąp przy pierwszej parze czasownik „wymienia” wyrażeniem „zawiera”. Czy nowa wersja wypowiada to samo? Czy dane zadania pozwalają ją potwierdzić? Rozdziel sens zdania od jego podstawy.
3. Przygotuj krótkie wyjaśnienie dla redaktora, który chce usunąć wszystkie wyrażenia ze względu na małą ilość miejsca. Wykaż, jaka informacja zostanie utracona, nawet gdy połączenia wizualne pozostaną bez zmian.

### Stacja B. Odczyt w dwóch kierunkach

Przyjmij następujące dane o fikcyjnym archiwum: pudełko zawiera kartoniki; spis opisuje zawartość pudełka; etykieta znajduje się na pudełku. Nie stwierdzono żadnego połączenia pomiędzy spisem i etykietą.

1. Narysuj po jednym połączeniu dla każdego z opisów. Następnie odwróć kolejność pojęć w każdym zdaniu i dobierz takie wyrażenie, aby zachować pierwotny sens. Możesz również odmienić nazwy gramatycznie.
2. Wyjaśnij różnicę między odwróceniem zachowującym sens a niepoprawnym odczytaniem „kartoniki zawierają pudełko”. Uzasadnienie oprzyj na zadanej informacji, nie na przyzwyczajeniu do położenia pudełka na rysunku.
3. Fikcyjna wersja mapy dodaje zdanie „spis opisuje etykietę”. Oznacz jego status. Czy brak potwierdzenia tego twierdzenia i jawne zaprzeczenie twierdzeniu to zawsze ta sama sytuacja? Zapisz, jak przedstawisz brak rozstrzygnięcia.

### Stacja C. Pytanie zmienia dobór treści

Wymyślona karta źródłowa opisuje następujące fakty: zestaw składa się z okładki i dwóch kart; okładka ma symbol koła; pierwsza karta przedstawia kwadrat; druga karta przedstawia trójkąt. Miejsce przechowywania zestawu pozostaje nieznane.

1. Opracuj listę trzech relacji, które bezpośrednio pomagają odpowiedzieć na pytanie Q1 „Z czego składa się zestaw?”. Dopisz osobno połączenie, które może być poprawne, ale nie jest potrzebne do odpowiedzi na pytanie o skład.
2. Następnie opracuj listę relacji przy pytaniu Q2 „Gdzie występują poszczególne symbole w modelu?”. Wyjaśnij, dlaczego niektóre inne zdania zostaną tutaj istotne.
3. Czy którekolwiek z potwierdzonych zdań w jednej z map staje się nieprawdziwe tylko dlatego, że pominięto je w drugiej? Rozróżnij prawdziwość opisu w zadanym modelu od selekcji zgodnej z pytaniem. Jak odpowiesz na trzecie pytanie o miejsce przechowywania, przy braku danych?

### Stacja D. Związek między dwiema częściami mapy

Fikcyjny opis zawiera dwie gałęzie. Gałąź pierwsza dotyczy zestawu kart, który obejmuje spis kart. Gałąź druga dotyczy planszy symboli, która przedstawia znaki. Dodatkowo napisano, że spis kart odsyła do planszy symboli. Nie podano informacji, że plansza składa się ze spisu.

1. Zapisz dwie podstawowe relacje w gałęziach. Następnie opracuj takie połączenie między gałęziami, które ma wyraźną podstawę w dodatkowym zdaniu. Zapisz jego odpowiednik tekstowy.
2. Porównaj propozycję „spis odsyła do planszy” z propozycją „plansza obejmuje spis”. Wskaż, czym różnią się ich treści i jak wygląda dokumentacja każdej z nich. Nie nagradzaj samego zwiększenia liczby linii.
3. Przy pytaniu „Co łączy opis kart z opisem znaków?” wyjaśnij rolę potwierdzonej relacji między gałęziami. Przygotuj krótką alternatywę tekstową mapy z rozróżnieniem gałęzi i dodatkowego związku.

### Stacja E. Kontrola jakości dwóch wersji

W papierowym modelu wystawy A podpis wyjaśnia symbol S, a katalog K zawiera podpis A. Wiemy dodatkowo, że katalog nie wyjaśnia symbolu bezpośrednio; czyni to podpis. Zestawiono dwie mapy:

| Wersja pierwsza | Wersja druga |
|---|---|
| K — zawiera → A | K — wyjaśnia → S |
| A — wyjaśnia → S | A — zawiera → K |

1. Sprawdź każde z czterech zdań. Które potwierdzają dane? Które pozostają niepotwierdzone, a które są z nimi jawnie sprzeczne?
2. Obie mapy zawierają trzy etykiety i po dwie strzałki. Wyjaśnij, dlaczego samo porównanie liczby linii oraz etykiet nie pozwala zastąpić sprawdzenia treści. Nie wprowadzaj wniosku, że dłuższa mapa jest lepsza.
3. Zaproponuj zmianę drugiej mapy, zachowując jej liczbę połączeń. Jeżeli użyjesz odwrotnego kierunku, dobierz wyrażenie zachowujące sens pierwotnej informacji. Podaj pełne poprawione zdania.

### Stacja F. Miniatlas rozdziałów modelowych

Otrzymujesz wymyślony plan trzech rozdziałów oznaczonych R1, R2 i R3, które nie są rozdziałami rzeczywistego kursu. R1 wyjaśnia pojęcie symbolu. R2 używa tego pojęcia przy opisie kart. R3 zawiera zestawienie opisów kart. Plan nie określa logicznego warunku zaliczenia, oceny ani obowiązkowej kolejności. Wybierz pytanie Q „Jak pojęcie symbolu łączy temat definicji, opis kart i zestawienie?”.

1. Zbuduj mapę obejmującą przynajmniej cztery etykiety pojęć oraz trzy udokumentowane relacje. Możesz uwzględnić rozdziały i ich tematy jako różne etykiety, jednak nie dopisuj warunku zaliczenia ani zależności ustawień platformy.
2. Opracuj tekstową wersję wszystkich zdań. Przy każdym wskaż, którą część fikcyjnego planu przywołujesz. Jeśli na mapie pozostał znak bez łącznika, zdecyduj, czy należy go doprecyzować, pozostawić jako pytanie, czy wyłączyć z mapy odpowiedzi na Q.
3. Wyjaśnij w 80–100 słowach, na czym polega wartość wyrażeń łączących pojęcia. Podaj jeden przykład związku, którego brak informacji nie pozwala potwierdzić. Nie formułuj ocen o kompetencjach autora planu lub osoby uczestniczącej w rzeczywistych zajęciach.

## 6. ✅ Klucz i rubryka

**A.** Spis wymienia karty, okładka osłania katalog, karta przedstawia symbol. Zmiana „wymienia” na „zawiera” zmienia zdanie; w zadaniu jej nie potwierdzono. Usunięcie napisów z linii zachowa wzajemne położenie pojęć, ale odbierze informację o charakterze związków.

**B.** Poprawne odwrotne zdania to „kartoniki znajdują się w pudełku”, „zawartość pudełka jest opisywana przez spis” i „pudełko ma na sobie etykietę”. Możliwe są inne równoważne redakcje. O związku spisu z etykietą nic nie podano. Oznaczamy go jako pytanie, nie jako udokumentowany fakt.

**C.** Dla Q1 wystarczy opisać zawartość zestawu: okładkę i obie karty. Zdania o symbolach mogą być poprawne, lecz odpowiadają przede wszystkim Q2. Dla Q2 właściwe są relacje okładki do koła, pierwszej karty do kwadratu i drugiej karty do trójkąta. Pomijając zdanie, nie zaprzeczamy mu. Miejsce przechowywania pozostaje nieustalone.

**D.** Zestaw obejmuje spis kart, plansza przedstawia znaki, spis odsyła do planszy symboli. Ostatnie zdanie tworzy uzasadniony związek między gałęziami. Nie potwierdzono relacji przynależności spisu do planszy. Sam fakt, że pojawiła się nowa kreska, nie wystarcza do poprawienia treści.

**E.** Oba zdania pierwszej mapy są potwierdzone. Katalog bezpośrednio wyjaśniający symbol jest sprzeczny z wyraźnym zastrzeżeniem; podpis zawierający katalog nie znajduje podstawy w opisie. Zadaną relację można zachować także w postaci „A znajduje się w K” oraz „S jest wyjaśniany przez A”. Nie trzeba zwiększać liczby linii.

**F.** Przykładowe relacje: R1 — wyjaśnia → symbol; R2 — stosuje → pojęcie symbolu; R2 — opisuje → karty; R3 — zawiera → zestawienie opisów kart. Drugie i trzecie zdanie można rozwinąć tak, aby jasno zapisać związek pojęcia symbolu z opisem kart. Nie wynika z nich, że R1 stanowi formalny warunek dostępu do R2. Liczba relacji nie zastępuje poprawnego odczytu zdań ani odpowiedzi na pytanie przewodnie.

| Kryterium | 2 punkty | 1 punkt | 0 punktów |
|---|---|---|---|
| Wyrażenia łączące | konkretne i odczytywalne | część ogólnikowa | brak |
| Kierunek | prawidłowe zdania | jedno niejasne | mylne odwrócenie |
| Podstawa | każde zdanie sprawdzone | część sprawdzona | domysły |
| Pytanie | świadomy wybór treści | częściowa odpowiedź | brak powiązania |
| Alternatywa | wszystkie relacje tekstowo | niepełna | brak |
| Granice | bez wniosków o osobach i uprawnieniach | brak zastrzeżenia | nieuzasadnione twierdzenia |

Maksymalnie 12 punktów. Rubryka służy wyłącznie poprawieniu konkretnej mapy. Przy błędzie najpierw sprawdź zdanie, z którego wynikają problemy, zamiast usuwać wszystkie połączenia albo zwiększać ich liczbę.

## 7. 📚 Źródła i materiały uzupełniające

1. Joseph D. Novak i Alberto J. Cañas, [The Theory Underlying Concept Maps and How to Construct and Use Them](https://cmap.ihmc.us/Publications/ResearchPapers/TheoryUnderlyingConceptMaps), IHMC CmapTools 2006-01 Rev 01-2008, 2008, EN, raport autorów; szczególnie wprowadzenie dotyczące relacji i jednostek znaczenia.
2. IHMC, [Why the Focus Question?](https://cmap.ihmc.us/docs/focusquestion.php), EN, opracowanie na temat pytania przewodniego. Data dokładnego wydania strony niepotwierdzona.
3. IHMC, [Constructing a Concept Map](https://cmap.ihmc.us/docs/constructingaconceptmap.php), EN, materiał autorów o etapach przygotowywania mapy, tutaj wyłącznie odniesienie do pojęć; bez użycia oprogramowania.
4. Imperial College London, [Concept maps](https://www.imperial.ac.uk/staff/educational-development/teaching-toolkit/educational-research-methods/methods/concept-maps/), EN, źródło uczelniane uzupełniające znaczenie wyrażeń łączących.

Źródła zweryfikowane 30.12.2026. Multimedia pomocnicze (nie są konieczne do rozwiązania stacji):

| Materiał | Język i data | Dostęp i zastosowanie |
|---|---|---|
| [The Importance of the Focus Question](https://cmap.ihmc.us/docs/video.php?desc=Joe+Novak+and+Alberto+Canas+on+the+importance+of+the+focus+question+during+the+construction+of+concept+maps.&id=_PvPdVXazlM&title=The+Importance+of+the+Focus+Question), Joe Novak i Alberto Cañas, IHMC | tytuł EN, data niepotwierdzona | karta instytucjonalnego materiału o pytaniu przewodnim; publiczne metadane, odtwarzanie i licencja niepotwierdzone |
| [Mapa de ideas o mapa conceptual](https://nuevaescuelamexicana.sep.gob.mx/contenido/recurso/mapa-de-ideas-o-mapa-conceptual/), Nueva Escuela Mexicana Digital | ES, indeks wskazuje 2025, dokładny dzień niepotwierdzony | edukacyjna karta wideo z meksykańskiego portalu publicznego; terminologia; bez potwierdzenia odtwarzania i prawa do kopiowania |
| [Concept Mapping for Developing your Research](https://library.appstate.edu/tutorial/concept-mapping/), Appalachian State University Libraries | EN, data niepotwierdzona | uczelniana karta tutorialu wideo; kontekst uporządkowania pojęć; brak potwierdzenia odtwarzania i licencji |

Podano adresy źródłowe bez kopiowania cudzych map, ilustracji, filmów i muzyki. Diagram oraz ćwiczenia są autorskie. Nie zakładamy, że publiczna dostępność pozwala na reprodukcję.

**Podsumowanie:** mapa pojęć pozwala czytać związki między zagadnieniami poprzez jawne wyrażenia łączące. Jej treść trzeba sprawdzić jako zdania oraz odnieść do pytania przewodniego. Ani liczba pojęć, ani liczba linii nie świadczy automatycznie o jakości odpowiedzi. Materiał do recenzji przed użyciem w kursie.
