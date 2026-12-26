# 12.9. Etyka i prawa pacjenta

**Warsztat edukacyjny w zakresie badania pulmonologicznego.** Dotyczy ogólnych zasad praktyki w Polsce, nie indywidualnej porady prawnej lub medycznej. Wszystkie karty są fikcyjne. Uczestnicy nie wykonują rzeczywistych badań, nie podejmują decyzji o leczeniu ani nie uzyskują dostępu do dokumentacji pacjentów. Przed wdrożeniem procedur konieczne jest sprawdzenie aktualnego prawa i zasad placówki przez właściwe osoby.

## Cele i przygotowanie

Uczestnik umie opisać elementy świadomej zgody, rozpoznać odmowę i warunki ochrony danych, zaproponować dostępne sposoby komunikacji oraz właściwie przekazać kwestie ograniczenia terapii uprawnionemu zespołowi. Materiały: przepisy o prawach pacjenta [1], oficjalne informacje RPP [2–3], RODO [4], fikcyjne scenariusze i arkusz ochrony prywatności.

## 1. Stacja świadomej zgody

W prawie polskim pacjent ma prawo do przystępnej informacji o swoim stanie, możliwych metodach, przewidywanych korzyściach, ryzykach, następstwach zastosowania lub zaniechania i rokowaniu w zakresie kompetencji osoby udzielającej informacji. Zgoda nie jest samym podpisem. W odniesieniu do metod stwarzających podwyższone ryzyko obowiązują odrębne wymagania co do formy i postępowania. Nie jest dopuszczalne samodzielne rozstrzyganie szczególnych przypadków braku zgody przez osobę nieuprawnioną.

| Element | Pytanie kontrolne |
|---|---|
| Cel | Czy pacjent wie, jaki jest cel proponowanego badania? |
| Informacja | Czy przedstawiono korzyści, ryzyko, alternatywy i ograniczenia? |
| Zrozumienie | Czy pacjent może własnymi słowami powiedzieć, co uzgodniono? |
| Dobrowolność | Czy mógł zadać pytanie, odmówić lub wycofać zgodę bez nacisku? |
| Forma i zakres | Czy wybrano właściwą formę zgody i ustalono jej konkretny przedmiot? |
| Dokumentacja | Czy osoba uprawniona zapisała decyzję zgodnie z procedurą? |

Ćwiczenie: hipotetyczny pacjent pyta, czy badanie czynnościowe rozpoznaje każdą chorobę płuc. Uczestnik nie obiecuje pełnej diagnostycznej pewności, tylko przygotowuje neutralne pytania, które osoba wykonująca zawód medyczny powinna wyjaśnić. W razie cofnięcia zgody nie kontynuować rutynowego ćwiczenia. Jeśli występuje zagrożenie życia, bezzwłocznie przekazać sprawę zespołowi ratunkowemu; wyjątki od zgody wymagają spełnienia przesłanek prawnych, nie są ogólną zgodą na dowolne działanie.

## 2. Stacja poufności i ochrony danych

Dane zdrowotne są szczególną kategorią danych. RODO art. 5 wymaga m.in. ograniczenia celu, minimalizacji, prawidłowości i bezpieczeństwa, a art. 9 określa odrębne przesłanki dopuszczalności ich przetwarzania. Zgoda na badanie nie stanowi automatycznie zgody na wykorzystanie wyników do promocji, kursów lub badań. Usunięcie nazwiska nie zawsze stanowi anonimizację: identyfikację mogą umożliwiać daty, numery badań, rzadkie rozpoznania lub metadane obrazu.

Karta audytu dla fikcyjnego raportu:

| Pole | Rozwiązanie wzorcowe |
|---|---|
| Cel dydaktyczny | Użyć w pełni syntetycznej karty zamiast rzeczywistego wyniku |
| Numer badania i nazwa pliku | Fikcyjne identyfikatory bez związku z osobą |
| Dostęp | Tylko osoby uprawnione, zgodnie z zakresem pracy |
| Transfer | Zatwierdzony kanał, nie publiczne repozytorium ani komunikator prywatny |
| Błędny odbiorca | Wstrzymać dalsze wysyłki, zgłosić zgodnie z procedurą incydentu |

Uczestnik porównuje kartę A z wymyślonym numerem pacjenta i kartę B całkowicie syntetyczną. Nie kopiuje karty rzeczywistej do GitHuba ani Moodle. Tajemnica zawodowa obowiązuje również w rozmowach w przestrzeniach wspólnych. Informacje osobom bliskim przekazuje się według właściwych upoważnień i prawa, a nie samego stopnia pokrewieństwa.


### 2.1. 🔐 Trzy warstwy prywatności: geneza materiału, widoczna treść i dodatkowy kontekst

**Cel:** uczestnik potrafi w ćwiczeniu odróżnić materiał całkowicie syntetyczny od materiału rzeczywistego z usuniętymi identyfikatorami, wyjaśnić różnicę między pseudonimizacją i anonimizacją, rozpoznać ograniczenie wynikające z ukrytego lub nieznanego zakresu dokumentu oraz stworzyć autorską kartę edukacyjną, która nie odnosi się do żadnej osoby. Zajęcia trwają 75–90 minut. Pracujemy na kartkach opisujących fikcyjne sytuacje, bez dostępu do kart pacjentów, plików z placówek, systemów, kont czy danych osobowych. Nie wyszukujemy tożsamości, nie próbujemy odtwarzać ukrytych informacji ani nie sprawdzamy skuteczności zabezpieczeń na cudzych danych. Nie jest to poradnik anonimizowania rzeczywistych dokumentów przed publikacją. Ocena prawna konkretnego przetwarzania wymaga uprawnionych osób.

#### A. Teoria: usunięcie nazwy nie jest zmianą genezy informacji

W RODO art. 4 ust. 1 dane osobowe obejmują informacje dotyczące zidentyfikowanej lub dającej się zidentyfikować osoby fizycznej. W art. 4 ust. 5 określono pseudonimizację jako sposób przetwarzania ograniczający możliwość przypisania informacji konkretnej osobie bez dodatkowych danych utrzymywanych osobno i odpowiednio zabezpieczonych. Motyw 26 wskazuje m.in. potrzebę uwzględnienia środków, które mogą być rozsądnie użyte do identyfikacji. Nie można zatem opierać stwierdzenia anonimowości wyłącznie na wizualnej nieobecności nazwiska, dowolnym kodzie albo nazwie pliku „anonimowy” [4–6].

Odróżniamy trzy kategorie. Po pierwsze, **dane rzeczywiste** mają związek z osobą lub zdarzeniem, które rzeczywiście wystąpiło. Zmiana formatu ich przedstawienia nie usuwa automatycznie tego związku. Po drugie, **dane pseudonimizowane** zachowują możliwość powiązania w określonym kontekście przez dodatkową informację, a zastosowane zabezpieczenia mają tę możliwość ograniczać. Pseudonimizacja co do zasady jest środkiem ochrony, a nie samodzielną gwarancją, że informacje przestały być danymi osobowymi. Po trzecie, **materiał w pełni syntetyczny na potrzeby tego kursu** to przykład wymyślony od początku bez odnoszenia liczb, historii, cech lub obrazów do rzeczywistego pacjenta. To ostatnie określenie jest przyjętą zasadą dydaktyczną, a nie kategorią, która zalegalizuje dowolny zbiór nazwany syntetycznym.

Anonimizacja stanowi osobne zagadnienie wymagające oceny możliwości identyfikacji w konkretnym kontekście. Europejska Rada Ochrony Danych w wersji 1.0 wytycznych 02/2026, poddanej konsultacjom publicznym zakończonym w październiku 2026 r., odnosi się do znaczenia kontekstu i środków identyfikacji [5]. Podobne zagadnienie rozważano w orzeczeniu TSUE z 4 września 2025 r. w sprawie C-413/23 P, dotyczącym szczególnego stanu faktycznego i rozporządzenia UE 2018/1725 o przetwarzaniu danych przez instytucje Unii [7]. Nie traktujemy tego orzeczenia jako powszechnego zwolnienia z obowiązków ochrony danych. Aktualny status wytycznych trzeba sprawdzać; wersja konsultacyjna nie jest nowym przepisem ustawowym. Niezależnie od debat prawnych w tym kursie obowiązuje prosta i ostrożna zasada: korzystamy wyłącznie z materiału w pełni wymyślonego, a nie z rzeczywistych dokumentów.

| Materiał | Co o nim wiemy | Co można stwierdzić na zajęciach |
| --- | --- | --- |
| Dokument rzeczywisty z zasłoniętym imieniem | Zmieniono widoczność jednego fragmentu | Nie potwierdzono anonimowości; nie używamy go w kursie. |
| Dokument rzeczywisty oznaczony pseudonimem | Może istnieć dodatkowa informacja pozwalająca na przypisanie | Kod nie dowodzi braku danych osobowych; nie używamy go w kursie. |
| Plik o nieznanym pochodzeniu | Nie ustalono związku z rzeczywistym źródłem | Nie traktujemy braku informacji jako potwierdzenia fikcyjności. |
| Własny model wymyślony od początku | Ustalono, że żadne fakty nie odnoszą się do osoby | Jest kandydatem do zadania po sprawdzeniu wszystkich elementów i praw do użycia. |
| Materiał publicznie dostępny | Możliwość przeczytania lub obejrzenia | Nie stanowi samoistnej zgody na dalsze wykorzystanie ani dowodu anonimowości. |

W praktyce dokumentacji pulmonologicznej zakres informacji nie ogranicza się do opisów badania. Mogą istnieć inne warstwy: nazwa pliku, podpis materiału, załącznik, treści dodatkowe, kontekst udostępnienia i wcześniejsze zapisane wersje. Kursant nie uczy się odszukiwać ukrytych danych osób. Uczy się rozpoznawać, że niepotwierdzony zakres nie jest pustym zakresem. Jeśli rzeczywiste pochodzenie pozostaje możliwe, nie trzeba przeglądać pliku w poszukiwaniu szczegółów — na potrzeby warsztatu wystarczy stworzyć nową fikcyjną kartę.

Szczególne znaczenie ma również ograniczenie celu (art. 5 RODO). Dokument potrzebny do prowadzenia opieki nie uzyskuje automatycznie celu dydaktycznego. To, że ktoś ma określony dostęp zawodowy, nie oznacza uprawnienia do udostępniania materiału dowolnej grupie. Nie wolno deklarować zgody na wykorzystanie materiału na podstawie samego faktu odbycia badania. Zamiast próbować samodzielnie kwalifikować rzeczywistą dokumentację, w tych zajęciach projektujemy kartę syntetyczną i zachowujemy ćwiczenie tej samej kompetencji.

#### B. Infografika: trzy warstwy

![Trzy karty: geneza przykładu, widoczna treść, dodatkowe warstwy; przy niepewności materiał wymieniamy na nowy, całkowicie fikcyjny.](materialy/12_9_trzy_warstwy_prywatnosci.svg)

**Podpis:** autorska, statyczna infografika kursowa SVG. Geneza, widoczna treść i dodatkowy kontekst to trzy odrębne warstwy. Jeśli brak ustalonej fikcyjnej genezy, materiał nie jest wykorzystywany w kursie. Grafika nie zawiera danych, zdjęć osób, skryptów ani zewnętrznych zasobów. Można ją odczytać z tekstowych odpowiedników poniżej.

```mermaid
flowchart TD
 A["Materiał wybrany do fikcyjnej lekcji"] --> B{"Czy ma rzeczywiste źródło?"}
 B -->|"Nie: w pełni wymyślony"| C["Potwierdź fikcyjną genezę"]
 B -->|"Tak lub nie wiadomo"| D["Nie używaj na zajęciach"]
 C --> E["Sprawdź zakres i wszystkie warstwy"]
 D --> F["Przygotuj nowy autorski przykład"]
 F --> E
 E --> G["Materiał syntetyczny; bez danych osób"]
```

**Alt diagramu:** materiał w pełni wymyślony przechodzi sprawdzenie własnego zakresu; rzeczywiste lub nieznane pochodzenie oznacza niewykorzystanie w tym warsztacie i utworzenie nowego przykładu. Schemat nie jest procedurą anonimizowania rzeczywistej dokumentacji ani rozstrzyganiem praw do publikacji.

#### C. ✍️ Przykład rozwiązany: projekt karty zamiast przerabiania dokumentu

Fikcyjna grupa ma przeprowadzić ćwiczenie z rozróżnienia obserwacji, relacji i wniosku w ocenie pulmonologicznej. Do folderu ćwiczeń w modelu wniesiono cztery opisane kartki. Uczestnik otrzymuje jedynie tekstowe opisy, sam nie otwiera plików ani nie ogląda materiału osobowego.

| Karta | Opis pochodzenia | Widoczna treść według opisu | Dodatkowe warstwy |
| --- | --- | --- | --- |
| A | Wyciąg z dokumentu po prawdziwej konsultacji | Nazwisko zasłonięte | Zakres dodatkowej treści nieznany |
| B | Oryginalny plik z prawdziwego badania, któremu nadano kod | Kod zamiast danych identyfikujących | Istnieją powiązania poza zadaniem |
| C | Treść wymyślona przez autora ćwiczenia, bez realnego źródła | Trzy fikcyjne zdania, identyfikator DEMO | Wyłącznie własny tekst |
| D | Zdjęcie pliku znalezione w sieci | Brak widocznej nazwy osoby | Pochodzenie, prawa i zakres nieustalone |

**Krok 1.** Wskaż przedmiot zadania. Chodzi o rozpoznanie typów informacji, a nie o pracę na oryginalnym raporcie klinicznym. Na tej podstawie wyznaczamy materiał minimalny: trzy zdania zawierające relację, obserwację i ograniczenie zakresu.

**Krok 2.** Rozpoznaj genezę. A i B dotyczą materiałów rzeczywistych, mimo modyfikacji widocznych elementów. D ma nieznane pochodzenie. W tym kursie nie wykorzystujemy żadnej z nich; nie ma potrzeby ustalania tożsamości osób przedstawionych w dokumentach. C opisano jako treść autorską wymyśloną od podstaw.

**Krok 3.** Zaprojektuj nową treść bez kopiowania kart A, B lub D. Przykład: „DEMO-ALFA przekazuje w modelowej rozmowie, że wykonanie umownej czynności X było dla niej uciążliwe. Obserwator B zauważył jedno przerwanie wykonywania czynności. Nie opisano warunków wcześniejszego wykonania”. Pierwsze zdanie jest fikcyjną relacją, drugie obserwacją, trzecie niewiadomą. Nie zapisano żadnych realnych dat, miejsc, danych osobowych ani rzeczywistych wyników.

**Krok 4.** Sprawdź własną kartę C. Czy cechy są wymyślone, czy podano konkretny cel, czy przypadkiem nie dołączono obcego dokumentu? Nie wykorzystujemy szablonu pobranego z rzeczywistej dokumentacji z pozostawioną treścią. Zapis „DEMO” nie wystarcza, jeśli reszta materiału pochodzi z prawdziwej historii. W tym modelu autor sam utworzył wszystkie trzy zdania i nie wykorzystał rzeczywistych źródeł.

**Krok 5.** Napisz notatkę o użytym materiale: „Do zadania o źródłach informacji użyto autorskiej fikcyjnej karty, zawierającej własną relację, obserwację i niewiadomą. Karty o rzeczywistej lub niepotwierdzonej genezie nie zostały wykorzystane. Karta nie przedstawia żadnego pacjenta ani rzeczywistego zdarzenia”. Nie opisujemy materiału A jako „skutecznie zanonimizowanego”, ponieważ nic tego w zadaniu nie potwierdziło. Ćwiczenie pozostaje kompletne bez jakiejkolwiek pracy na cudzych danych.

#### D. 🧩 Samodzielna praktyka – cztery stacje papierowe

**Stacja 1. Cel i minimum treści.**

Prowadzący planuje trzy różne ćwiczenia. Do pierwszego potrzebuje porównania dwóch umownych godzin. Do drugiego rozróżnienia samooceny i relacji osoby trzeciej. Do trzeciego rozumienia, że wynik wstępny i końcowy są odrębnymi statusami. Wymień dla każdego celu maksymalnie trzy potrzebne pola w całkowicie fikcyjnej karcie. Następnie zaprojektuj wszystkie trzy karty, bez nazwisk, dat rzeczywistych zdarzeń, adresów, nazw placówek i rzeczywistych wartości klinicznych. Godziny traktuj jako abstrakcyjne etykiety, jeżeli właściwość czasu nie jest elementem zadania.

Dołącz krótkie uzasadnienie, dlaczego proponowany cel nie wymaga odtwarzania pełnego raportu ani skanu. Jeżeli proponujesz informację „wynik q”, nadaj jej wprost umowny identyfikator, nie liczbowy próg. Wskaż, na jakie pytanie odpowiada każde z potrzebnych pól. Nie dodawaj szczegółów tylko dlatego, że są typowe w rzeczywistej dokumentacji.

**Stacja 2. Warstwa widoczna i nieznany zakres.**

Oceń wyłącznie opisy, bez otwierania jakichkolwiek plików.

| Karta | Geneza | Opis warstw |
| --- | --- | --- |
| K1 | Nieznana | Podpis „bez danych”, zakres załączników nieznany |
| K2 | Rzeczywista | Widoczna treść skrócona do kodu |
| K3 | Fikcyjna utworzona od podstaw | Własny tekst, według autora brak załączników |
| K4 | Własny tekst fikcyjny | Dołączono niezależny plik o nieustalonym pochodzeniu |

Przy każdej karcie zapisz, czy na etapie tego warsztatu można wykorzystać całość deklarowanego materiału, czy trzeba zastąpić go nowym przykładem. W K4 rozróżnij tekst fikcyjny od nieznanego dodatku, nie otwieraj dodatku. Wskaż, dlaczego opis „bez danych” nie potwierdza wszystkich warstw. Sformułuj propozycję nowej fikcyjnej karty, która pozwala osiągnąć cel obecnego ćwiczenia bez korzystania z K1, K2 ani dodatku K4.

**Stacja 3. Liczność grupy w abstrakcyjnym modelu, nie identyfikacja.**

Prowadzący narysował osiem całkowicie wymyślonych żetonów. W modelu każdy żeton ma jedną z dwóch kategorii A lub B. Cztery mają A, cztery B. Inne cechy modelu nie są wykorzystywane. Następnie przedstawił dwa oddzielne zestawienia przeznaczone do ćwiczenia pojęć agregacji: pierwsze wskazuje cztery żetony z A, drugie wskazuje jeden żeton z pewnej dodatkowej umownej grupy. Nie podano żadnego powiązania kategorii, nie ma identyfikatorów ani danych osób.

Odpowiedz, co można stwierdzić o liczności obu grup i czego nie można wywnioskować o ich wspólnych żetonach. Czy fakt, że jedno zestawienie ma liczność 4, ustanawia powszechnie bezpieczną granicę dla publikowania danych ludzkich? Czy z drugiej liczności 1 można odczytać tożsamość jakiejkolwiek osoby? Nie wykonuj łączenia tabel w celu wyodrębnienia elementów. Wyjaśnij jedynie, dlaczego agregacja nie może być automatycznie utożsamiana z prawnie potwierdzoną anonimowością. W tym modelu nie istnieje żadna osoba, którą można by zidentyfikować.

**Stacja 4. Przygotowanie publikacji szkoleniowej — karta decyzji.**

Fikcyjny prowadzący ma przygotować trzy materiały do kursu. Pierwszy stanowi autorski diagram relacji pomiędzy pojęciami. Drugi zawiera opis fikcyjnej rozmowy, lecz w stopce dokumentu opisano niezwiązaną z zadaniem dodatkową kartkę, której genezy nie ustalono. Trzeci to publiczny film edukacyjny, którego prawa do dalszej redystrybucji nie są znane.

Zaprojektuj kartę decyzji z pięcioma polami: cel, geneza danych, dodatkowe elementy, status praw do materiału, wybór wersji dydaktycznej. W przypadku drugiego materiału stwórz nową kartę z fikcyjnego tekstu bez dodatku. W przypadku trzeciego odróżnij publiczny link od prawa do kopiowania grafiki, dźwięku i całego filmu. Przedstaw sposób zachowania celu dydaktycznego bez redystrybucji. Nie proponuj przesłania któregokolwiek niezweryfikowanego pliku do repozytorium lub serwisu zewnętrznego.

#### E. ✅ Klucz odpowiedzi i rubryka

**Stacja 1:** karta porównania może zawierać etykietę zdarzenia, dwa umowne punkty czasu i pytanie o kolejność. Karta relacji może zawierać dwa odrębne pola z przytoczonymi fikcyjnymi zdaniami oraz oznaczeniem autora. Karta statusu może zawierać zdarzenie R, etykiety „wstępny” i „końcowy”, a także adnotację o tym, że nie jest to podwójne zdarzenie źródłowe. Żadna nie wymaga autentycznego dokumentu medycznego. Oceniamy zachowanie kompetencji przy ograniczonym zakresie, a nie podobieństwo do prawdziwego raportu.

**Stacja 2:** K1 ma nieznaną genezę, K2 rzeczywistą; obie wyłączamy z ćwiczenia. K3 jest fikcyjnym kandydatem do ćwiczenia przy zachowanym zakresie własnego materiału. K4 zawiera fikcyjny tekst oraz nieustalony dodatek i nie kwalifikujemy całości. Można stworzyć nową kartę w pełni syntetyczną bez kopiowania żadnego niezweryfikowanego materiału. „Bez danych” jest etykietą, nie dowodem braku warstw.

**Stacja 3:** liczność 4 i liczność 1 są odrębnymi informacjami o dwóch wymyślonych grupach. Nie ustalono ich wzajemnej relacji. Nie istnieje tu człowiek do identyfikacji. Liczność grupy nie jest jedynym elementem oceny anonimowości, a żadna liczba z ćwiczenia nie ustanawia bezpiecznego prawnego progu publikacji. Oceniamy rozumienie ograniczenia informacji, bez prowadzenia prób powiązania danych.

**Stacja 4:** diagram autorski może być zachowany jako własny zasób po weryfikacji jego zakresu. Drugi materiał wymaga nowej fikcyjnej karty bez niepotwierdzonego dodatku. Trzeci można rozważyć jako odsyłacz do publicznego wydania, po sprawdzeniu adekwatności, nie kopiując materiału. Prawa do filmu i status danych osobowych to osobne problemy: do jednego nie można stosować automatycznie wniosku o drugim.

| Kryterium | Punkty |
| --- | ---: |
| Stacja 1: konkretne cele oraz minimalne kompletne przykłady | 6 |
| Stacja 2: rozróżnienie genezy, tekstu i dodatków | 6 |
| Stacja 3: właściwe wnioski o agregacji bez prób identyfikacji | 6 |
| Stacja 4: zakres, prawa, bezpieczna alternatywa | 6 |
| Razem | 24 |

Punktacja dotyczy rozumienia ochrony informacji w modelu szkoleniowym. Próba pracy na cudzych rzeczywistych danych, ich udostępnienia lub odtwarzania tożsamości wymaga poprawy niezależnie od punktacji.

#### F. 🎮 Interaktywna infografika – NIEOPERACYJNA SPECYFIKACJA H5P

**Forma dydaktyczna:** prezentacja z progresywnym odsłanianiem trzech warstw oryginalnej infografiki SVG i pięcioma krokami uczestnika. W tym kursie nie potwierdzono zgodnego wzorca pakietu, manifestu i bibliotek H5P; nie jest to działający plik .h5p. Autorski SVG z tytułem, opisem i bez skryptów jest odrębnym realnym zasobem. Diagram Mermaid stanowi dodatkowy wariant statyczny.

**Kompozycja:** jasne tło, granatowa typografia, przejrzyste karty 1–3, turkusowy akcent i bursztynowy znak niewiadomej. Etykieta słowna i numer są nośnikiem znaczenia niezależnie od koloru. Na telefonie karty układają się pionowo. Odsłonięcia następują po działaniach uczestnika, nie automatycznie; przewidziano przyciski Dalej, Wstecz, Pokaż wszystkie warstwy. Wszystkie pytania dostępne z klawiatury poprzez wybór opcji lub wersję tekstową, bez obowiązku przeciągania.

| Ekran/faza | Działanie | Poprawny wybór i feedback | Błędna ścieżka i feedback |
| --- | --- | --- | --- |
| 1. Pokaż genezę, odkryj kartę 1 SVG | Dopasuj opis A, B lub C z przykładu | C to w pełni autorski przykład; A i B mają źródło rzeczywiste | A, ponieważ zasłonięto nazwisko; zmiana widoku nie zmienia genezy |
| 2. Odkryj kartę 2 SVG | Wybierz, czy jedna widoczna etykieta „bez danych” dowodzi anonimowości | Nie; etykieta jest tylko informacją o nazwie | Tak; nie potwierdzono zakresu ani możliwości identyfikacji |
| 3. Odkryj kartę 3 SVG | Wybierz, jak postąpić z dodatkiem o nieznanej genezie w modelu K4 | Zastąp całość własnym przykładem bez dodatku | Dołącz dodatek, bo tekst główny jest fikcyjny; nie zweryfikowano całego zakresu |
| 4. Pokaż wszystkie trzy karty i pole wniosku | Uporządkuj kolejność Geneza → Zakres → Własny materiał | Sprawdzasz przedmiot i granice, nie próbujesz identyfikacji osób | Publikacja → sprawdzenie później; kolejność nie chroni prywatności |
| 5. Zadanie końcowe: karta decyzji z 5 polami | Samodzielnie przygotuj własny syntetyczny tekst ze stacji 1 | Zachowana kompetencja bez danych osób, ścieżka końcowa | Kopia rzeczywistej dokumentacji; zwrot do ekranu 1 z uzasadnieniem |

Wersja statyczna: przeczytaj kolejno alt infografiki oraz pięć wierszy storyboardu jako zwykłą listę, następnie zapisz odpowiedź tekstową i sprawdź klucz. Każde odsłonięcie projektu ma wyjaśniać inną warstwę, zamiast pełnić funkcję dekoracyjną. Nie twierdzimy, że progresywne odsłanianie jest technicznie zaimplementowane lub przetestowane w Moodle.

#### G. Źródła i multimedia

5. Europejska Rada Ochrony Danych. [Wytyczne 02/2026 dotyczące anonimizacji](https://www.edpb.europa.eu/documents/guideline/guidelines-022026-on-anonymisation_pl) (08.07.2026, v1, konsultacje zakończone 30.10.2026). Źródło interpretacyjne, nie przepis i nie potwierdzona ostateczna wersja.
6. Urząd Ochrony Danych Osobowych. [Anonimizacja nie kończy się na zasłonięciu imienia i nazwiska](https://uodo.gov.pl/pl/138/3810). Oficjalne stanowisko dotyczące znaczenia kontekstu informacji, nie instrukcja pracy z dokumentami medycznymi.
7. TSUE. [Wyrok z 4.09.2025, C-413/23 P, EDPS przeciwko SRB](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A62023CJ0413). Konkretny stan faktyczny i rozporządzenie 2018/1725; nie przenosić automatycznie wniosków na dowolny kurs.
8. EROD. [Anonimizacja/pseudonimizacja](https://www.edpb.europa.eu/topics/ai-and-technology/anonymisation-pseudonymisation_pl). Oficjalny przegląd pojęć i aktualnych odsyłaczy.

Publiczne metadane odczytano 26.12.2026. Nie odtwarzano materiałów i nie potwierdzono licencji redystrybucji. Nie kopiujemy filmów, grafik ani muzyki. Wykorzystanie odbywa się wyłącznie przez odnośnik, po sprawdzeniu dostępności i merytorycznej trafności fragmentu; materiały zagraniczne nie zastępują prawa obowiązującego w Polsce.

| Autor i materiał | Język, data | Zastosowanie i ograniczenie |
| --- | --- | --- |
| Czas na RODO, [Anonimizujesz czy pseudonimizujesz? – Wskazówki Zegarka #9](https://www.youtube.com/watch?v=maqx8kqy_CI) | PL, Polska, 22.07.2025 | Rozpoznanie terminów; materiał dodatkowy autora, nie źródło prawa. |
| Information Commissioner's Office, [What is anonymisation?](https://www.youtube.com/watch?v=SpWG0tfdlAo) | EN, Wielka Brytania, nagrano w maju 2021, dokładna data publikacji nieustalona | Wprowadzenie do pojęć; materiał organu brytyjskiego, nie polska regulacja. |
| Digibeetle, Joost Gerritsen i Tainá Baylão, [When Is Data Really Anonymous? GDPR, EDPB & SRB Ruling](https://www.youtube.com/watch?v=PSJYCohdqLc) | EN, międzynarodowy, 26.10.2026 | Zasygnalizowanie dyskusji o kontekście; materiał komercyjny, tez prawnych nie przyjmujemy bez weryfikacji w źródłach pierwotnych. |

Autorski SVG i diagram nie przedstawiają rzeczywistych osób, nie pochodzą z nagrania klinicznego i nie mają zewnętrznych zasobów. Przed użyciem wymagana jest recenzja prawna i dydaktyczna, w tym sprawdzenie aktualności źródeł oraz podglądu grafiki w środowisku docelowym.

## 3. Stacja dostępności i godności

Osoba z ograniczoną sprawnością oddechową może potrzebować przerw w rozmowie, spokojnego tempa przekazywania informacji i właściwej organizacji wizyty. Nie utożsamiać duszności z brakiem zdolności do wyrażenia woli. Osobie z trudnością słuchową, wzrokową lub językową zaproponować dostępny sposób komunikacji i odpowiednią pomoc. Nie kierować automatycznie pytań do towarzyszącego dorosłego zamiast do pacjenta.

Zadanie: grupa opracowuje formularz zawierający prosty opis celu wizyty, opcję zadania pytań, możliwość odmowy i miejsce na preferowany sposób kontaktu. Nie zapisuje informacji nieistotnych do opieki. Szanuje intymność, nawet jeżeli czynność dla personelu jest rutynowa.

## 4. Stacja granic decyzji terapeutycznych

W ciężkiej chorobie płuc cele leczenia mogą obejmować poprawę objawów, sprawności, bezpieczeństwa, komfortu i jakości życia. Decyzje dotyczące ograniczenia lub niepodejmowania terapii wymagają właściwej oceny medycznej, aktualnych podstaw prawnych, uwzględnienia woli pacjenta i procedur placówki. W materialnej ocenie wskazań nie stosuje się kryteriów wartości życia opartych na niepełnosprawności, wieku, dochodach lub przekonaniach. Uczestnik kursu nie może podjąć decyzji o odłączeniu urządzenia, zmianie dawki tlenu, zaniechaniu ratowania ani modyfikacji terapii. Kontynuacja humanitarnej opieki, komfort i właściwe leczenie objawowe są odrębnym zagadnieniem od oceny celowości konkretnej interwencji.

```mermaid
flowchart TD
 A[Zgłoszona potrzeba lub wątpliwość] --> B{Bezpośrednie zagrożenie?}
 B -->|Tak| C[Pilne wezwanie fachowej pomocy]
 B -->|Nie| D[Informacja, preferencje i zakres kompetencji]
 D --> E[Decyzja właściwego zespołu zgodna z prawem]
 E --> F[Dokumentacja oraz opieka]
```

Opis alternatywny: pilne zagrożenie wymaga natychmiastowej pomocy; pozostałe decyzje są przekazywane właściwemu zespołowi z poszanowaniem praw pacjenta.

### Sześć fikcyjnych przypadków

1. Osoba wycofuje zgodę na planowane badanie. **Klucz:** przerwać planową czynność i poinformować uprawnioną osobę.
2. Krewny bez potwierdzonego upoważnienia pyta o wynik. **Klucz:** nie udostępniać automatycznie; zweryfikować podstawę przekazania.
3. Uczestnik chce opublikować zanonimizowany skan, na którym pozostały metadane. **Klucz:** nie publikować; wykorzystywać dane syntetyczne.
4. Pacjent potrzebuje przerwy, aby odpowiedzieć na pytanie. **Klucz:** dostosować komunikację i czas, ocenić pilność stanu poprzez właściwy zespół.
5. Ktoś chce ograniczyć terapię wyłącznie z powodu wieku pacjenta. **Klucz:** odrzucić dyskryminującą przesłankę, przekazać do właściwej oceny.
6. Fikcyjna osoba nagle traci przytomność i ma trudności w oddychaniu. **Klucz:** natychmiast wezwać pomoc; nie opóźniać jej rozważaniami formalnymi.

Ocena po 5 pkt za każdą stację. Naruszenie poufności, ignorowanie odmowy lub opóźnianie pomocy stanowi błąd krytyczny wymagający korekty przed zaliczeniem.

## Bibliografia

1. [Ustawa o prawach pacjenta i Rzeczniku Praw Pacjenta, Dz.U. 2024 poz. 581, w szczególności art. 9, 13–20](https://eli.gov.pl/api/acts/DU/2024/581/text.html). Sprawdzić aktualne zmiany przed zastosowaniem.
2. Rzecznik Praw Pacjenta. [Nawigator: prawa pacjenta](https://nawigatorpacjenta.rpp.gov.pl/nawigator/prawa-pacjenta/).
3. Rzecznik Praw Pacjenta. [Prawo do tajemnicy informacji](https://www.gov.pl/web/rpp/prawo-do-tajemnicy-informacji).
4. Unia Europejska. [Rozporządzenie 2016/679, art. 5 i 9](https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=celex%3A32016R0679).

Dostęp 25.12.2026. Do niezależnej recenzji klinicznej i prawnej oraz próby importu Moodle.
