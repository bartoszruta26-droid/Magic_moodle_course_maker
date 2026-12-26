# 14.8. Zastosowanie technologii w warsztatach endokrynologicznych

> Materiał dydaktyczny do niezależnej recenzji klinicznej, technicznej i pedagogicznej. Dane, raporty i ekrany opisane poniżej są fikcyjne. Nie łączymy się z urządzeniami medycznymi, nie zakładamy czujników, nie konfigurujemy pomp insulinowych, nie podajemy leków i nie wykonujemy czynności na pacjentach. Wszystkie ćwiczenia odbywają się w odizolowanym środowisku dydaktycznym.

## 14.8.1. Cele i przygotowanie

Uczestnik potrafi wybrać bezpieczną technologię adekwatną do celu symulacji, odróżnić dane źródłowe od obliczeń i sugestii algorytmu, wykryć błędy pomiaru, jednostki, nieaktualny raport lub złą tożsamość rekordu. Umie zorganizować komunikację w zespole oraz wyjaśnić, dlaczego wynik narzędzia nie jest samodzielnym rozpoznaniem ani poleceniem leczenia.

Czas: 120 minut. Wyposażenie: karty fikcyjnego pacjenta, papierowy schemat narządów dokrewnych, sztuczne raporty laboratoryjne i obrazowe, arkusz obliczeniowy offline oraz kartę kontrolną symulowanej konsultacji. Nie jest wymagane posiadanie sprzętu medycznego ani oprogramowania produkcyjnego. Prowadzący ujawnia fikcyjność danych, ustala sygnał przerwania ćwiczenia i umożliwia udział w alternatywnej formie.

AHRQ opisuje symulację i omówienie po ćwiczeniu jako narzędzia uczenia się i identyfikowania zagrożeń dla bezpieczeństwa [1]. Wynik symulacji nie jest dowodem kompetencji zawodowych, skuteczności klinicznej urządzenia ani poprawności wdrożenia systemu.

## 14.8.2. Dobór narzędzia do efektu uczenia się

| Technologia | Efekt dydaktyczny | Zabezpieczenie |
|---|---|---|
| Symulator pacjenta | Rozpoznanie brakujących informacji i komunikacja | Fikcyjne odpowiedzi, brak rzeczywistego leczenia |
| Fantom/model anatomiczny | Orientacja przestrzenna i nazewnictwo | Brak badań inwazyjnych; alternatywa tekstowa |
| Arkusz wyników laboratoryjnych | Kontrola jednostek, dat i statusów | Bez połączenia z laboratorium |
| Cyfrowe archiwum obrazów | Identyfikacja źródła i kompletności raportu | Wyłącznie syntetyczne obrazy lub tekstowy opis |
| Telemedycyna | Ustalenie warunków komunikacji i przekazanie informacji | Odgrywanie rozmowy, bez faktycznej konsultacji |
| CGM i raporty glikemii | Ocena kompletności danych i ograniczeń | Fikcyjna tabela, bez czujnika na osobie |
| Pompy i AID | Rozpoznanie funkcji, alarmów i potrzeby szkolenia | Brak ustawień, podłączania i podawania insuliny |
| Elektroniczna dokumentacja | Identyfikacja, wersjonowanie i ślad zmian | Syntetyczne konta, brak dostępu do danych pacjentów |
| Wspomaganie decyzji | Rozpoznanie założeń i braków rekomendacji | Brak automatycznej decyzji klinicznej |

Przed ćwiczeniem ustalić, jaką umiejętność mierzymy: np. odróżnienie wyniku od statusu weryfikacji. Nie oceniać umiejętności na podstawie liczby kliknięć albo znajomości konkretnej marki urządzenia.

## 14.8.3. Pracownia I. Wirtualna karta pacjenta i modele anatomiczne (25 min)

Fikcyjny raport SYN-01 zawiera informację o zmianie w okolicy przysadki, lecz nie ma daty badania. Uczestnik zaznacza na schemacie przysadkę, podwzgórze i inne gruczoły dokrewne, nie wylicza rozpoznania na podstawie położenia hipotetycznej zmiany.

Karta oceny archiwum: identyfikator przypadku, rodzaj badania, data, opis, wersja raportu, źródło i informacja o brakach. Jeśli raport i obraz dotyczą innych identyfikatorów, nie scalać ich; oznaczyć błąd i przekazać instruktorowi. Nie wprowadzać danych klinicznych do publicznego repozytorium, usług do generowania grafiki ani narzędzi online.

HL7 FHIR R4 odróżnia pojedyncze obserwacje od raportu diagnostycznego zawierającego szerszy kontekst; raport może odsyłać do obserwacji i badań obrazowych [2]. W ćwiczeniu rysujemy powiązania, nie certyfikujemy zgodności implementacji ze standardem. Brak danych nie może być wypełniony wymyśloną treścią.

## 14.8.4. Pracownia II. Kontrola sztucznych danych laboratoryjnych (30 min)

W tabeli znajdują się dwa różne oznaczenia i jedna korekta. Wszystkie wartości są umowne i nie służą interpretacji klinicznej.

| Rekord | Kod | Wartość | Jednostka | Status |
|---|---|---:|---|---|
| L1-v1 | TSH | 2,4 | mIU/L | wstępny |
| L1-v2 | TSH | 2,6 | mIU/L | poprawiony |
| L2 | TSH | 3,1 | µIU/mL | ostateczny |
| L3 | kortyzol | 230 | brak | ostateczny |
| L4 | TSH | brak | mIU/L | ostateczny |

Zadanie: zachować historię L1, wybrać potwierdzoną wersję aktualną, nie uśredniać wersji wyniku; w L3 zgłosić brak jednostki, w L4 brak wartości. Dwa zapisy TSH po potwierdzeniu tego samego rodzaju oznaczenia i matrycy można przeliczyć arytmetycznie: 3,1 µIU/mL = 3,1 mIU/L (nie oznacza to automatycznie metodologicznej porównywalności). 

Po wybraniu aktualnej wersji L1 mamy 4 odrębne rekordy, z których dwa mają jednocześnie liczbę i jednostkę. Kompletność tych pól wynosi 2/4 = 50%. Nie jest to odsetek prawidłowych wyników zdrowotnych. Uczestnik opisuje, dlaczego wydruk dwóch wartości nie daje sam w sobie podstawy do rozpoznania choroby tarczycy.

## 14.8.5. Pracownia III. CGM, pompy i telemedycyna (30 min)

ADA 2027 opisuje indywidualny dobór technologii cukrzycowej, edukację, bezpieczeństwo i dostęp do niezależnej metody pomiaru glikemii w sytuacjach, w których odczyt CGM jest niepewny [3]. System CGM mierzy stężenie glukozy w płynie śródmiąższowym; wynik może różnić się od pomiaru krwi, zwłaszcza w zmieniających się warunkach. Nie zalecamy dawki insuliny na podstawie ćwiczenia. Pompy i systemy AID wymagają osobnych kwalifikacji, szkolenia i planu awaryjnego określonego z zespołem medycznym. Uczestnicy nie dotykają urządzeń.

### Fragment sztucznego raportu

Hipotetyczny okres raportowania obejmuje 24 godziny. W symulacji dostępnych jest 1080 minut danych, 360 minut oznaczono jako brak.

- Pokrycie danych: 1080/1440 × 100% = 75%.
- Brak danych: 360/1440 × 100% = 25%.
- W obserwowanych 1080 minutach umownie zliczono 756 minut w zdefiniowanej przez ćwiczenie kategorii: 756/1080 = 70%. Nie można stwierdzić, że 70% całej doby należało do kategorii. Gdyby wszystkie brakujące minuty należały lub nie należały do niej, możliwy udział całodobowy wyniósłby odpowiednio 1116/1440 = 77,5% lub 756/1440 = 52,5%. To ilustracja niepewności, nie wyznaczenie celu terapeutycznego.

W symulowanej telekonsultacji jedna osoba przekazuje: rodzaj źródła, czas raportu, odsetek braków, problem z jednostką i konkretne pytanie do zespołu. Druga powtarza prośbę i potwierdza przyjęcie zadania. Jeśli karta wskazuje poważne objawy, utratę przytomności lub inne bezpośrednie zagrożenie życia, nie kontynuować rutynowej konsultacji dydaktycznej; w rzeczywistej sytuacji wezwać pomoc 112 i stosować ustalony plan postępowania.

## 14.8.6. Pracownia IV. Krytyczna ocena algorytmu (35 min)

FDA omawia m.in. znaczenie możliwości niezależnej oceny podstaw rekomendacji oprogramowania wspierającego decyzje kliniczne [4]. Jest to kontekst regulacyjny USA, nie automatyczne rozstrzygnięcie prawne w Polsce. W praktyce pomocnicze narzędzia mogą pomijać dane, mylić jednostki, stosować nieaktualne reguły lub generować pozornie przekonujące sugestie.

```mermaid
flowchart TD
 A[Sprawdź tożsamość i źródło] --> B[Skontroluj czas, jednostki i braki]
 B --> C[Odczytaj cel oraz ograniczenia narzędzia]
 C --> D{Czy wynik da się uzasadnić?}
 D -->|Nie| E[Zatrzymaj wykorzystanie i zgłoś rozbieżność]
 D -->|Tak| F[Przekaż do kompetentnej oceny]
 F --> G[Udokumentuj decyzję i odpowiedzialność]
```

Opis alternatywny: kontrola danych i podstaw rekomendacji poprzedza przekazanie do właściwej oceny. Brak uzasadnienia oznacza konieczność wyjaśnienia, nie automatycznego wykonania sugestii.

### Sześć przypadków z kluczem

| Przypadek | Odpowiedź modelowa |
|---|---|
| Algorytm uzupełnił brakującą jednostkę | Nie akceptować domysłu; sprawdzić raport źródłowy. |
| Karta CGM zawiera długą przerwę danych | Podać pokrycie i ograniczenie; nie ekstrapolować bez dowodu. |
| Oprogramowanie zaleca zmianę dawki na podstawie niepełnych danych | Nie wykonać zmiany; przekazać kompetentnemu zespołowi. |
| Symulator pokazuje alarm pompy | Rozpoznać, że wymaga właściwego szkolenia; nie ćwiczyć ustawień urządzenia. |
| Archiwum zawiera raport innej osoby | Wstrzymać użycie; skorygować przypisanie zgodnie z zasadami. |
| Aplikacja tworzy pewnie brzmiące nieistniejące źródło | Zweryfikować źródło, oznaczyć błąd, nie opierać decyzji na wygenerowanej odpowiedzi. |

## 14.8.7. Odbiór i debriefing

Arkusz 20 pkt: adekwatny dobór technologii (3), kontrola danych (4), poprawność obliczeń (4), rozpoznanie ograniczeń (3), komunikacja (3), bezpieczeństwo i prywatność (3). Błąd krytyczny: zastosowanie danych rzeczywistych, konfiguracja lub podłączenie pompy, zmiana dawki, użycie algorytmu jako autonomicznej diagnozy. Instruktor przerywa próbę i omawia właściwe granice w spokojny sposób.

Do podsumowania: co zasugerowało system, a co rzeczywiście wiemy? Jakie dane są niepełne? Kto podejmuje decyzję i kto przekazuje ją pacjentowi? Po poprawie powtórzyć podobne zadanie, nie identyczny klucz. Ocena warsztatu nie jest certyfikatem obsługi urządzeń.

## 14.8.8. 🎨 Pracownia V: ten sam cel w interaktywnej prezentacji i w wersji dostępnej tekstowo

Wybór technologii do warsztatów nie może wynikać wyłącznie z atrakcyjnego wyglądu interfejsu. Forma interaktywna jest użyteczna, gdy pomaga uczestnikowi zauważyć zależność między informacjami, przeprowadzić rozumowanie, uzyskać wyjaśnienie i wypróbować poprawione rozwiązanie. Tematem tej pracowni jest wyłącznie architektura podania informacji w szkoleniu endokrynologicznym: rozpoznawanie źródła, zakresu i wersji abstrakcyjnej kartki. Nie wprowadzamy nazw rzeczywistych badań, parametrów, urządzeń, danych zdrowotnych, rozpoznań, ustawień ani decyzji dotyczących osób. Wszystkie przykłady to papierowe zasoby edukacyjne z fikcyjnymi identyfikatorami. Celem jest zaprojektowanie prezentacji, która daje odbiorcy możliwość odkrywania informacji warstwami, nie wykonywanie żadnego postępowania medycznego.

H5P Course Presentation jest formatem oferującym możliwość łączenia slajdów, tekstów, ilustracji i pytań [T1]. Sama dostępność formatu w ogólnej dokumentacji H5P nie oznacza, że w konkretnej instalacji Moodle znajduje się działająca biblioteka, zgodne zależności czy obsługa określonej interakcji. Projekt poniżej jest w pełni opisanym storyboardem, nie pakietem gotowym do importu. Dołączona autorska grafika jest rzeczywistym statycznym rysunkiem SVG, nie animacją. Kolejne odsłony przedstawiono jako sceny z ręcznym przejściem, które pozwolą później przygotować progresywne ujawnianie bez wymagania szybkiej reakcji, bez automatycznych efektów świetlnych, bez konieczności odtwarzania dźwięku. Nie tworzymy programu, nie instalujemy bibliotek, nie korzystamy z rzeczywistych systemów medycznych.

### Cele

Po zajęciach uczestnik potrafi:
- zdefiniować pojedynczy, sprawdzalny cel ćwiczenia i dobrać do niego wizualizację, a nie funkcję dla samej funkcji;
- oddzielić liczbę wyświetlanych kart od liczby źródeł i wersji;
- rozpisać kolejność ujawnienia czterech elementów informacji, kontrolę spójności i powrót po błędnej odpowiedzi;
- zapewnić równoważną wersję statyczną z tekstowym kluczem, bez manipulowania obiektami, animacji lub limitu czasu;
- odróżnić wskaźnik przejścia przez prezentację od potwierdzenia rezultatu dydaktycznego i zauważyć problem nierównego pokrycia odpowiedzi;
- przeprowadzić papierowy odbiór storyboardu, nie przypisując mu niezweryfikowanej zgodności technicznej, działania interakcji lub certyfikacji Moodle.

Czas dodatkowej pracowni: 145 minut, z czego 105 minut praktyki (30 + 25 + 25 + 25), 20 wprowadzenia, 20 omówienia. Materiały: wydruk planszy, tabela kart, papierowe etykiety, arkusz feedbacku. Zajęcia mogą odbyć się bez komputera. Zachowujemy alternatywną wersję tekstową i zezwalamy na przerwę. Nie oceniamy sprawności klikania, czytania szybko przewijających się tekstów ani możliwości dostrzegania barw. Prowadzący nie korzysta z historii zdrowotnych, nie prosi o ujawnienie prywatnych danych i nie wykorzystuje ekranów rzeczywistych urządzeń.

### Teoria: warstwa wizualna, warstwa znaczenia i warstwa oceny

| Warstwa | W tym projekcie | Warunek odbioru |
|---|---|---|
| Wizualna | karta, etykieta źródła, wersja, podpisane powiązanie | relacje są czytelne także bez kolorów |
| Dydaktyczna | dopasowanie identyfikatorów oraz odróżnienie kopii i korekty | czytelny cel i sprawdzalny klucz |
| Interakcyjna | wybór, ujawnienie, przejście do wyjaśnienia, powtórzenie | wersja tekstowa daje tę samą informację |
| Ocenianie | uzasadniona odpowiedź o zakresie i źródle | nie liczymy kliknięć ani czasu jako miary wiedzy |
| Techniczna | planowana prezentacja H5P Course Presentation | wymaga sprawdzonej wersji i zależności przed użyciem |

Jeżeli animacja odsłania krok po kroku dokumenty, powinna umożliwiać zatrzymanie i powrót. Uczeń powinien wiedzieć, które dane były dostępne wcześniej, a które pojawiły się dopiero po wyborze „dalej”. Gdy ma przed sobą trzy widoczne karty, nie musi jeszcze znać wszystkich metadanych. Wersja równoważna dla czytnika ekranu powinna zawierać te same etykiety oraz opisy powiązań w tej samej kolejności, a odpowiedzi udostępniane na polecenie. W wydruku można zasłonić część strony i odsłaniać ją kolejno; w żadnym wariancie nie wymagamy przeciągania ani reakcji w określonym czasie. Odpowiedź uczestnika po pierwszej wersji nie zmienia się automatycznie po ujawnieniu drugiej; zachowujemy oddzielne wpisy.

### 🧩 Pracownia A. Projekt kart i dwóch poziomów widoczności

| Karta | Widoczne pole | Identyfikator źródła | Zakres | Widoczne od |
|---|---|---|---|---|
| A1 | Karta P | EDU-47 v1 | epizod E1 | ekran 1 |
| A2 | Karta M | kopia EDU-47 v1 | epizod E1 | ekran 2 |
| A3 | Karta Q | EDU-52 v1 | epizod E2 | ekran 2 |
| A4 | Karta K | EDU-47 v2, korekta etykiety zakresu | epizod E1 | ekran 4 |

![Cztery abstrakcyjne karty: A1 EDU-47 v1 i A2 jej kopia, A3 odrębne E2, A4 korekta EDU-47 v2. Cztery widoczne wpisy nie są czterema źródłami.](assets/14_8_storyboard_zrodlo_i_wersja.svg)

*Rysunek 14.8a. Autorska statyczna infografika do odsłon storyboardu, plik SVG bez animacji i bez danych klinicznych. Opis tekstowy wynika z tabeli powyżej: A2 pochodzi z A1, A3 ma odrębne źródło i epizod, A4 jest rewizją źródła A1. Nazwy P/M/Q/K są etykietami szkolnych kartek.*

**Rozwiązany przykład.** Na ekranie 1 uczeń widzi tylko kartę A1 i jej identyfikator źródła; odnotowuje jedno źródło. Ekran 2 odsłania A2 oraz A3. Trzy karty to dwa źródła EDU-47 i EDU-52. W epizodzie E1 jest tylko jedno źródło, mimo dwóch widocznych kart. Wersja A4 jest jawnie późniejszą korektą tego samego źródła. Nie obliczamy prawdziwości treści kart, bo żadna nie zawiera treści rzeczywistej obserwacji. Rozróżnienie dotyczy identyfikatora oraz formy dokumentu.

**Polecenia.** Wypisz liczbę widocznych kart, liczbę odrębnych źródeł ogółem oraz liczbę źródeł dla E1 w ekranach 1,2 i 4. Opisz, którą informację trzeba ujawnić, aby odróżnić A2 jako kopię od A3 jako odrębnego źródła. Zaproponuj krótkie pytanie sprawdzające tę różnicę oraz odpowiedź z feedbackiem dla omyłkowego zaliczenia czterech kart jako czterech źródeł. Na kartce zaprojektuj układ: karty w trzech wierszach, widoczny podpis identyfikatora, linia łącząca kopię z oryginałem i drugi rodzaj linii podpisany „rewizja”; nie polegaj wyłącznie na kolorze.

Klucz: ekran 1 to 1 karta, 1 źródło, 1 źródło E1. Ekran 2 to 3 karty, 2 źródła, 1 źródło E1. Ekran 4 to 4 karty, nadal 2 źródła, 1 źródło E1, które ma dwie wersje. Każdy etap odpowiada innemu zakresowi dostępności; wczesna odpowiedź jest prawidłowa, jeśli odnosi się do stanu danego ekranu. Etykieta kopii i jawny identyfikator pochodzenia są podstawą rozróżnienia. Rysunek nie jest dowodem źródła, lecz jego edukacyjną reprezentacją.

### 🔁 Pracownia B. Feedback przed ujawnieniem i po ujawnieniu

Przygotuj trzy kartki z reakcjami na pytanie ekranu 2: „Ile niezależnych źródeł dotyczy epizodu E1?”. Odpowiedzi: 1, 2 lub 3. Prowadzący ukrywa kartkę z wyjaśnieniem, zanim uczestnik wybierze odpowiedź. Po rejestracji wyboru pokazuje odpowiedni tekst:

- 1: „Tak. A1 i A2 mają jedno wspólne pochodzenie, A3 należy do innego epizodu.”
- 2: „Policzyłeś dwa źródła w całym zbiorze. Pytanie dotyczy tylko E1, więc oddziel zakres od liczby.”
- 3: „Policzyłeś trzy widoczne karty jako źródła. Porównaj ich identyfikatory i zakresy.”

Uczeń może wrócić do ekranu 2 i poprawić odpowiedź, zachowujemy informację o pierwszym wyborze tylko w szkolnej tabeli na papierze. Nie przypisujemy punktów za liczbę prób. Uczestnik następnie otrzymuje A4 i pytanie, czy korekta zmienia wcześniejszy stan wiedzy. Zadanie: sformułuj feedback dla odpowiedzi „A4 jest nowym niezależnym źródłem” oraz dla odpowiedzi „A1 należy usunąć z historii”. W obydwu przypadkach wyjaśnij różne błędy: pierwszy dotyczy pochodzenia, drugi historii wersji. Klucz: „A4 ma ten sam identyfikator EDU-47 z nową wersją; liczba źródeł nie wzrosła”, „Aktualna wersja zastępuje odpowiednią etykietę w bieżącym zestawieniu, ale zachowujemy ślad starej”. Nie ma tu odpowiedzi o stanie zdrowia.

### 📊 Pracownia C. Uczymy się oceniać wynik dydaktyczny

W dwóch fikcyjnych grupach testowano równoważny materiał: wersję I z odsłonami i wersję S statyczną. Każda ma cztery osoby modelowe, każda odpowiedź odnosi się do tego samego końcowego pytania: czy identyfikator odnosi się do źródła, epizodu lub wersji? M oznacza poprawną odpowiedź z uzasadnieniem, N odnotowaną błędną odpowiedź, U brak odpowiedzi, niezależnie od powodu.

| Wersja | Egzemplarz | Przejście wszystkich ekranów | Odpowiedź końcowa |
|---|---|---|---|
| I | I1 | M | M |
| I | I2 | M | M |
| I | I3 | M | N |
| I | I4 | U | U |
| S | S1 | nie dotyczy | M |
| S | S2 | nie dotyczy | M |
| S | S3 | nie dotyczy | N |
| S | S4 | nie dotyczy | N |

Dla I potwierdzone przejście wszystkich ekranów to 3/4, odpowiedź poprawna to 2/4 całego zestawu albo 2/3 znanych odpowiedzi. Dla S odpowiedź poprawna 2/4, wszystkie odpowiedzi znane. Pole przejścia ekranów jest tutaj strukturalnie nieadekwatne, a nie równe zero. Uczestnik ma obliczyć kompletność odpowiedzi i porównać obie wersje, stosując identyczny mianownik, a potem określić granice możliwej liczby M w I przy rozstrzygnięciu U. Klucz: I kompletność 3/4, S 4/4; obie mają 2/4 potwierdzonych M. I możliwy zakres 2/4–3/4, S dokładnie 2/4. Brak danych nie jest błędem ucznia, nie interpretujemy różnic jako skuteczności materiału. W szczególności nie obliczamy „0% przejść ekranów” dla S; w tej wersji nie ma takich ekranów. To pole nie dotyczy. Przedstawienie 2/3 jako osiągnięcia całej grupy I ignorowałoby brak odpowiedzi. Wybór formatu wymaga oceny dostępności i merytorycznego celu, nie samego atrakcyjnego pulpitu. W tym modelu nie było losowania grup ani danych o wcześniejszej wiedzy, więc nie wyprowadzamy przyczynowego twierdzenia o przewadze interaktywności.

### 🖼️ Pracownia D. Kompletny storyboard: interaktywna infografika „Odkryj źródło”

Projekt przyszłego H5P Course Presentation na podstawie ogólnej dokumentacji [T1–T2]. Jest to **nieoperacyjna specyfikacja**, nie plik H5P, nie animowana prezentacja ani import. Nie potwierdzono żadnego istniejącego wzorca .h5p, manifestu i zależności w tym kursie, zatem nie tworzymy pozornego pakietu. Dostępny zasób SVG jest statyczny; każdy opis ruchu poniżej stanowi projekt animacji, nie gotową animację.

| Ekran | Kompozycja i planowana odsłona | Akcja ucznia i klucz | Feedback lub następstwo |
|---|---|---|---|
| 1. Start | ciemny nagłówek, jasna karta A1, znacznik „źródło 1”, reszta ukryta | przycisk „Ujawnij pozostałe karty”; bez punktów | pojawiają się A2 i A3, zachowując A1 bez zmiany |
| 2. Pochodzenie | trzy karty; etykieta „kopia” odkrywa linię A1→A2; A3 ma odrębne pole E2 | wybór 1/2/3 źródeł dla E1; poprawne 1 | feedback B, możliwość poprawy i powrotu |
| 3. Trasa informacji | odrębne kolorystycznie, opisane prostokąty „karta”, „źródło”, „epizod”; strzałki pojawiają się po przejściu | wybierz kolejność weryfikacji: identyfikator dokumentu → pochodzenie → zakres; akceptowana też równoważna uzasadniona kolejność | komentarz, że wszystkie trzy informacje muszą być jawne; alternatywa numerowana tekstowo |
| 4. Rewizja | pojawia się A4, przerywana linia do A1 podpisana „v2”; A1 nadal widoczna | wybierz „nowa wersja” vs „nowe źródło” vs „usuń historię”; poprawne nowa wersja | tekst pokazuje różnicę między pochodzeniem i historią |
| 5. Sprawdź dane | rycina przechodzi do tabeli I/S; dwa wskaźniki wyłaniają się osobno na żądanie | wybierz właściwy mianownik dla potwierdzonych M w całej I: 4 vs 3; poprawne 4 | wyjaśnienie różnicy wskaźników 2/4 i 2/3; następnie ujawnia cały klucz |
| 6. Podsumowanie | statyczny pełny rysunek, trzy karty zakresów, tekstowy wykaz źródeł i wersji | odpowiedz otwarcie jednym zdaniem o E1; model: jedno źródło dwu wersji, kopia nie jest źródłem | instruktor porównuje z kluczem, powrót lub zakończenie |

Pięć działań ucznia mających znaczenie dydaktyczne (odkrycie, wybór zakresu, porządek, klasyfikacja wersji, mianownik) oraz końcowa odpowiedź otwarta. Proponowane są pytania jednokrotnego wyboru i slajdy ujawniające kolejne warstwy; wybór kolejności można wykonać jako wybór spośród tekstowych kolejności, bez przeciągania. Dokumentacja wskazuje możliwość nawigacji między slajdami, lecz nie zakładamy obsługi konkretnego hotspotu, animacji wewnątrz SVG lub formularza otwartego na danej instalacji. Odpowiedź otwarta pozostaje do recenzji nauczyciela. Projekt rozgałęzienia po błędnej odpowiedzi przewiduje osobny ekran wyjaśnienia lub powrót przyciskiem; jeżeli biblioteka nie obsługuje tego dostępnie, stosuje się feedback pod pytaniem i zwykłą nawigację. Każda odsłona ma dostępny odpowiednik tekstowy w tabelach i pracowniach powyżej. Nie stosować automatycznego odtwarzania, migotania, limitu czasu, wyłączania cofania ani gestów jako jedynej metody aktywacji.

**Papierowy test odbioru.** Sprawdź, czy wszystkie sześć ekranów ma nagłówek, jasne zadanie, odpowiednik tekstowy i feedback, a prawidłowe odpowiedzi są zgodne z kluczem. Narysuj strzałki na kartce, sprawdź, czy uczeń po błędzie może wrócić, i przeczytaj na głos samą warstwę tekstową bez pokazywania rysunku. Zasugeruj jedną poprawkę w kolejności lub etykiecie. Przed rzeczywistym importem należy niezależnie sprawdzić manifest .h5p, dopuszczone biblioteki i wersje, zależności, zgodność typów interakcji, odpowiedzi, przejścia, nawigację Tab/Enter, fokus i czytnik ekranu, działanie przy wyłączonej animacji oraz równoważność statycznej wersji. Wymaga osobnego testu w Moodle przez uprawnionego prowadzącego lub administratora. Nie potwierdzono renderowania ani wykonania tych etapów.

Rubryka: 0–2 pkt każde za poprawną identyfikację źródeł i wersji; adekwatną kolejność ujawnień; feedback zakresowy; poprawne mianowniki; równoważność tekstową; rozróżnienie specyfikacji od działającego pakietu. Razem 12 pkt, 9/12 do zaliczenia dodatkowego ćwiczenia po korekcie błędów przypisywania modelowi znaczenia klinicznego. Dwa punkty oznaczają rozwiązanie z uzasadnieniem, jeden częściowe, zero brak danego elementu.

### 📚 Źródła i multimedia

- [T1] H5P Group, [Course Presentation](https://h5p.org/presentation), EN; typ treści z opisem różnych interakcji, przykładowa treść strony CC BY 4.0, tutaj tylko link.
- [T2] H5P Group, [Course Presentation Tutorial](https://h5p.org/tutorial-course-presentation?page=1), EN, tutorial z materiałem wideo; data dokładna niepotwierdzona.
- 🎬 Munster Technological University Cork, Technology Enhanced Learning, [Introduction to H5P – Create interactive content & activities on Canvas modules](https://www.youtube.com/watch?v=-MO6UjQIz6g), Irlandia, EN, ok. 2024 r., dokładny dzień niepotwierdzony. 
- 🎬 Moodle Academy, [H5P: Interactive content](https://www.youtube.com/watch?v=XFuXuJ4R9aw), EN, ok. 2022 r., dokładny dzień niepotwierdzony.
- 🎬 H5P Group, [Interactive Video Tutorial](https://h5p.org/tutorial-interactive-video), EN, tutorial z wideo; dokładna data niepotwierdzona. Wskazuje istnienie interaktywnego wideo jako typu treści, nie twierdzimy, że działa w tym kursie.

Metadane i opisy sprawdzono 26.12.2026 bez odtwarzania, bez potwierdzenia prawa reprodukcji nagrań. Podano jedynie linki; nie pobierano filmów, transkryptów, cudzych obrazów ani dźwięków. Dostęp/napisy mogą zależeć od regionu. Cała praktyka korzysta z autorskiej grafiki i tekstu, nie wymaga odtwarzania multimediów, nie stanowi instrukcji medycznej ani certyfikacji technicznej.

## Bibliografia (Vancouver)

1. Agency for Healthcare Research and Quality. Simulation to improve patient safety: getting started. https://www.ahrq.gov/sites/default/files/wysiwyg/patient-safety/resources/simulation/simulation-issue-brief.pdf
2. HL7 International. FHIR R4, DiagnosticReport. v4.0.1. https://www.hl7.org/fhir/R4/diagnosticreport.html
3. American Diabetes Association. Diabetes Technology: Standards of Care in Diabetes—2027. Diabetes Care. 2027;50(Suppl 1). https://diabetesjournals.org/care/article/50/Supplement_1/S172/173027/7-Diabetes-Technology-Standards-of-Care-in
4. Food and Drug Administration. Step 6: Is the Software Function Intended to Provide Clinical Decision Support? https://www.fda.gov/medical-devices/digital-health-center-excellence/step-6-software-function-intended-provide-clinical-decision-support

Dostęp 25.12.2026. Recenzja kliniczna i techniczna, testy rzeczywistych urządzeń oraz próba importu Moodle nie były wykonane.
