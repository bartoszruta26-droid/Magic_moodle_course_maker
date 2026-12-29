# H5P – Prawda i Natura: praktyczna synteza

Interaktywne utrwalenie po sekcji 03: [materiał źródłowy](../page-01-synteza-i-pytania-egzystencjalne.md). Dziesięć pytań jednokrotnego wyboru, trzy odpowiedzi w każdym, informacja zwrotna dla wszystkich 30 odpowiedzi. Proponowany próg samokontroli 60% (6/10), nie zmienia formalnej oceny kursu. Pytania oceniają rozumowanie w fikcyjnych sytuacjach, nie prywatne przekonania. W razie potrzeby prowadzący zapewnia równoważne ćwiczenie tekstowe bez ujawniania danych osobistych.

## Plik i import testowy

- [content.h5p](content.h5p) – pakiet content-only, 4372 B, SHA-256 `4ab9c4d430abe26a0faf7d20c665ba3d82887bfc3be2f4bf666c6ccd55f3e005`.
- Wtyczka Interactify Beta utworzyła quiz i kartę odtwarzacza. Pobranie jej archiwum przez środowisko automatyzacji zwróciło HTTP 403. Niniejszy pakiet treści przygotowano z faktycznej listy pytań i odpowiedzi oraz komentarzy wykorzystując zweryfikowany wcześniej schemat H5P.QuestionSet z tego repozytorium. Nie jest to identyczny plik eksportu wtyczki.
- Pakiet zawiera `h5p.json` i `content/content.json`, bez dystrybucji cudzych bibliotek. W Moodle wymagane są zgodne, zainstalowane biblioteki: QuestionSet 1.21, MultiChoice 1.16 i zależności wykazane w h5p.json. Jeśli środowisko nie ma bibliotek, administrator uzupełnia je z oficjalnego źródła zgodnie z własnymi zasadami.
- Lokalnie sprawdzono ZIP CRC, JSON, unikatowe identyfikatory, 10 pytań i 30 odpowiedzi z komentarzami, dokładnie jedną prawidłową opcję na pytanie oraz próg 60%. Nie przeprowadzono testu odtwarzacza ani importu na serwer Moodle. Przed publikacją sprawdź działanie klawiaturą, odczyt komunikatów i naliczanie punktów; nie zmieniaj wag ocen bez uzgodnienia.

## Interaktywna mapa syntezy — drugi, uzupełniający zasób

[Mapa prawdy, dobra, godności i odpowiedzialności](mapa_syntezy_dobro_wspolne.h5p) jest odrębnym pakietem (639436 B, identyfikator blob Git `f8452346fb2fb5d57e044c51224d2b16775321c5`). Nie zastępuje dziesięciopytaniowego quizu i nie dodaje automatycznie jego punktów do oceny. Zawiera cztery klikalne punkty, samodzielny wybór czterech etapów na planszach, autorski GIF 4 klatki/3,2 s bez zapętlenia oraz trzy pytania decyzyjne z objaśnieniami. Materiał zawiera tekstową alternatywę i nie wymaga oglądania animacji do rozwiązania zadań. Przed wykorzystaniem w rzeczywistych zajęciach należy sprawdzić, czy odtwarzacz zachowuje te właściwości.

### Przebieg dla uczestnika

1. Wybierz dowolne pole z mapy i przeczytaj jego opis; następnie wróć do pozostałych.
2. Przejdź do kart etapów i porównaj fakty, dobro, wybrany środek oraz korektę. Zwróć uwagę, że nie zawsze rozpoznajemy wszystkie dane w pierwszym kroku.
3. Rozwiąż trzy decyzje i przeczytaj uzasadnienia. Odpowiedź nie jest oceną osobistego sumienia.
4. Zapisz przykładową korektę fikcyjnego komunikatu, podając rację, nie cudze dane. Nie musisz ujawniać osobistych przekonań.
5. Możesz osobno przejść do quizu dziesięciopytaniowego jako dalszej samokontroli.

### Równoważne ścieżki bez animacji

| Pole | Zadanie tekstowe |
|---|---|
| Co wiemy? | Oddziel fakt od domysłu w zdaniu o modelowym raporcie. |
| Jakie dobro chronimy? | Wyjaśnij pobudkę pomocy bez określania wartości osób. |
| Czy środek szanuje osobę? | Zaproponuj informację bez publikowania zbędnych danych. |
| Jak sprawdzimy i poprawimy? | Zaproponuj sposób sprostowania błędnego komunikatu. |

Klucz trzech decyzji z mapy: wyjaśnić kryterium bez ujawniania danych; usunąć nieuzasadniony warunek publicznej pochwały za pomoc; poprawić błędną liczbę i oznaczyć korektę. Wariant tekstowy powinien umożliwiać uzyskanie tej samej informacji zwrotnej, nie stanowi jednak automatycznie skonfigurowanej aktywności Moodle.

## Pracownia jakości — przyszły pilotaż, nie wykonany test

[Dokumentacja Moodle 5.3 dotycząca banku treści](https://docs.moodle.org/503/en/Content_bank) i [opis aktywności H5P](https://docs.moodle.org/503/en/mod/h5pactivity/view) rozróżniają zasób w banku od konkretnej aktywności w kursie. Nie zakładamy, że instancja używana przez prowadzącego ma te same wersje bibliotek i konfigurację. W oddzielnym środowisku testowym, jeśli zostanie udostępnione, zapisz następujące wyniki.

| Próba | Kryterium akceptacji |
|---|---|
| T1: pakiety i biblioteki | Osobno otwierają się oba zasoby; brak błędu manifestu. |
| T2: klawiatura | Cztery pola dają się otworzyć i zamknąć; fokus jest widoczny. |
| T3: mały ekran | Przy szerokości 320 CSS px instrukcja i odpowiedzi nie są ucięte. |
| T4: ruch | GIF kończy się po jednym przebiegu, nie miga; tekstowa ścieżka pozostaje dostępna. |
| T5: informacja zwrotna | Każdy z trzech wyborów zwraca odpowiednie objaśnienie; wyniki quizu pierwotnego pozostają osobne. |
| T6: ponowienie | Sprawdzić nową próbę i odczyt informacji w roli fikcyjnego uczestnika. |

Wskazówki źródłowe: W3C [Keyboard](https://www.w3.org/WAI/WCAG21/Understanding/keyboard.html), [Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow) i [Pause, Stop, Hide](https://www.w3.org/WAI/WCAG20/Understanding/pause-stop-hide.html). Język EN. Odsyłacze zweryfikowano 27.12.2026. Krótki GIF bez zapętlenia nie jest sam w sobie dowodem zgodności z wymaganiami dostępności. Weryfikacja struktury archiwum mapy, plików i trzech kluczy została wykonana na pliku odczytanym z GitHub; wszystkie powyższe próby odtwarzacza pozostają PENDING. Nie modyfikowano oryginalnego quizu, ustawień ocen ani środowiska Moodle.

## Warsztat: informacja zwrotna a wynik próby

[MoodleDocs 5.3 – H5P activity](https://docs.moodle.org/503/en/mod/h5pactivity/view) rozróżnia raport prób, ustawienia ocen i warunki ukończenia aktywności. W opisanym raporcie pole sukcesu oznacza uzyskanie pełnego wyniku w aktywności, natomiast próg zaliczenia i ukończenie są odrębnymi ustawieniami. Raport dotyczy prób, nie tylko liczby osób. Dlatego nie wolno przenosić jego interpretacji bez sprawdzenia używanej wersji i konfiguracji ani przedstawiać samokontroli jako formalnego zaliczenia kursu. Dwa pakiety należy testować osobno, zachowując ich wersję i rolę użytkownika. Nie uruchomiono Moodle ani nie zmieniono ocen.

### Stacja A. Przykładowy arkusz testowy

Dla fikcyjnego konta T1 zapisano trzy próby z rezultatami 4/10, 7/10, 10/10; dla T2 jedną próbę 6/10. Próg 60% jest tu wyłącznie proponowanym progiem samokontroli z instrukcji. Trzy z czterech prób osiągają co najmniej 6/10, czyli 75%. Oba fikcyjne konta mają przynajmniej jedną taką próbę, czyli 2/2. Tylko jedna próba ma pełny wynik. Nie można obliczyć formalnego zaliczenia kursu bez rzeczywistych zasad, nie wolno utożsamiać wszystkich trzech odsetków. Nie zbieramy danych studentów.

| Karta | Modelowy problem | Właściwe rozwiązanie |
|---|---|---|
| Q1 | Trzy próby jednej osoby opisano jako trzy osoby. | Określ jednostkę zliczania; rozdziel próby i uczestników. |
| Q2 | 7/10 uznano za pełny sukces w raporcie H5P. | Odróżnij pełny wynik od proponowanego progu samokontroli. |
| Q3 | Mapę uzupełniającą potraktowano jako kolejną próbę dziesięciopytaniowego quizu. | W dokumentacji zachowaj oddzielne aktywności. |
| Q4 | Błędna odpowiedź otrzymuje tylko czerwony kolor. | W pilotażu wymagaj zrozumiałego objaśnienia tekstowego dostępnego również bez koloru. |
| Q5 | Po wyborze odpowiedzi status pojawia się poza fokusem. | Sprawdź przy użyciu technologii asystującej, czy komunikat jest dostępny; nie deklaruj zgodności na podstawie samego ekranu. |
| Q6 | Wynik H5P przedstawiono jako ocenę sumienia osoby. | Oceniaj wyłącznie odpowiedź na fikcyjne zadanie i jej uzasadnienie. |

### Stacja B. Plan weryfikacji informacji zwrotnej

[W3C WCAG 2.1, 4.1.3 – Status Messages](https://www.w3.org/WAI/WCAG21/Understanding/status-messages.html) omawia dostępność komunikatów o wyniku działania, które nie przejmują fokusu. W przyszłym pilotażu sprawdzamy, czy po wyborze odpowiedzi użytkownik klawiatury i czytnika ekranu może odczytać uzasadnienie bez zbędnych zmian kontekstu. Zapisujemy dokładny tekst, stan fokusu i zaobserwowany wynik; nie zakładamy, że wszystkie komunikaty w H5P działają tak samo. Dodatkowo sprawdzamy odrębne wyniki obu pakietów, przegląd podsumowania i możliwość powrotu do tekstowej alternatywy. Każdy punkt pozostaje PENDING, dopóki rzeczywiście nie zostanie wykonany w autoryzowanym środowisku testowym.

Odsyłacze EN odczytano 28.12.2026. Arkusz nie zmienia konfiguracji, biblioteki ani treści obu H5P. Recenzja dydaktyczna i pilotaż otwarte.

## Warsztat: dotyk, fokus i czytelność interaktywnej mapy

W mapie cztery aktywne punkty mają ułatwiać wybór zagadnienia, ale sam wygląd infografiki nie przesądza o dostępności obszaru aktywnego. Obszar reagujący na dotyk może być większy albo mniejszy niż narysowana ikona. [W3C WCAG 2.2, 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) ustanawia dla rozpatrywanych celów wskaźnikowych minimum 24 × 24 piksele CSS, z określonymi wyjątkami, między innymi dla odpowiednio rozmieszczonych mniejszych celów. Dla tej mapy przyjmujemy dodatkowy, praktyczny cel projektowy 44 × 44 piksele CSS, nie przedstawiając go jako bezwyjątkowego minimum poziomu AA. [W3C WCAG 2.2, 2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) dotyczy sytuacji, w której element z fokusem klawiatury nie może zostać całkowicie ukryty przez treść autora; nawet częściowe zasłonięcie warto poprawić.

### Stacja C. Model pomiaru interakcji

Zespół otrzymuje makietę bez danych użytkownika. Przy szerokości 320 pikseli CSS przewiduje cztery punkty o rozmiarach 20 × 20, 24 × 24, 32 × 30 i 44 × 44. Trzy mają oba wymiary co najmniej 24. Dla pierwszego trzeba odrębnie sprawdzić, czy zachodzi dopuszczalny wyjątek; na podstawie samych wymiarów nie rozstrzygamy zgodności całego interfejsu. Jeden spełnia dodatkowy cel 44 × 44. Zapis 3/4 i 1/4 dotyczy wymiarów fikcyjnej makiety, a nie rzeczywiście zmierzonych elementów H5P.

| Karta | Modelowy problem | Oczekiwane rozwiązanie |
|---|---|---|
| Q7 | Ikona 16 × 16, klikalne pole 44 × 44 | Sprawdź faktyczny obszar interakcji, nie tylko grafikę. |
| Q8 | Dwa obszary 20 × 20 o środkach 18 pikseli od siebie | Okręgi o średnicy 24 nakładają się. Nie uzasadniaj wyjątku wystarczającym odstępem. |
| Q9 | Po powiększeniu belka nawigacji całkowicie zakrywa przycisk z fokusem | Zarejestruj problem i zaplanuj korektę; nie uznawaj testu za zaliczony. |
| Q10 | Ten sam element jest częściowo zasłonięty | Oceń rzeczywistą widoczność, uwzględnij poziom kryterium i popraw ergonomię. |
| Q11 | Dotknięcie pola otwiera nieoczekiwane sąsiednie pole | Przygotuj powtarzalny scenariusz na małym ekranie, sprawdź obszary i odstępy. |
| Q12 | Opisy dostępne wyłącznie w animacji | Zapewnij równoważny tekst, a następnie sprawdź dostępność odtwarzacza. |

### Rejestr przyszłego pilotażu

Zapisz środowisko, wersję pakietu, rozmiar okna w pikselach CSS, rodzaj wejścia, oczekiwanie i zaobserwowany wynik. Dla każdego nieudanego kroku oddziel charakterystykę odtwarzacza od projektu treści. Po poprawce powtórz dokładnie tę samą próbę, następnie sprawdź pozostałe punkty mapy. Ćwiczenie nie wymaga zmiany skali ocen ani publikowania danych studentów. Oba H5P pozostają bez zmian, a rzeczywisty pilotaż ma status PENDING.

Źródła W3C w języku EN, odczyt 28.12.2026, odsyłacze bez kopiowania dokumentacji. 

## Warsztat: kontrast i znaczenie informacji w infografice

[W3C WCAG 2.2, 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) dotyczy kontrastu istotnych elementów graficznych oraz informacji potrzebnych do rozpoznania aktywnego elementu interfejsu i jego stanu. W rozpatrywanym zakresie poziomu AA wymagany jest stosunek 3:1 względem sąsiadującej barwy, z wyjątkami wskazanymi w kryterium. [WCAG 2.2, 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) odrębnie opisuje kontrast tekstu, w tym 4,5:1 dla zwykłego tekstu i 3:1 dla dużego tekstu zgodnie z definicjami standardu. Nie wolno przenosić wyniku badania kontrastu tła na wszystkie stany fokusu i odpowiedzi. Samo rozpoznawanie barw nie powinno być warunkiem wykonania ćwiczenia.

### Stacja D. Obliczenie na kartach kolorów

Wymyślone karty mają podane wartości luminancji względnej. W pierwszej L1=0,80, L2=0,10, w drugiej L1=0,40, L2=0,10, w trzeciej L1=0,40, L2=0,11. Dla każdej obliczamy (L1+0,05)/(L2+0,05), gdzie L1 to większa luminancja. Wyniki to odpowiednio 5,67:1, 3:1 oraz 2,8125:1. Przy standardowym tekście, przy braku mających zastosowanie wyjątków, tylko pierwszy stosunek spełnia próg 4,5:1. Dla istotnego elementu nietekstowego pierwszy i drugi spełniają próg 3:1. Nie zaokrąglamy wyniku w górę, aby uznać test za zaliczony. To liczby modelowe, nie pomiar rzeczywistej mapy H5P.

| Karta | Modelowy problem | Właściwe rozwiązanie |
|---|---|---|
| Q13 | Kolor napisu i kolor aktywnego pola mają tylko jeden wspólny zapis testu. | Rozdziel wymagania tekstowe i nietekstowe. |
| Q14 | Wynik 2,999:1 zaokrąglono do 3:1 dla potwierdzenia kryterium. | Nie zaokrąglaj progu w górę. |
| Q15 | Mapa oznacza decyzję wyłącznie zielenią lub czerwienią. | Zapewnij równoważny tekst lub symbol o jasnym znaczeniu. |
| Q16 | Kontrast kontrolowano tylko przed wyborem odpowiedzi. | Sprawdź również istotne stany i informację zwrotną. |
| Q17 | Nieaktywna dekoracja została oceniona jak przycisk. | Ustal funkcję elementu i zakres kryterium. |
| Q18 | Na podstawie jednego obliczenia ogłoszono pełną zgodność WCAG. | Oddziel wynik pojedynczej próby od całej oceny. |

Przygotuj pusty rejestr pilotażu z kolumnami: element, stan, barwy sąsiadujące, stosunek, kryterium, źródło pomiaru i wynik. Nie wpisuj fikcyjnych obliczeń jako wyników odtwarzacza. Oba H5P pozostają bez zmian, a rzeczywisty pilotaż nadal PENDING. Odsyłacze EN zweryfikowano 28.12.2026.


## Warsztat: nazwa dostępna, etykieta widoczna i stan interakcji

[WCAG 2.2, 2.5.3 – Label in Name](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html) dotyczy zgodności etykiety tekstowej widocznej w interfejsie z nazwą dostępną dla technologii asystujących. Jeżeli przycisk ma widoczny tekst, nazwa dostępna powinna go zawierać; ułatwia to posługiwanie się rozpoznawaniem mowy oraz czytnikami ekranu. Nie wszystkie znaczące elementy graficzne mają jednak widoczne etykiety tekstowe. [W3C – Name, Role, Value](https://www.w3.org/WAI/WCAG22/quickref/#name-role-value) opisuje odrębne wymagania dotyczące programowo rozpoznawalnych nazw, ról i wartości oraz informacji o zmianie stanu. Sam wpis w manifeście H5P nie jest dowodem, że odtwarzacz ujawnia je prawidłowo.

### Stacja E. Fikcyjne etykiety

Przygotuj makietę czterech przycisków mapy z widocznymi etykietami i hipotetycznymi nazwami dostępnymi. Karta A ma widoczny napis „Prawda” i nazwę „Prawda — otwórz opis”, B napis „Godność” i nazwę „Pokaż opis”, C symbol bez tekstowej etykiety, D napis „Odpowiedzialność” i nieustaloną nazwę. Uczestnik odróżnia przypadek poprawnego zawarcia etykiety od niespełnienia lub potrzeby dodatkowej weryfikacji. Nie uznaje symbolu bez tekstu za zwolniony z wymagań dotyczących nazwy dostępnej.

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| Q19 | Nazwa dostępna zawiera widoczną etykietę i dodatkowy kontekst. | Sprawdzić również rolę i działanie, nie odrzucać samego kontekstu. |
| Q20 | Nazwa dostępna nie zawiera widocznej etykiety. | Zarejestrować rozbieżność i zaplanować korektę. |
| Q21 | Graficzny symbol bez etykiety nie ma nazwy dostępnej. | Zweryfikować wymóg nazwy i funkcji; nie zakładać wyjątku. |
| Q22 | Przy otwarciu pola zmienia się wygląd, ale status jest nieustalony. | Sprawdzić, czy odpowiedni stan i zmiana są dostępne technologiom asystującym. |
| Q23 | Dwa przyciski noszą identyczne nazwy, ale otwierają różne treści. | Sprawdzić jednoznaczność i kontekst. |
| Q24 | Test przeprowadzono w makiecie, a nie odtwarzaczu. | Pozostawić rzeczywisty wynik PENDING. |

W przyszłym pilotażu należy osobno zanotować widoczną etykietę, nazwę odczytaną, rolę, stan, metodę interakcji i wynik dla każdego pola. Sprawdzić powrót z opisu, ponowienie i komunikaty po odpowiedzi. Nie wymaga to zbierania danych uczestników ani zmiany ocen. Oba pakiety zachowano bez zmian, a rzeczywisty test odtwarzacza nadal ma status PENDING. Źródła EN odczytano 28.12.2026.

## Warsztat: kolejność fokusu, wyjście z mapy i powrót do zadania

[WCAG 2.2, 2.4.3 – Focus Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html) wymaga, aby kolejność przemieszczania fokusu zachowywała znaczenie i możliwość obsługi. Nie musi być ona identyczna z rozmieszczeniem ikon na płaszczyźnie. Użytkownik powinien móc zrozumieć, w jakim miejscu znajduje się w ćwiczeniu i jak przejść dalej. [WCAG 2.1, 2.1.2 – No Keyboard Trap](https://www.w3.org/WAI/WCAG21/Understanding/no-keyboard-trap) dotyczy możliwości opuszczenia elementu za pomocą klawiatury. W oknie rzeczywiście modalnym utrzymanie fokusu wewnątrz może być właściwe, jeśli istnieje dostępny sposób zamknięcia; [WAI-ARIA APG, Dialog (Modal)](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) opisuje powrót fokusu do elementu otwierającego lub do logicznego kolejnego miejsca. Nie zakładamy, że każdy hotspot H5P używa właśnie dialogu modalnego; należy rozpoznać rzeczywiste zachowanie odtwarzacza.

### Stacja F. Scenariusz przejścia bez wskaźnika

Prowadzący przekazuje papierowy model czterech pól i przycisku „Dalej”. Uczestnik odczytuje planowaną kolejność, zaznacza otwarcie opisu i drogę powrotu. Druga osoba odgrywa fikcyjny rejestr zdarzeń: wejście, wybór, odczyt, zamknięcie, ponowienie. Nie rejestrujemy rzeczywistych danych uczestników ani nie twierdzimy, że makieta dowodzi działania H5P.

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| Q25 | Fokus przechodzi kolejno przez elementy niezależnie od ich logicznej funkcji. | Sprawdzić zachowanie sensu i możliwości wykonania zadania. |
| Q26 | W otwartym opisie nie można dotrzeć do funkcji wyjścia klawiaturą. | Zarejestrować podejrzenie pułapki klawiaturowej. |
| Q27 | Dialog zamknięto, ale fokus zniknął. | Zweryfikować logiczne odtworzenie miejsca pracy. |
| Q28 | Użytkownik przechodzi do następnego zadania, pomijając dostępne objaśnienie. | Sprawdzić, czy uzasadnienie było rzeczywiście dostępne do odczytu. |
| Q29 | Kolejność różni się od układu ikon, ale pozostaje logiczna. | Nie oceniać samej różnicy układu jako błędu. |
| Q30 | Test wykonano wyłącznie wskaźnikiem lub na kartce. | Oznaczyć brak próby klawiatury w odtwarzaczu. |

W przyszłym pilotażu wykonaj odrębne przejścia dla czterech pól mapy oraz dla pytań obu pakietów. Rejestruj faktyczny punkt fokusu przed i po działaniu, sposób wyjścia, możliwość cofnięcia i zaobserwowany wynik. Jeżeli w fikcyjnym modelu z czterech pól trzy pozwalają na powrót do właściwego miejsca, odsetek to 75%, nie wynik zgodności WCAG. Pojedyncza pułapka nadal wymaga naprawy. Oba H5P pozostają bez zmian, test odtwarzacza PENDING. Źródła EN odczytano 28.12.2026.


## Warsztat: informacja o błędzie wprowadzania danych a informacja dydaktyczna

[WCAG 2.2, 3.3.1 – Error Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html) odnosi się do automatycznie wykrytego błędu danych wejściowych. Osoba musi móc ustalić, które pole zawiera problem i na czym on polega, także bez postrzegania barwy. [WCAG 2.2, 3.3.3 – Error Suggestion](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html) dotyczy podania znanej metody poprawy, jeśli nie naruszałaby bezpieczeństwa lub celu treści. Nie należy utożsamiać błędu wprowadzenia danych z merytorycznie nietrafną odpowiedzią na pytanie. Przykładowo brak wyboru przed zatwierdzeniem to problem ukończenia formularza; wybranie odpowiedzi, która zawiera błąd rozumowania, jest częścią procesu uczenia się. Dobrze zaprojektowana informacja zwrotna po odpowiedzi wyjaśnia sens, ale nie musi ujawniać klucza przed jej zatwierdzeniem.

### Stacja G. Przejrzysty komunikat

Na papierowej makiecie quizu przygotuj trzy modelowe komunikaty: „Brak wyboru w pytaniu 3”, „Niepoprawne” oraz „Twoja odpowiedź utożsamia opinię z dowodem; sprawdź źródło twierdzenia”. Uczestnik odróżnia brak danych od odpowiedzi merytorycznie nietrafnej. Proponuje wersję, która jasno wskazuje problem, potrzebną czynność i miejsce powrotu do zadania. Nie zmieniamy treści prawidłowych odpowiedzi, zasad ponowienia ani punktacji.

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| Q31 | Brak odpowiedzi pokazano tylko czerwoną ramką. | Zapewnić tekst określający brak i miejsce. |
| Q32 | Komunikat „Błąd” nie wskazuje problemu ani pytania. | Określić problem i dostępną drogę korekty. |
| Q33 | Zasugerowano ujawnienie odpowiedzi przed wyborem. | Oddzielić pomoc w obsłudze od celu sprawdzania wiedzy. |
| Q34 | Informacja o zatwierdzeniu pojawia się bez zmiany fokusu. | Sprawdzić dostępność komunikatu również dla technologii asystujących. |
| Q35 | Poprawa jednego pola usuwa wcześniejsze odpowiedzi. | Zarejestrować nieoczekiwany skutek i potrzebę bezpiecznej korekty. |
| Q36 | Tekst zwrotny ocenia osobę zamiast rozumowania. | Przeformułować informację, wskazując przesłankę i możliwość poprawy. |

Podczas pilotażu w rzeczywistym odtwarzaczu odnotuj, czy wykrywa brak wyboru, czy informuje o jego miejscu oraz czy zachowuje pozostałe odpowiedzi. Oddziel wynik testu klawiaturą od wyniku czytnika ekranu. Jeżeli nie ma mechanizmu automatycznej walidacji danego pola, zapisz odmienny zakres kryterium, zamiast wymyślać błąd. Makieta nie zastępuje testu. Oba H5P pozostają bez zmian, pilotaż PENDING. Źródła W3C EN odczytano 28.12.2026.

## Pracownia syntezy — jawność decyzji i prywatność

[KKK 2488–2489](https://www.vatican.va/content/catechism/en/part_three/section_two/chapter_two/article_8/iv_respect_for_the_truth.html) rozróżnia obowiązek poszanowania prawdy i potrzebę dyskrecji. W [mapie dobra wspólnego](mapa_syntezy_dobro_wspolne.h5p) poszerzono dziewięć objaśnień. W fikcyjnym projekcie odnotowano 12 obiecanych świadczeń i dziewięć potwierdzonych realizacji. Udział wykonania wynosi 75%; w sprawozdaniu wskaż definicję mianownika i brak trzech potwierdzeń, bez publikowania prywatnych historii. Odróżnij korektę liczby od naprawy jej skutków. Wyjaśnij zasady pomocy bez żądania pochwał. Podaj odbiorcy prawdziwy, potrzebny zakres informacji, nie wymyślaj zastępczego uzasadnienia. Źródło odczytano 29.12.2026. Oceny i klucze bez zmian, pilotaż otwarty.
