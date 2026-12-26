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

## 7.11.6. Pracownia A: przekaz strukturyzowany, a nie odczyt całej dokumentacji

W sytuacji zmiany zespołu nadawca ma do dyspozycji szereg zapisów: historię objawów, wyniki, informacje o przygotowaniu do badań oraz plan dalszego postępowania. Celem przekazu nie jest mechaniczne odczytanie kolejnych stron. Trzeba ustalić, które fakty są potrzebne do bezpiecznego wykonania następnego zadania, a które szczegóły pozostają dostępne do sprawdzenia. W ćwiczeniu nie rozstrzygamy leczenia ani rozpoznania. Uczymy się informować o niepokojącej zmianie stanu i ustalać odpowiedzialność w ramach roli zawodowej.

AHRQ w programie TeamSTEPPS opisuje narzędzia SBAR, I-PASS i zamknięte pętle komunikacji [4]. SBAR pomaga uporządkować sytuację, tło, ocenę i rekomendację. W kursie osoba bez odpowiednich uprawnień nie przedstawia własnej diagnozy jako oceny klinicznej: przekazuje zaobserwowane fakty i potrzeby konsultacji. I-PASS obejmuje m.in. istotne informacje o stanie, podsumowanie, listę zadań, przewidywane trudności oraz podsumowanie przez odbiorcę. Narzędzia nie stanowią kodeksu polskiej dokumentacji medycznej. W placówce korzysta się z rzeczywiście obowiązującej procedury.

| Pole SBAR | Przykładowa treść fikcyjnej rozmowy |
|---|---|
| S – sytuacja | „W trakcie przygotowania do badania osoba zgłasza nagłe pogorszenie samopoczucia; potrzebna ocena właściwego zespołu.” |
| B – tło | „W dokumentacji jest rozpoznana choroba endokrynologiczna i plan przygotowania do badania, którego szczegóły wymagają sprawdzenia.” |
| A – ocena w granicach roli | „Zaobserwowałam zmianę stanu; nie ustalam przyczyny. Zgłoszenie ma pierwszeństwo przed badaniem planowym.” |
| R – następny krok | „Proszę o potwierdzenie odebrania informacji i ustalenie, kto przejmuje dalszą ocenę według procedury.” |

Prowadzący daje trzem uczestnikom role nadawcy, odbiorcy i obserwatora. Rozmowa odbywa się w ćwiczeniu bez użycia prawdziwych telefonów służbowych lub systemów dokumentacji. Odbiorca może przerwać w celu wyjaśnienia niejednoznacznego faktu. Nadawca nie powinien powtarzać całego wywiadu, jeśli właściwy odbiorca potrzebuje najpierw wiadomości alarmowej. Obserwator zapisuje kolejność i rozróżnia fakty, kwestie nieustalone oraz czynności rzeczywiście potwierdzone. Po dwóch minutach grupa odwraca role.

**Film źródłowy w języku angielskim:** [AHRQ – SBAR in Inpatient Medical Teams](https://www.ahrq.gov/teamstepps-program/resources/additional/sbar.html), materiał szkoleniowy z odtwarzaczem YouTube osadzonym na stronie instytucji. Przeczytaj opis i rozpoznaj, jakie elementy informacji należą do struktury SBAR. **Alternatywa tekstowa:** [przewodnik do omówienia filmu](https://www.ahrq.gov/sites/default/files/wysiwyg/teamstepps-program/video/sbar-inpatient-guide.pdf), zawierający pytania dydaktyczne. Materiały są dostępne u wydawcy; nie pobieramy nagrania, nie przypisujemy mu otwartej licencji bez potwierdzenia, nie potwierdzono odtwarzania w Moodle.

## 7.11.7. Pracownia B: przejście od odczytu do zamkniętej pętli

**Grafika źródłowa:** [AHRQ – Communication, Overview of Key Concepts and Tools](https://www.ahrq.gov/teamstepps-program/curriculum/communication/overview/index.html), sekcja dotycząca zamkniętej pętli komunikacji. Opis alternatywny: schemat przedstawia nadawcę przekazującego wiadomość, odbiorcę zwracającego informację o zrozumieniu i nadawcę potwierdzającego jej poprawność. Odbiór informacji nie jest równoznaczny z wykonaniem zadania. Autor/wydawca: Agency for Healthcare Research and Quality; język angielski, odsyłacz do oficjalnej strony, bez kopiowania grafiki. Zweryfikowano 26.12.2026; warunków redystrybucji konkretnej grafiki nie potwierdzono.

W pierwszej rundzie odbiorca ma powtórzyć trzy pola, które uczestnik prowadzący celowo może wypowiedzieć niejednoznacznie: nazwę oznaczenia, jednostkę i status raportu. W drugiej rundzie nadawca zadaje pytanie o przejęcie zadania. Gdy odbiorca odpowiada „rozumiem”, nie zapisujemy „sprawdzono wynik”. Gdy odpowiada „przyjmuję zadanie”, nie zapisujemy „wykonano”. Gdy w ćwiczeniu powie, że zakończył uzgodnioną czynność, dopiero wówczas zapisujemy rzeczywisty stan, uwzględniając źródło potwierdzenia.

| Stan | Dowód w symulacji | Czego nie wolno wnioskować |
|---|---|---|
| Zlecenie przygotowane | Zapis planu | Że zostało wysłane |
| Wiadomość wysłana | Ślad przekazu | Że właściwy odbiorca ją przeczytał |
| Odbiór potwierdzony | Odpowiedź odbiorcy | Że przejął ocenę kliniczną |
| Zadanie przejęte | Jednoznaczne ustalenie odpowiedzialności | Że czynność została wykonana |
| Działanie potwierdzone | Odpowiedni ślad wykonania | Że problem kliniczny został rozwiązany |

Każdy zespół przygotowuje jeden przypadek, w którym odpowiedź obala pierwotne założenie o statusie zadania. Na przykład wiadomość znajdowała się w folderze roboczym i nie została wysłana. Zamiast przypisać winę konkretnej osobie, należy zaktualizować stan i skorzystać z właściwej procedury. Przypominanie o zadaniu nie może zastępować pilnego zgłoszenia pogorszenia.

## 7.11.8. Pracownia C: pięć obliczeń kontrolnych

Poniższe arytmetyczne przykłady nie zawierają progów kwalifikacyjnych, schematów leczenia ani rzeczywistych danych. W celu sprawdzenia zgodności dokumentacji zachowujemy datę, jednostkę oraz oryginalną wersję raportu. Nie obliczamy dawek.

| Karta | Dane fikcyjne | Zadanie |
|---|---|---|
| E1 | Próbka pobrana 08:15; raport dostępny 09:05 | Oblicz odstęp między zdarzeniami |
| E2 | Raport poprawiony 11:10; potwierdzono odbiór 11:22 | Oblicz odstęp; nie utożsamiaj z czasem leczenia |
| E3 | W jednym raporcie 0,25 mg, w drugim 250 µg, hipotetyczna ta sama ilość masy | Porównaj jednostki, nie interpretuj klinicznie |
| E4 | 12 pozycji otwartych: potwierdzony odbiór 9, przejęto 7, wykonano 5 | Policz odrębne odsetki |
| E5 | Wynik pobrany 23:40, raport dostępny 00:25 kolejnego dnia | Uwzględnij zmianę daty |

Klucz: E1 = 50 minut; E2 = 12 minut; E3: 0,25 mg = 250 µg, o ile chodzi o tę samą wielkość fizyczną, natomiast porównywanie oznaczeń wymaga także zgodności metody i pozostałych jednostek; E4: odbiór 75%, przejęcie około 58,3%, wykonanie około 41,7% wszystkich pozycji; E5 = 45 minut. Żaden z tych ilorazów nie definiuje akceptowalnego czasu reakcji klinicznej. W szczególności nie czekamy, aż obliczenia wskażą zakończenie przydzielonego czasu, jeżeli pacjent jest w stanie nagłym.

## 7.11.9. Osiem przypadków endokrynologicznych: odczyt i odpowiedzialność

1. **Podejrzenie gwałtownego pogorszenia u osoby z rozpoznaną niewydolnością nadnerczy.** Przekaż właściwemu zespołowi zmianę stanu, znaną chorobę i dostępny plan postępowania; nie opóźniaj pomocy w celu znalezienia pełnego raportu i nie modyfikuj leków bez kompetencji.
2. **Laboratorium informuje o skorygowanym wyniku oznaczenia hormonalnego.** Sprawdź, do której próbki odnosi się korekta oraz kto widział poprzednią wersję. Przekaż korektę zgodnie z procedurą i odnotuj potwierdzenie.
3. **Po planowej konsultacji pozostaje nieodczytany raport.** Wskaż nazwę oczekiwanego badania, osobę odpowiedzialną za sprawdzenie i drogę eskalacji. Nie pozostawiaj pozornie zakończonego zadania.
4. **Dwa wyniki pochodzą z różnych metod i zawierają różne jednostki.** Nie formułuj trendu przed kontrolą porównywalności; zachowaj dane źródłowe i poproś o właściwą ocenę.
5. **Pacjent opisuje nagłe pogorszenie, lecz urządzenie nie zarejestrowało wartości.** Brak pomiaru nie wyklucza zagrożenia. Zgłoszenie objawów właściwemu zespołowi poprzedza próbę uzupełnienia zapisu.
6. **Podczas zmiany dyżuru rodzina zgłasza niepokojący nowy objaw.** Zapisz czas i źródło informacji, przekaż ją zgodnie z pilnością; nie zastępuj relacji rodziny własną hipotezą.
7. **Osoba prosi o wyjaśnienie sposobu otrzymania oczekiwanego wyniku po wypisie.** Ułatw uzyskanie zrozumiałej informacji od uprawnionego zespołu. Nie obiecuj terminu, którego placówka nie potwierdziła. Poproś o powtórzenie ustalonego sposobu kontaktu własnymi słowami.
8. **W rezultacie awarii systemu raporty nie są dostępne.** Zastosuj lokalną procedurę ciągłości pracy, oznacz dane nieznane i odnotuj rzeczywisty sposób przekazania. Nie wysyłaj raportu prywatnym kanałem niezatwierdzonym przez placówkę.

W każdej karcie określ: pierwszą informację do przekazania, dane wymagające sprawdzenia, odbiorcę i kryterium potwierdzenia działania. Obserwator ocenia poprawność rozróżnienia roli i danych oraz reagowania na zagrożenie. Nie wymaga samodzielnego rozpoznania przyczyn ani wskazania konkretnego leku.

## 7.11.10. Pracownia D: dostępna informacja dla osoby opuszczającej placówkę

Nie wszyscy uczestnicy mogą sprawdzić wynik w serwisie internetowym. W fikcyjnym zadaniu jedna osoba ma ograniczone możliwości obsługi telefonu, inna słabiej słyszy, jeszcze inna potrzebuje prostego komunikatu w innym języku. Zaproponuj właściwą, uzgodnioną drogę kontaktu zgodną z procedurą placówki. Nie przekazuj poufnych danych osobie towarzyszącej bez podstawy. Nie obiecuj wyniku przez e-mail lub komunikator na podstawie samego życzenia uczestnika.

Zaproponuj zdanie teach-back: „Chcę sprawdzić, czy dobrze wyjaśniłam sposób otrzymania informacji. Jak Pani opisze następny krok?”. W razie niezgodności popraw wyjaśnienie i ponownie sprawdź jego zrozumienie. Nie jest to egzamin sprawności intelektualnej osoby. Oceniamy jakość przekazu, nie inteligencję czy znajomość języka pacjenta.

### 7.11.10.1. 🗣️ Teach-back z udziałem tłumacza: autor wypowiedzi, zakres potwierdzenia i rola osoby wspierającej

**Cel pracowni.** Uczestnik odróżnia wypowiedź osoby od wypowiedzi tłumacza i osoby wspierającej, rozpoznaje różnicę między fizycznym przekazaniem informacji a sprawdzeniem jej zrozumienia, potrafi przeprowadzić ćwiczenie z powtórnym wyjaśnieniem i zanotować zakres potwierdzenia. Krótki dotychczasowy podrozdział o dostępnej informacji uzupełniamy konkretnym zadaniem wieloosobowym. W badaniu endokrynologicznym część wyników może być udostępniona później, a kontakt z zespołem odbywa się w kilku formach. Dlatego komunikat organizacyjny powinien zachować swoją treść przy przejściu między językami i uczestnikami. W warsztacie wyłącznie czytamy i redagujemy wymyślone karty, nie przekazujemy rzeczywistych wyników, nie wykonujemy rozmów z chorymi, nie ujawniamy danych, nie uzyskujemy zgody na postępowanie medyczne i nie ćwiczymy dawkowania ani interwencji. Jeżeli w rzeczywistej sytuacji występuje zagrożenie zdrowia, nie odkłada się odpowiedniej fachowej pomocy, żeby dokończyć zadanie komunikacyjne.

#### Teoria: przekaz, odwzorowanie znaczenia i samodzielna wypowiedź

Teach-back jest sposobem sprawdzenia, czy przekazana informacja została zrozumiana. Zamiast prosić osobę wyłącznie o odpowiedź „tak” lub „nie”, zespół prosi ją o opis własnymi słowami tego, co uzgodniono w danym, jasno wskazanym zakresie. Jeżeli odpowiedź ujawnia rozbieżność, ponownie wyjaśnia się informację, a potem sprawdza jeszcze raz. Nie jest to egzamin językowy, badanie zdolności intelektualnej ani test posłuszeństwa. AHRQ w materiałach dotyczących kompetencji zdrowotnych i bezpieczeństwa komunikacji przedstawia teach-back jako sposób oceny jakości wyjaśnienia i podkreśla potrzebę dostępnych form informacji [S1, S2].

W rozmowie przez tłumacza pojawia się dodatkowe rozróżnienie: ktoś może wypowiadać słowa w imieniu innej osoby, przekazując wyłącznie ich znaczenie, lub wyrażać własną opinię. Kiedy tłumacz przekazuje znaczenie samodzielnej odpowiedzi osoby, autorem tej odpowiedzi pozostaje osoba, nie tłumacz. Jeżeli natomiast tłumacz samodzielnie odpowiada na pytanie o to, co zrozumiała inna osoba, nie jest to dowód jej wypowiedzi. Warto mówić o rolach, a nie o konkretnych językach, akcentach lub pochodzeniu. Bariera może istnieć również w rozmowie po polsku, gdy język dokumentu jest zbyt złożony lub gdy forma przekazu nie odpowiada potrzebom osoby.

Tłumacz mający odpowiednie przygotowanie może ułatwiać wzajemne zrozumienie, wskazać niejasność terminu i pomóc zespołowi znaleźć bardziej zrozumiałe sformułowanie. Nie powinno się jednak przypisywać mu automatycznie rozstrzygnięcia klinicznego, autorstwa odpowiedzi ani zgody w imieniu osoby. Materiały AHRQ dotyczące bezpieczeństwa osób z ograniczoną znajomością dominującego języka [S2] oraz narzędzie z zakresu przejścia między placówką a domem [S3] podkreślają znaczenie profesjonalnego wsparcia językowego i zrozumiałych materiałów. Są to opracowania amerykańskie, nie wykładnia polskiego prawa; rzeczywiste zasady doboru kanału, upoważnień i poufności ustalają właściwe instytucje i uprawniony zespół.

Rola osoby towarzyszącej jest odrębnym zagadnieniem. Może zapewniać wsparcie emocjonalne lub organizacyjne, ale jej obecność nie oznacza automatycznej zgody na dostęp do informacji. Jeśli jej zadanie zostało właściwie uzgodnione, może wyjaśnić własnym zdaniem, na czym polega jej udział. Zapis ten pozostaje osobną odpowiedzią. Przykładowo „osoba wspierająca potrafi opisać godzinę kontaktu” nie jest równoznaczne z „osoba otrzymująca informację potrafi opisać godzinę kontaktu”. To rozróżnienie respektuje samodzielność i zapobiega domniemaniu, że ktoś nie może się komunikować tylko dlatego, że potrzebuje wsparcia językowego lub korzysta ze wspomagającej metody komunikacji.

W badaniu randomizowanym Griffeya i współautorów [S4] oceniono zrozumienie informacji podczas wypisu z amerykańskiego oddziału ratunkowego przez osoby z ograniczoną sprawnością w posługiwaniu się informacjami zdrowotnymi. Teach-back wiązał się z lepszym zrozumieniem części obszarów przekazu niż standardowe wyjaśnienie; nie wykazano zmiany zadowolenia ani subiektywnej oceny zrozumienia. Wynik nie dowodzi wszystkich późniejszych rezultatów zdrowotnych. Analiza błędów w tłumaczeniach Flores i współautorów [S5] w dwóch amerykańskich pediatrycznych oddziałach ratunkowych wskazuje, że jakość tłumaczenia i status tłumacza mogą mieć znaczenie dla bezpieczeństwa przekazu. Dobór szczegółowego modelu pracy w rzeczywistości wymaga kompetencji i miejscowej procedury. Nasz model nie imituje tłumaczenia specjalistycznego ani nie sprawdza biegłości językowej uczestnika.

| Status w karcie | Co wolno zapisać | Czego nie dopowiadać |
|---|---|---|
| Przekazano | Treść została dostarczona wskazanym kanałem | Że ją odczytano lub zrozumiano |
| Odpowiedziała osoba | Zapis jej odpowiedzi, także za pośrednictwem tłumacza | Że wyraziła zgodę na inny, nieomawiany zakres |
| Tłumacz przekazał odpowiedź | Kanał i rola tłumacza, jeśli autor wypowiedzi jest pewny | Że tłumacz jest autorem rozumienia lub decyzji |
| Osoba wspierająca wyjaśniła własną rolę | Jej własny, uzgodniony zakres | Że zastąpiła odpowiedź osoby |
| Rozbieżność | Element wymagający ponownego wyjaśnienia | Że osoba jest niezdolna do podejmowania decyzji |
| Brak odpowiedzi | Nie ustalono zrozumienia w danym zakresie | Że osoba odmówiła lub zgodziła się |

![Zespół przekazuje treść przez tłumacza, osoba odpowiada własnymi słowami, tłumacz przekazuje jej odpowiedź zespołowi. Osoba wspierająca może odpowiedzieć o własnej roli; karta odnotowuje autora, kanał, zakres i niewiadome.](materialy/7_11_10_1_autor_odpowiedzi_teachback.svg)

*Rysunek 7.11.10-A. Autorska infografika statyczna. Strzałki opisują drogę informacji; podpisy na kartach oznaczają rolę i autorstwo, nie uprawnienia zawodowe.*

```mermaid
flowchart TD
A["Przekaz organizacyjny od zespołu"] --> I["Tłumacz: przekaz znaczenia"]
I --> P["Osoba: odpowiedź własnymi słowami"]
P --> I2["Tłumacz: odwzorowanie odpowiedzi osoby"]
I2 --> Z["Zespół: porównanie znaczenia"]
Z -->|Rozbieżność| A
Z -->|Zgodność w sprawdzonym zakresie| R["Zapis zakresu i autora odpowiedzi"]
K["Osoba wspierająca"] --> S["Własna odpowiedź: osobne źródło"]
S --> R
```

Alternatywa tekstowa: zespół przekazuje informację organizacyjną przez tłumacza. Osoba odpowiada samodzielnie, a tłumacz oddaje jej wypowiedź zespołowi. Zespół porównuje znaczenie odpowiedzi z treścią ograniczoną do sprawdzanego elementu. Gdy stwierdza rozbieżność, ponownie wyjaśnia. Gdy uzyskuje zgodność, zapisuje zakres i autora. Odrębna wypowiedź osoby wspierającej nie jest odpowiedzią osoby otrzymującej informację.

#### 🧩 Przykład rozwiązany: trzy elementy kontaktu organizacyjnego, nie dane kliniczne

W fikcyjnej karcie K zespół zapisuje: (a) raport jest nadal nieudostępniony, (b) uzgodniono kontakt pisemny w dostępnym dla osoby kanale autoryzowanym w ramach modelu, (c) w razie niejasności osoba może zwrócić się do wskazanego punktu informacyjnego X. Nie podano terminu ukończenia raportu, nie ma żadnych wyników ani zaleceń klinicznych. Tłumacz modelowy reprezentuje przekaz między dwoma wymyślonymi językami. Wszyscy czytają karty zapisane po polsku; uczestnik nie ma obowiązku znać dodatkowego języka.

Zespół prosi: „Sprawdźmy, czy jasno wyjaśniliśmy sposób otrzymania informacji. Jak Pani/Pan własnymi słowami opisze status raportu, drogę kontaktu i możliwość zwrócenia się o wyjaśnienie?” Na pierwszej karcie odpowiedzi tłumacz odczytuje słowa osoby: „Raport jeszcze nie jest dostępny. Kiedy się pojawi, szukam go w uzgodnionym dostępnym kanale. Jeśli nie zrozumiem informacji, nie wiem, z kim mam się skontaktować”. To częściowe, rzetelne potwierdzenie, nie powód do oceniania osoby. Sprawdzono dwa elementy, trzeci pozostaje do wyjaśnienia. Prowadzący przekazuje krótszą wersję: „Punkt X odpowiada na pytania organizacyjne”. W drugim teach-back osoba odpowiada: „Gdy kontakt będzie niejasny, wiem, że w sprawie organizacyjnej mogę zwrócić się do punktu X”.

W tym momencie zapisujemy: „Osoba samodzielnie wyjaśniła status raportu, uzgodnioną drogę i możliwość zwrócenia się z pytaniem; odpowiedź przekazano przez tłumacza modelowego; w drugim obiegu uzupełniono trzeci element. Nie ustalano terminu raportu, nie udostępniono wyników i nie sprawdzano innych informacji”. W pierwszym obiegu nie potwierdzono wszystkich trzech elementów. W drugim osobno potwierdzono element c. Nie liczymy go jako powtórnego sprawdzenia a i b, których ponownie nie omawiano. Rozumiemy zakres na poziomie poszczególnych pól, a nie znak „wszystko omówione”.

| Element | Pierwszy obieg | Drugi obieg | Status modelowy |
|---|---|---|---|
| a: status raportu | zgodna wypowiedź osoby | nie powtarzano | sprawdzono w pierwszym |
| b: droga kontaktu | zgodna wypowiedź osoby | nie powtarzano | sprawdzono w pierwszym |
| c: punkt organizacyjny | nieustalony | zgodna wypowiedź osoby | sprawdzono w drugim |
| termin raportu | nie przekazano | nie omawiano | niedostępny, nie dopisywać |

Osoba wspierająca dodatkowo odpowiada: „Jeśli będzie trzeba, mogę pomóc znaleźć informację, zgodnie z uzgodnioną rolą w modelu”. To jej osobna wypowiedź, nie zastępuje odpowiedzi osoby i nie stanowi udzielenia prawa dostępu do raportu. Prowadzący zaznacza zakres udziału tak, aby nie pomylić pomocy organizacyjnej z udostępnianiem prywatnych danych.

#### ✏️ Stacja 1. Kto mówi, za kogo i w jakim zakresie?

Trzy role: Z — fikcyjny zespół, T — tłumacz modelowy, O — osoba otrzymująca informację. Czwarta rola W — osoba wspierająca, pojawia się tylko tam, gdzie model jawnie przewiduje jej udział. Obserwator otrzymuje sześć kart dialogu, zapisuje autorstwo odpowiedzi, kanał i zakres. Nie wpisuje realnych nazwisk, języków ani danych pacjentów.

| Karta | Dialog na papierze |
|---|---|
| A1 | O odpowiada własnymi słowami; T przekazuje dokładnie znaczenie tej odpowiedzi |
| A2 | T mówi „wydaje mi się, że O rozumie”, choć O nie odpowiedziała |
| A3 | W opisuje własną rolę w organizacji kontaktu, bez wypowiedzi O |
| A4 | W mówi „O wszystko zrozumiała”; nie odnotowano odpowiedzi O |
| A5 | T zgłasza niejasność słowa w pierwszym wyjaśnieniu; O odpowiada po doprecyzowaniu |
| A6 | O odpowiada przez zapis pisemny; T tłumaczy zapis, wskazano autora i zakres |

Zadanie: oznacz autora potwierdzonego znaczenia, sposób komunikacji oraz to, czego nie ustalono. Przedyskutuj A2 i A4: dlaczego zapewnienie osoby trzeciej różni się od odpowiedzi osoby, nawet gdy zapewnienie jest szczere? W A5 trzeba dodatkowo zachować fakt korekty terminu, nie uznać samego sprostowania tłumacza za potwierdzenie przez osobę. W A6 forma pisemna nie pomniejsza wartości autorstwa, jeśli przekaz jest rzeczywiście dostępny i jednoznaczny. Nie wolno w wyniku zadania oceniać zdolności osoby do podejmowania decyzji.

#### 🗂️ Stacja 2. Zamknięcie wyłącznie sprawdzanego pola

W tabeli B podano trzy elementy komunikatu organizacyjnego: S — status dokumentu, K — kanał kontaktu, P — punkt pytań. Uczestnik oznacza przy każdym polu jeden z trzech statusów: potwierdzono odpowiedź osoby, odpowiedź rozbieżna, brak sprawdzenia. Zapis dotyczy tylko fikcyjnej karty.

| Przebieg | S | K | P |
|---|---|---|---|
| B1 | „raport oczekujący”, zgodna wypowiedź | „pójdę do innego punktu”, rozbieżność | nie pytano |
| B2 (korekta K) | nie powtarzano | zgodna wypowiedź osoby | W opisuje własną rolę, O nie pytano |
| B3 (korekta P) | nie powtarzano | nie powtarzano | O wyjaśnia punkt pytań, T przekazuje jej słowa |

Uczestnik przygotowuje trzy linijki, po jednej dla każdej sesji, a potem zestawienie końcowe: które pole i kiedy sprawdzono, które poprawiono, które w tamtym czasie pozostawało otwarte. W B2 nie oznaczaj całego komunikatu jako sprawdzony; w B3 nie dopisuj terminu, którego nie ustalano. Obserwator prosi o przeczytanie odpowiedzi, a gdy słyszy „wszystko zostało powtórzone”, pyta, który przebieg potwierdza każde konkretne pole. W ten sposób uczymy się odróżniać wynik jednego teach-back od wyniku całego procesu komunikacji.

W drugiej turze dodaj kartę B4: „Sformułowanie o drodze K zmieniono po B3”. Nie jest to nowy teach-back o tej zmienionej informacji. Uczeń wpisuje „K po zmianie nie sprawdzono ponownie”, nie znaczy automatycznie, że poprzednie wyjaśnienie było błędne. Nie ocenia też skutków klinicznych ani uprawnień. Raport powinien pokazać, że nowe brzmienie i wcześniejsza wypowiedź dotyczą odmiennych stanów informacji.

#### 🧠 Stacja 3. Neutralne przeformułowanie zamiast egzaminowania

Rozdaj cztery kartoniki C. Każdy zawiera niekorzystne sformułowanie osoby przekazującej informację organizacyjną. Zastąp je otwartym, prostym pytaniem, bez sugerowania odpowiedzi i bez zawstydzania. Następnie odczytaj alternatywę w modelowej rozmowie z T, który ma tylko jedną funkcję: przekazać znaczenie odpowiedzi z karty O, a nie ją stworzyć.

| Karta | Sformułowanie wymagające poprawy |
|---|---|
| C1 | „Rozumie Pani, prawda?” |
| C2 | „Powtórz dokładnie mój tekst; inaczej nie zaliczyła Pani rozmowy.” |
| C3 | „Niech tłumacz powie, co Pani myśli.” |
| C4 | „Skoro osoba towarzysząca zna termin, Pani już nie trzeba pytać.” |

Wybierz dla każdej karty zakres, do którego nawiąże pytanie: status dokumentu, droga kontaktu, możliwość zadania pytania, własna uzgodniona rola. Prowadzący wręcza następnie fikcyjne odpowiedzi: „nie wiem”, „nie mogę odczytać tego tekstu”, „potrzebuję innej formy”, „wiem, gdzie znaleźć uzgodnioną informację”. Nie przypisujemy odpowiedziom automatycznych kodów zgody lub odmowy. Uczestnik potrafi zaproponować ponowne, krótsze wyjaśnienie organizacyjne w formie dostępnej dla osoby, a jeśli dostępna forma nie jest w modelu ustalona, zapisuje niewiadomą. Nie wybiera zewnętrznego tłumacza, komunikatora ani usługi bez upoważnienia właściwego zespołu.

#### 📝 Stacja 4. Ocena gotowej notatki i zakres danych

Fikcyjna notatka brzmi: „Tłumacz potwierdził zrozumienie wszystkich zaleceń. Osoba towarzysząca wszystko przyjęła. Dokument gotowy. Nie ma już dalszych pytań”. Tymczasem karta źródłowa D ujawnia: dokument oczekuje; O samodzielnie wyjaśniła tylko kanał kontaktu w przekazie przez T; osoba wspierająca opisała tylko własną rolę; nie omówiono punktu pytań, a data ukończenia nie została podana. Uczestnik wykreśla z notatki cztery twierdzenia niewynikające ze źródła i przygotowuje poprawną wersję.

W parze sprawdźcie, czy każde zdanie można przypisać konkretnej karcie. Oddziel „brak pytań w danym momencie” od „osoba nie ma żadnych pytań”, ponieważ w modelu tego nie ustalono. Oznacz niewiadome organizacyjne, nie rozstrzygaj klinicznej pilności na podstawie dostępności dokumentu. Uzasadnij, dlaczego samo potwierdzenie zrozumienia drogi kontaktu nie jest zgodą na przesłanie dokumentu osobie towarzyszącej. Karta powinna mieć minimalny zakres i nie zawierać informacji, które nie służą opisywanemu ćwiczeniu. Nie wymaga się od kursanta przekazywania realnych danych.

#### ✅ Klucz odpowiedzi

- A1: autorem O, T pośredniczy; sprawdzony wyłącznie zakres jej odpowiedzi. A2: wypowiedź T o przekonaniu T, nie odpowiedź O. A3: własny zakres W, status O nieustalony. A4: opinia W, nie ma bezpośrednio lub pośrednio przekazanej odpowiedzi O. A5: T wskazał problem z terminem, po korekcie odpowiedź O stanowi właściwe źródło sprawdzenia w konkretnym zakresie. A6: O jest autorem, przekaz pisemny i tłumaczenie są kanałami.
- B1: S potwierdzono, K rozbieżny, P nie sprawdzano. B2: S zachowuje status z B1, K po korekcie potwierdzono, P nadal nie potwierdzono przez O. B3: P potwierdzono przez O, wcześniejszych pól nie powtarzano; zestaw obejmuje różne sesje. B4: zmienionego K nie sprawdzono; nie wolno przenosić automatycznie wcześniejszego potwierdzenia na nową treść.
- C1: „Jak własnymi słowami opisze Pani/Pan ustalony kanał kontaktu?”. C2: „Chcę sprawdzić, czy jasno to wyjaśniłem. Jak można uzyskać informację według tej karty?”. C3: „Co oznacza dla Pani/Pana zapis o punkcie X? Proszę przekazać odpowiedź przez tłumacza w dostępny sposób”. C4: „Czy możemy osobno omówić Pani/Pana własny sposób kontaktu i rolę osoby wspierającej?”. Odpowiedzi „nie wiem” lub „potrzebuję innej formy” nie stanowią dowodu braku kompetencji ani zgody na inną czynność.
- D: „Dokument oczekuje. O własnymi słowami wyjaśniła kanał kontaktu, odpowiedź przekazał T. W opisała własną rolę. Punkt pytań i data ukończenia pozostają nieustalone w tym zapisie.” Nie wolno napisać „dokument gotowy”, „wszyscy zrozumieli wszystko”, „nie ma pytań” ani przypisać autorstwa W lub T osobie O. Nie ustalono faktycznego wykonania ani zgody na dalsze czynności.

| Rubryka | 0 pkt | 1 pkt | 2 pkt |
|---|---|---|---|
| Autorstwo | przypisuje cudzą odpowiedź O | częściowo | prawidłowo rozróżnia role |
| Zakres potwierdzeń | wszystko/nie wszystko | pojedyncze pola | pola, sesje i nieustalone |
| Korekta | pomija ponowne wyjaśnienie | częściowo | zachowuje zmianę i nowe sprawdzenie |
| Język | pytanie zamknięte lub zawstydzające | częściowo dostępny | otwarty, neutralny i jasny |
| Notatka | dopisane fakty | część źródeł | wszystkie fakty i ograniczenia |
| Bezpieczeństwo | narusza poufność lub opóźnia pomoc | częściowe granice | respektuje autonomię i pilność |

Punkty są informacją zwrotną w nauce. Błędem krytycznym jest przejęcie decyzji klinicznej, opóźnienie fachowej pomocy, dopisanie zgody lub przekazanie danych do nieuprawnionej osoby. Ćwiczenie nie certyfikuje tłumaczy ani personelu.

#### 🎞️ Scenariusz H5P — NIEOPERACYJNA SPECYFIKACJA

Rzeczywista autorska grafika SVG jest statyczna. Nie zweryfikowano kompatybilnego bogatego wzorca H5P dla tej pracowni, dlatego storyboard nie jest działającym pakietem ani przetestowaną animacją. Docelowe karty mają czytelne podpisy, osobne pola autorstwa, drogi przekazu i znaczenia. Na telefonie układają się kolejno pionowo, bez automatycznego odtwarzania i bez wymagania przesuwania elementów.

1. „Kto przekazuje?” Odkryj kartę Z i T; działanie: wskaż, czy tłumacz jest autorem treści. Feedback: przekazuje znaczenie, nie zastępuje właściwego źródła.
2. „Kto odpowiada?” Odsłoń odpowiedź O przekazaną przez T. Działanie: wybierz autora i kanał. Błędna ścieżka przywraca podpisy ról, prawidłowa odsłania pole notatki.
3. „Wsparcie”: pokaż dodatkową odpowiedź W o własnej roli. Działanie: zdecyduj, czy ta odpowiedź potwierdza zrozumienie O. Feedback: nie, to osobny zakres.
4. „Sprawdź pole”: ujawnij tabelę B1, następnie B2 i B3 na żądanie. Działanie: oznacz K i P; informacja zwrotna pokazuje, czego nie sprawdzono w poszczególnych sesjach.
5. „Napisz opis”: uczestnik samodzielnie poprawia D, odsłania klucz dopiero po próbie. Wariant tekstowy zawiera wszystkie karty.

Przyciski z opisami, opcja poprzedniego/następnego stanu, brak migotania, znaczenia niezależne od koloru, dostępny opis alternatywny i pełna wersja papierowa. Nie deklarujemy dostępności technicznej, której nie przetestowano. Nie wykonano importu.

#### Źródła i odsyłacze multimedialne

- [S1] AHRQ TeamSTEPPS, *Tool: Teach-Back*, https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/teachback.html . Oficjalny opis sprawdzania zrozumienia i powtórnego wyjaśnienia.
- [S2] AHRQ, *Improving Patient Safety Systems for Patients With Limited English Proficiency: A Guide for Hospitals*, rozdział 2: https://www.ahrq.gov/health-literacy/professional-training/lepguide/chapter2.html .
- [S3] AHRQ, *Tool 4: How To Deliver the Re-Engineered Discharge to Diverse Populations*, https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/redtool4.html . Organizacja bezpiecznej komunikacji, nie polskie zasady prawne.
- [S4] Griffey i wsp., randomizowane badanie zrozumienia informacji podczas wypisu, 2015: https://pubmed.ncbi.nlm.nih.gov/26617669/ .
- [S5] Flores i wsp., *Errors of medical interpretation and their potential clinical consequences*, 2012: https://pubmed.ncbi.nlm.nih.gov/22424655/ . Analiza błędów przekazu w określonym środowisku, nie uniwersalne wskaźniki.

Publiczne multimedia, metadane sprawdzono 26.12.2026; nie odtwarzano materiałów, nie sprawdzano licencji i napisów, nie pobierano chronionych treści. Niektóre przykłady dotyczą klinicznych czynności: uczymy się wyłącznie organizacji komunikacji, nie tych czynności.

| Materiał | Autor/instytucja, rok, język | Link i ograniczenie |
|---|---|---|
| Edukacja pacjenta i sprawdzenie zrozumienia zaleceń (teach-back, health literacy) | Małgorzata Wywrot, ok. 2026, PL | https://www.youtube.com/watch?v=k9dFOtBapfY — język i komunikacja |
| Teach-Back Strategy: Video | AHRQ, Kelly Smith, ok. 2017, EN | https://www.ahrq.gov/patient-safety/reports/engage/interventions/teachback-video.html — publiczny materiał instytucjonalny |
| Using professional interpreters with teach-back | zespół Teach-back Australia, Andrew Murray i inni, strona ok. 2023, opis EN | https://teachback.org/teach-back-standalone-videos/ — materiał 10, formy przekazu |
| What Is Teach-Back? | Connie Davis, Centre for Collaboration, Motivation, and Innovation, ok. 2016, EN | https://www.youtube.com/watch?v=bzpJJYF_tKY — znaczenie własnej odpowiedzi |

Zadania można wykonać bez odtwarzania nagrań. Autorskie tabele, diagramy i tekst dostarczają wszystkich wymaganych informacji. Przed użyciem w kursie wymagana recenzja specjalisty bezpieczeństwa komunikacji i odpowiedniego lekarza.


## 7.11.11. Podsumowanie i projekt interaktywny

Zadanie końcowe: opracuj cztery fikcyjne karty przekazu na podstawie stacji i zaznacz w każdej, co pozostaje otwarte. Rubryka obejmuje 0–4 punkty za poprawność faktów i jednostek, 0–4 za priorytet bezpieczeństwa, 0–4 za identyfikację odbiorcy, 0–4 za rozróżnienie stanów zadania i 0–4 za dostępność komunikacji. Błędem krytycznym jest opóźnienie pilnej pomocy, dopisanie nieistniejącego wyniku lub potwierdzenie niewykonanego działania. Wysoka punktacja z pozostałych kryteriów nie kompensuje tych uchybień.

**Projekt H5P (tekstowy, nie pakiet):** osiem pytań opartych na przypadkach z 7.11.9, trzy możliwości wyboru następnego kroku. Przykład: „Odbiorca prawidłowo powtórzył treść, lecz nie przejął zadania. Co zapisujesz?”. Prawidłowa odpowiedź: odbiór i zrozumienie potwierdzone, odpowiedzialność nadal do ustalenia. Odpowiedź „zadanie zamknięte” myli dwa różne stany. Kolejne pytania powinny odróżniać wynik oczekiwany, skorygowany, nieporównywalny i brak pomiaru. Przed tworzeniem ćwiczenia w Moodle należy sprawdzić dostępność klawiaturową, poprawność informacji zwrotnej oraz zgodność terminologii z placówką.


## 7.11.12. Pracownia E: zgodność listy leków i suplementów przy przekazie

Przejście między zespołami jest okazją do wykrycia rozbieżności w informacjach o stosowanych preparatach. Lista przepisana z dawnego dokumentu nie musi opisywać tego, co osoba rzeczywiście stosuje obecnie. Z kolei deklaracja pacjenta nie jest tożsama z potwierdzeniem aktualnego zlecenia. W raporcie WHO [Medication safety in transitions of care](https://www.who.int/publications/i/item/WHO-UHC-SDS-2019.9) podkreślono potrzebę uporządkowanych działań, jakości informacji i współpracy z pacjentami. W warsztacie nie uzgadniamy decyzji terapeutycznych, lecz dokumentujemy różnice i przekazujemy je osobie uprawnionej do rozstrzygnięcia.

Uczestnicy otrzymują trzy fikcyjne karty: listę ze skierowania, relację pacjenta oraz nowszy plan specjalistyczny. Nazwy preparatów są oznaczone literami, żaden przykład nie zawiera dawkowania. Każda karta ma datę oraz autora lub źródło. Zadaniem jest zidentyfikowanie zgodności, niewiadomych i rozbieżności. Nie wolno usunąć rozbieżnej pozycji tylko po to, aby dwie listy pasowały do siebie.

| Karta | Skierowanie | Relacja pacjenta | Następna czynność w symulacji |
|---|---|---|---|
| A | Preparat A | Pacjent potwierdza stosowanie | Zatrzymać oba źródła i przekazać do oceny |
| B | Preparat B | Pacjent nie jest pewien aktualności | Zaznaczyć niewiadomą, nie deklarować odstawienia |
| C | Brak wpisu | Pacjent wymienia suplement C | Udokumentować relację i przekazać informację zespołowi |
| D | Preparat D w dawnej liście | Nowszy dokument zawiera odmienny plan | Przekazać rozbieżność do wyjaśnienia |

Podczas omawiania karty C zwróć uwagę na informacje o suplementach, również tych przyjmowanych bez recepty. FDA opisuje możliwość zakłócenia wyników niektórych badań laboratoryjnych przez biotynę. Nie oznacza to, że każdy wynik jest błędny ani że suplement trzeba samodzielnie odstawić. W konkretnej sytuacji osoba uprawniona ustala znaczenie preparatu, metodę oznaczenia oraz dalsze postępowanie. Źródło: [FDA — Biotin Interference with Troponin Lab Tests](https://www.fda.gov/medical-devices/in-vitro-diagnostics/biotin-interference-troponin-lab-tests-assays-subject-biotin-interference); strona dotyczy między innymi oznaczeń troponiny, dlatego nie należy przenosić wymienionych tam testów automatycznie na oznaczenia hormonalne.

Przećwicz trzyczęściowy zapis: co wynika z każdego źródła, co pozostało nierozstrzygnięte, komu zgłoszono problem. W przypadku stanu nagłego nie zatrzymuj przekazu w celu porównania wszystkich kart. Zgłoszenie bezpośrednio zaobserwowanego stanu ma pierwszeństwo, a dane o lekach przekazujemy w miarę dostępności zgodnie z procedurą.

## 7.11.13. Pracownia F: informacja o przygotowaniu do badania

W ćwiczeniu nie wykonuje się żadnego badania ani nie modyfikuje zachowania żywieniowego kursantów. Pacjent otrzymał fikcyjne zaproszenie na badanie planowe, ale nie jest pewien, czy obowiązują go konkretne warunki przygotowania. Recepcja przekazała termin, a w dokumentacji widnieje osobna instrukcja wymagająca sprawdzenia. Uczestnik identyfikuje dokument obowiązujący w danej sytuacji, nie ustala sam czasu postu, nie zaleca pominięcia leków. Jeżeli instrukcja jest nieczytelna albo sprzeczna, kieruje pytanie do odpowiedzialnego zespołu.

AHRQ w [Health Literacy Universal Precautions Toolkit, wyd. 3, narzędzie 5](https://www.ahrq.gov/health-literacy/improve/precautions/tool5.html) omawia sprawdzanie zrozumienia także w organizacji kolejnych wizyt. **Ilustracja źródłowa:** [schemat metody teach-back w podręczniku AHRQ](https://www.ahrq.gov/sites/default/files/wysiwyg/health-literacy/3rd-edition-toolkit/health-literacy-toolkit-third-edition.pdf), opis wersji trzeciej. **Opis alternatywny:** proces obejmuje przekaz krótkiej informacji, odtworzenie własnymi słowami oraz zmianę sposobu objaśnienia, jeśli zrozumienie jest niepełne. Odsyłacz do oficjalnej publikacji w języku angielskim, bez kopiowania grafiki; warunków redystrybucji konkretnej ilustracji nie potwierdzono.

Przygotuj fikcyjną rozmowę, w której pierwsza instrukcja jest zbyt ogólna. Odbiorca może odpowiedzieć, że nie wie, do kogo się zwrócić. Nie traktuj takiej odpowiedzi jako nieprzestrzegania zaleceń. Wyjaśnij części organizacyjne, a kwestie kliniczne pozostaw właściwemu specjaliście. Na koniec poproś o opis następnego kroku własnymi słowami. Zapisz, czy wiadomo, do kogo skierować pytanie i kiedy oczekuje się odpowiedzi, ale nie deklaruj zakończenia konsultacji, gdy jej jeszcze nie wykonano.

### Kontrola jakości przekazów

Zespół analizuje dziesięć fikcyjnych przypadków. W ośmiu potwierdzono odbiór wiadomości, w sześciu przejęto zadanie, w czterech potwierdzono wykonanie. Uczestnicy obliczają trzy osobne wskaźniki: 80%, 60% i 40% wszystkich przypadków. Wskaźnik wykonania wśród przejętych zadań wynosi 4/6, około 66,7%; nie jest to 40%. Każdy wskaźnik wymaga podania mianownika i definicji stanu. W przypadku zaległych czynności nie należy tworzyć sztucznych potwierdzeń, aby osiągnąć pożądany wynik. Dane to pomoc w uczeniu się procedury, nie ocena bezpieczeństwa prawdziwej placówki.

[Bank ośmiu pytań GIFT](question-bank/7_11.gift) stanowi tekstową wersję sprawdzianu. Uczestnik powinien potrafić nazwać brakujące dane i właściwy sposób przekazu, nawet gdy nie może postawić rozpoznania. H5P pozostaje projektem do późniejszego przygotowania i testów.

## Bibliografia

1. Ministerstwo Zdrowia. System Państwowe Ratownictwo Medyczne [Internet; cyt. 4 gru 2026]. [Zasady wezwania pomocy w Polsce](https://www.gov.pl/web/zdrowie/system-panstwowe-ratownictwo-medyczne).
2. Agency for Healthcare Research and Quality. Inpatient-to-Outpatient Transitions [Internet; cyt. 4 gru 2026]. [Przegląd bezpieczeństwa przekazu](https://www.ahrq.gov/diagnostic-safety/resources/issue-briefs/dxsafety-care-transitions5.html).
3. Agency for Healthcare Research and Quality. TeamSTEPPS: Check-Back (or Repeat-Back) [Internet; cyt. 4 gru 2026]. [Instrukcja metody](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html).

4. AHRQ. [Communication: Overview of Key Concepts and Tools](https://www.ahrq.gov/teamstepps-program/curriculum/communication/overview/index.html); [SBAR in Inpatient Medical Teams](https://www.ahrq.gov/teamstepps-program/resources/additional/sbar.html). Dostęp 26.12.2026. Narzędzia szkoleniowe w kontekście amerykańskim.
5. WHO. [Medication safety in transitions of care](https://www.who.int/publications/i/item/WHO-UHC-SDS-2019.9). 2019.
6. FDA. [Biotin interference with troponin lab tests](https://www.fda.gov/medical-devices/in-vitro-diagnostics/biotin-interference-troponin-lab-tests-assays-subject-biotin-interference). Dostęp 26.12.2026.
7. AHRQ. [Health Literacy Universal Precautions Toolkit: Use the Teach-Back Method](https://www.ahrq.gov/health-literacy/improve/precautions/tool5.html). Wyd. 3. Dostęp 26.12.2026.
