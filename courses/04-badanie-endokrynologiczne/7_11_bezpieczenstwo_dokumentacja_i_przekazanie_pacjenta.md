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


## 7.11.14. 🧭 Mapa zasięgu sprostowania: wersja źródłowa, zależne dokumenty i potwierdzony odczyt

**Cel:** uczestnik potrafi prześledzić, do których elementów dokumentacji odnosi się fikcyjne sprostowanie raportu, wskazać różnicę między korektą jednego pola a zastąpieniem całego dokumentu oraz udokumentować, jakie kolejne osoby rzeczywiście potwierdziły odczyt właściwej wersji. Nie interpretuje wyników, nie określa klinicznych skutków sprostowania ani postępowania. Pracuje nad wymyślonym obiegiem kartek zawierających oznaczenia literowe, nie prawdziwy dokument medyczny. Zapis nie stanowi rzeczywistej procedury placówki. Warsztat trwa około 90 minut, z czego nie mniej niż 60 minut przeznacza się na rozwiązanie przykładu, cztery stacje i wykonanie mapy zależności.

### A. Teoria: co jest sprostowane, a co zależy od sprostowanego pola?

W dokumentacji pojedyncza informacja może wystąpić w kilku postaciach. Raport źródłowy, notatka robocza, cytat w przekazie i zestawienie zbiorcze mogą odwoływać się do tego samego zdarzenia, ale niekoniecznie tej samej wersji dokumentu ani tego samego pola. W przypadku korekty samo posiadanie najnowszego raportu nie oznacza, że wszystkie dokumenty pochodne zostały odpowiednio oznaczone lub odczytane. Trzeba odróżnić aktualizację źródła od aktualizacji wiedzy osób, które korzystały z jego wcześniejszej wersji. Badania jakości procesów laboratoryjnych wskazują, że monitorowanie sprostowań i śladów przekazu może ujawniać luki w obiegu informacji [8–10].

Wyobraź sobie, że zbiór R zawiera dwa pola A i B. Pole A zostaje skorygowane, a pole B pozostaje bez zmian. Notatka N przytacza A, a zestawienie Z przytacza wyłącznie B. W takim modelu związek N ze sprostowaniem jest inny niż związek Z. Nie rozstrzygamy, czy zmiana A ma znaczenie kliniczne: uczymy się tylko identyfikować jej zakres i wskazywać, które dokumenty wykorzystały wskazane pole. Dodatkowo musimy wiedzieć, czy kopia K przytaczała N w całości, czy tylko pewien fragment, oraz czy znamy jej odbiorców. Zależność od wcześniejszej wersji może być bezpośrednia lub pośrednia.

| Pojęcie | Co oznacza w ćwiczeniu | Błąd w rozumowaniu |
| --- | --- | --- |
| Tożsamość zdarzenia | Którego umownego raportu dotyczy wpis | Uznanie nowej wersji za nowe zdarzenie |
| Wersja źródła | Które wydanie danego raportu jest przedmiotem odwołania | Uznanie samego identyfikatora za dowód aktualności |
| Zakres korekty | Które pola zostały jawnie zmienione, zastąpione lub wycofane | Automatyczne anulowanie wszystkich pól |
| Zależność dokumentu | Której wersji i których pól użyto | Wnioskowanie o treści kopii z samej jej nazwy |
| Potwierdzony odczyt | Udokumentowana informacja dotycząca konkretnej wersji i odbiorcy | Zapis „wszyscy wiedzą” po wysłaniu wiadomości |
| Wykonanie późniejszej czynności | Odrębny ślad tego, co uzgodniono i rzeczywiście wykonano | Utożsamianie poprawnego odczytu z zakończeniem sprawy |

Trzy sytuacje wymagają szczególnie uważnego rozdzielenia. Pierwsza to korekta jednego pola przy niezmienionych innych polach. Druga to zastąpienie całego dokumentu, kiedy autor wskazuje, że poprzednie wydanie już nie stanowi aktualnego raportu. Trzecia to odwołanie wynikające z błędnego przypisania dokumentu, przy którym nie wolno podtrzymywać wcześniejszego powiązania tylko dlatego, że inne pola nadal się zgadzają. Kursant nie dokonuje żadnego z tych działań w prawdziwym systemie. Rozpoznaje w fikcyjnym modelu, co jawnie potwierdzono.

Jeżeli dokument N ma charakter historyczny, późniejsze sprostowanie nie oznacza, że trzeba usunąć fakt jego wcześniejszego istnienia. Historia opisuje, którą informacją dysponowano w określonym momencie. Stan aktualny może być inny. W modelu zapis historyczny i aktualny odczyt to dwie różne płaszczyzny. Ceną zacierania historii jest utrata możliwości ustalenia, kiedy i z jakiego źródła powzięto daną informację. Właściwe reguły dokumentacji i dostępu w rzeczywistej placówce należą do kompetentnych osób i jej zatwierdzonych procedur; poniższe stacje nie rozstrzygają wymagań prawnych.

### B. Infografika w trzech stanach: od publikacji do sprawdzenia zasięgu

**Stan 1 — przed korektą.**

```mermaid
flowchart LR
 A["Raport R v1<br/>pola A i B"] --> C["Notatka N<br/>użyła pola A"]
 A --> D["Zestawienie Z<br/>użyło pola B"]
 C --> E["Kopia K<br/>pochodzi z N"]
```

**Podpis i alt 1:** raport R v1 zawiera pola A i B. Notatka N zależy od A, zestawienie Z od B, kopia K od N. Zaczynamy od mapy udokumentowanych zależności, nie od listy osób, które mogły otrzymać wynik.

**Stan 2 — ujawniono sprostowanie.**

```mermaid
flowchart LR
 A["R v1: historia"] --> B["R v2: korekta tylko A"]
 A --> C["N: zależy od A v1"]
 A --> D["Z: zależy od B v1"]
 C --> E["K: kopia N"]
 B --> F["Odkryj zakres korekty"]
 F --> C
 F --> E
```

**Podpis i alt 2:** R v2 zmienia tylko pole A. Wersja v1 zostaje na mapie jako historia. N ma zależność bezpośrednią od A, K pośrednią przez N; Z przytacza B, którego korekta nie obejmuje. Strzałki nie oznaczają wykonania kontaktu, lecz obszar sprawdzanego zakresu.

**Stan 3 — zweryfikowano jedną gałąź, druga jest otwarta.**

```mermaid
flowchart LR
 A["R v2: aktualne źródło"] --> C["N: potwierdzono ponowny odczyt"]
 C --> E["K: status nieustalony"]
 A --> D["Z: B nie zmieniono"]
 E --> F["Brak dowodu zamknięcia całej sieci"]
```

**Podpis i alt 3:** ponowny odczyt właściwej wersji przez osobę odpowiedzialną za N potwierdzono; odczytu u odbiorcy kopii K nie potwierdzono. Z dotyczy niezmienionego B. Nie ma podstaw do zamknięcia całej sieci zależności. Trzy diagramy są autorskimi statycznymi stanami graficznymi. Nie jest to działająca animacja ani schemat informatyczny rzeczywistej placówki.

### C. ✍️ Rozwiązany przykład: dwie kartki R, trzy zależne dokumenty

Wymienione dokumenty zawierają wyłącznie fikcyjne etykiety, nie wyniki badań klinicznych. A jest polem kodu opisu, B polem kodu kategorii organizacyjnej. A w wersji pierwszej ma symbol M, w drugiej N. B w obu wersjach pozostaje symbolem T. Wszystkie chwile Q1–Q5 są uporządkowanymi znacznikami kursowej osi czasu, a nie zalecanym czasem reakcji.

| Dokument | Chwila wpisu | Zależność | Stan po Q5 |
| --- | --- | --- | --- |
| R v1 | Q1 | A = M, B = T | Wersja historyczna |
| N1 | Q2 | przytacza A z R v1 | Ustalono autora i zależność |
| Z1 | Q2 | przytacza B z R v1 | Nie używa A |
| K1 | Q3 | kopia całej N1 | Potwierdzono wysłanie, nie odczyt |
| R v2 | Q4 | korekta A z M na N, bez zmiany B | Udokumentowane sprostowanie |
| O1 | Q5 | potwierdzenie odczytu R v2 przez autora N1 | Brak informacji o K1 |

**Krok 1.** Ustal jedno zdarzenie i dwie wersje źródłowe. R v1 i R v2 dotyczą tego samego umownego raportu. Nie licz ich jako dwóch badań. Zapis „v2” nie oznacza, że w rzeczywistym badaniu wykonano nowe oznaczenie.

**Krok 2.** Rozpoznaj pole objęte zmianą. Z treści R v2 wynika, że zmieniło się A. Nie ma podstaw do przypisywania zmiany B. Nie wiemy, jakie znaczenie miałaby korekta w realnym kontekście, ponieważ kartki nie zawierają żadnych danych klinicznych.

**Krok 3.** Wskaż jawne zależności. N1 cytuje A ze starego źródła. K1 dziedziczy tę informację za pośrednictwem N1. Z1 cytuje wyłącznie B, które się nie zmieniło. W przypadku Z1 można opisać brak zmiany dotyczącego go pola, ale nie przypisuje to automatycznie nowego odczytu przez jego autora.

**Krok 4.** Oddziel zakres i stan odczytu. O1 jest informacją o ponownym odczycie źródła przez autora N1, nie dowodem, że K1 otrzymał sprostowanie lub że odbiorca K1 potwierdził treść. Nie ma też na kartkach potwierdzenia aktualizacji N1 jako odrębnej notatki. Są to osobne czynności i osobne dowody. Status całej sieci pozostaje niepełny.

**Krok 5.** Sformułuj notatkę organizacyjną: „R v2 zastąpił A = M wartością N; B = T bez zmiany. N1 przytoczył A z v1, a K1 jest jego kopią. Z1 wykorzystuje wyłącznie niezmienione B. Potwierdzono odczyt v2 przez autora N1; nie udokumentowano aktualizacji N1 ani potwierdzenia odczytu przez odbiorcę K1”. To opis stanu w ćwiczeniu, a nie decyzja kliniczna.

**Krok 6.** Zauważ granicę odpowiedzialności. Jeżeli w fikcyjnym materiale pojawia się wyraźny komunikat o nagłym zagrożeniu wymagającym niezwłocznej fachowej pomocy, dokończenie mapy zostaje przerwane. Nie trzeba obliczyć zasięgu starego pola, zanim fachowa pomoc uzyska pierwszeństwo. Żaden wynik warsztatu nie ustanawia zasad postępowania medycznego.

### D. 🧩 Samodzielna praktyka na czterech stacjach

**Stacja 1. Mapa bezpośrednich i pośrednich zależności.**

Raport P ma pola X, Y, Z. W v2 skorygowano wyłącznie X, a Y i Z pozostają bez zmian. Dokumenty pochodne powstały przed sprostowaniem.

| Dokument | Wykorzystana informacja |
| --- | --- |
| D1 | X z P v1 |
| D2 | Y i Z z P v1 |
| D3 | Kopia D1, pełna |
| D4 | Częściowy wyciąg D2, tylko Z |
| D5 | Podsumowanie oparte na D3 i D4 |
| D6 | „Wg raportu P”, pola i wersja nieznane |

Narysuj strzałki od P v1 do właściwych dokumentów i zaznacz, które pośrednio zależą od X. Wybierz trzy klasy: (a) ustalona zależność od zmienionego pola, (b) ustalona zależność wyłącznie od niezmienionych pól, (c) nieustalony zakres. Zwróć uwagę, że D5 łączy dwie gałęzie i nie staje się w całości niezależny od X tylko dlatego, że zawiera również Z. Przy D6 nie przypisuj zakresu domyślnie. Sporządź jedno zdanie o ograniczeniu mapy.

**Stacja 2. Korekta pola a zastąpienie raportu.**

W trzech niezależnych papierowych modelach poprzednia wersja R ma A = X, B = Y. Następnie:

- Q: nowy dokument wskazuje wyraźnie „A zastępuje symbol X symbolem Z; B bez zmian”.
- W: autor oznaczył całą poprzednią kartę jako zastąpioną, nowa karta nie zawiera B, przyczyna braku nie została określona.
- E: autor opisuje, że stary dokument nie należał do wskazanego umownego identyfikatora zdarzenia, mimo podobnych pól.

Dla każdego modelu odpowiedz, czy wiadomo, że B pozostało bez zmiany, czy pozostaje nieustalone, czy wymaga rozdzielenia tożsamości dokumentów. W każdym przypadku napisz, co pozostawiasz w historii i co opisujesz jako aktualny stan, bez wykonywania zmian w prawdziwych dokumentach. W szczególności nie traktuj brakującego B w W jako dowodu „B jest zerowe” lub „B na pewno się nie zmieniło”.

**Stacja 3. Potwierdzenie wersji przy zmianie zespołu.**

W fikcyjnej karcie odbiorów istnieje pięć zapisów:

| Ślad | Treść zapisu | Odbiorca |
| --- | --- | --- |
| O1 | Potwierdza odczyt v1 | A |
| O2 | Potwierdza odczyt v2 | A |
| O3 | Wysłano v2 | B |
| O4 | „Odczytano raport”; wersja nieznana | C |
| O5 | Potwierdza odczyt v2 i podsumowuje zakres korekty | D |

Wskaż, których odbiorców można określić jako posiadających potwierdzony odczyt v2. Które ślady nie zawierają tego dowodu? Czy fakt, że A potwierdził odczyt dwóch wersji, stanowi potwierdzenie dwóch różnych osób? Czy O5 dowodzi wykonania późniejszej czynności związanej z dokumentem? Ułóż nową tabelę statusu z czterema wierszami A–D i polami: odczyt v2 potwierdzony / niepotwierdzony / nieustalona wersja. Nie oznaczaj żadnego zadania klinicznego jako wykonane.

**Stacja 4. Nieznana kopia i ograniczony dostęp.**

Nowy fikcyjny scenariusz opisuje, że N2 przekazano wyłącznie jako kartę z dołączonym skrótem. Skrót pochodzi z v1, a załącznik z v2. Odbiorca zna tylko skrót, ponieważ nie ma dostępu do załącznika. Drugi odbiorca ma dostęp do v2, ale nie otrzymał skrótu. Nie ustalono treści trzeciej kopii. Napisz trzyzdaniową notatkę odrębną dla każdego odbiorcy, zachowując dokument, znaną wersję i nieustalone informacje. Nie sugeruj rozszerzenia dostępu, wysyłania poufnych danych innymi kanałami ani zmiany uprawnień. Dodatkowa karta mówi, że nagłe zagrożenie wymaga fachowej pomocy. Wskaż, co ma pierwszeństwo przed pracą nad mapą. Wszystkie role i identyfikatory są fikcyjne.

### E. ✅ Klucz odpowiedzi i rubryka

**Stacja 1:** D1 zależy od X bezpośrednio, D3 pośrednio przez D1, D5 pośrednio przez D3. D2 i D4 dotyczą pól niezmienionych. D6 nie został przypisany do żadnej ustalonej grupy, bo brakuje zakresu i wersji. Poprawne podsumowanie: „Mapa obejmuje potwierdzone zależności D1–D5 od określonych pól; D6 pozostaje nierozstrzygnięte”. Nie wnioskujemy, że każdy dokument z zależnością X został już aktualnie odczytany.

**Stacja 2:** w Q zakres korekty jest jawny; B pozostaje bez zmian. W W autor zastępuje całą kartę, a brak B w nowym dokumencie pozostaje brakiem, nie potwierdzeniem wartości historycznej. W E należy rozdzielić tożsamość dokumentów; podobieństwo treści nie przywraca błędnego przypisania. W każdym modelu historia odróżnia wcześniejszy odczyt od aktualnego stanu, nie zastępując jednego drugim.

**Stacja 3:** A i D mają potwierdzony odczyt v2. B ma jedynie ślad wysłania, a C odczyt bez ustalonej wersji. O1 i O2 dotyczą tej samej osoby A, przy różnych wersjach. O5 potwierdza odczyt zakresu, nie wykonanie odrębnej czynności. To dowód na poziomie przekazu; wnioski o dalszych działaniach są nieuprawnione.

**Stacja 4:** dla pierwszego odbiorcy zapisujemy ślad znajomości skrótu v1 i brak dostępu do v2, nie deklarujemy jego odczytania. Dla drugiego zapisujemy możliwość dostępu do v2, lecz jeśli nie ma osobnego potwierdzenia, nie przyjmujemy rzeczywistego odczytu. Trzecia kopia pozostaje nierozstrzygnięta. Priorytet fachowej pomocy jest niezależny od kompletności mapy. Nie rozwiązujemy problemu przez ujawnienie danych nieuprawnionym osobom.

| Kryterium | Punkty |
| --- | ---: |
| Stacja 1: właściwe zależności bezpośrednie i pośrednie | 6 |
| Stacja 2: zakres korekty, pełne zastąpienie i tożsamość | 6 |
| Stacja 3: potwierdzenia, wersja, odczyt a wykonanie | 6 |
| Stacja 4: dostęp, niewiadome, pierwszeństwo fachowej pomocy | 6 |
| Razem | 24 |

Punkty są przyznawane za wykonanie modelu papierowego. Pominięcie pierwszeństwa pomocy, wpisanie fikcyjnego potwierdzenia wykonania albo ujawnienie informacji osobie nieuprawnionej wymaga poprawienia pracy niezależnie od punktacji.

### F. 🎮 Interaktywna infografika z odsłanianiem zasięgu – NIEOPERACYJNA SPECYFIKACJA H5P

**Proponowana forma:** interaktywna prezentacja z odkrywaniem kolejnych warstw mapy, uporządkowaniem zależności i dwiema ścieżkami wyboru (*rozstrzygnięte* / *nieustalone*). Nie potwierdzono kompatybilnego pakietu, manifestu ani bibliotek H5P w tym kursie, wobec czego nie deklarujemy gotowego typu technicznego ani możliwości renderowania. Poniżej znajduje się storyboard i trzy realne autorskie diagramy Mermaid z części B, nie działająca animacja. Nie importowano do Moodle.

**Kompozycja:** ekran jasny, duże karty z nazwą dokumentu i wersją, granatowe tytuły, turkusowy akcent dla jawnie udokumentowanego pola, bursztynowy dla niewiadomych. Wszystkie statusy mają również tekst i odrębny symbol; kolor nie jest nośnikiem znaczenia. Na telefonie karty układają się pionowo. Menu „Wstecz”, „Dalej”, „Pokaż wersję statyczną” bez automatycznego przełączania. Czytanie ekranu w kolejności tytuł, karta główna, warstwy, działanie, feedback.

| Ekran i faza odsłonięcia | Działanie uczestnika | Ścieżka poprawna i feedback | Ścieżka błędna i feedback |
| --- | --- | --- | --- |
| 1. Cel i mapa źródła: stan 1. Najpierw widoczny jedynie R v1, następnie karty N, Z i K | Odsłoń strzałki i wskaż dokument zależny bezpośrednio od A | N; K zależy pośrednio od N | Z, które używa B; przeczytaj podpis strzałki |
| 2. Korekta: stan 2. Obok v1 pojawia się R v2, widoczna etykieta „zmieniono A” | Wybierz zakres zmiany: wszystko / A / B | A; B pozostaje niezmienione w modelu | Wszystko lub B; zakres podano jawnie, nie rozszerzaj go |
| 3. Mapa zależności: stan 2 z odsłoniętą gałęzią K | Uporządkuj karty źródło → bezpośredni dokument → kopia | R v1 → N → K; poprawna kolejność zależności, nie oznacza potwierdzonego odczytu | R v1 → K → N; odwrócone pochodzenie. Pokaż wskazówki i ponów |
| 4. Stan potwierdzeń: stan 3. Najpierw odczyt N, następnie status K | Wybierz wniosek: cała sieć zamknięta / K nieustalone | K nieustalone; potwierdzono tylko odczyt N | Cała sieć zamknięta; nie ma dowodu odczytu K |
| 5. Zadanie końcowe: układ trzech kolumn „wersja – zakres – stan” | Ułóż trzyzdaniowy opis fikcyjnej mapy D1–D6 ze stacji 1 | Zapisuje D1, D3, D5 jako zależne, D2 i D4 jako inny zakres, D6 jako nieustalone | Dopisuje brakujące potwierdzenia lub wyciąga wniosek kliniczny; wyświetl klucz i wróć do ekranu 3 |

Pięć znaczących działań, każde może być wykonane bez przeciągania, za pomocą listy wyboru lub wpisania numerowanej kolejności. Interakcje nie mają limitu czasu; feedback jest widoczny po działaniu i nie znika automatycznie. Tekstowy odpowiednik pozwala rozwiązać te same zadania na wydruku: przeczytaj kolejno alt 1–3, odpowiedz na pytania z tabeli, porównaj z kluczem. W zamierzonej wersji wizualnej „odsłonięcie” jest zmianą statycznego stanu po wyborze uczestnika, nie migotaniem lub obowiązkową animacją. Brak manifestu i testu renderowania oznacza, że nie przypisujemy storyboardowi działających interakcji.

### G. Źródła i materiały multimedialne

8. Kalt DA. *A Retrospective Analysis of Corrected Laboratory Results in a Large Academic Medical Center*. American Journal of Clinical Pathology, 2019. [PubMed](https://pubmed.ncbi.nlm.nih.gov/30985883/). Badanie jakości procesu sprostowań, nie źródło normy organizacyjnej dla polskiej placówki.
9. *Corrections of clinical chemistry test results in a laboratory information system*, 2004. [PubMed](https://pubmed.ncbi.nlm.nih.gov/15270613/). Badanie kategorii korekt i rozróżnienia błędu od procesu jego dokumentowania.
10. AHRQ, [Handoffs](https://psnet.ahrq.gov/primer/handoffs) i [Current State of Diagnostic Safety, wyniki przeglądu](https://www.ahrq.gov/diagnostic-safety/resources/issue-briefs/dxsafety-current-state3.html). Zasady rozróżniania wymiany informacji i odpowiedzialności; źródła instytucjonalne USA. Nie stanowią instrukcji prawnej lub klinicznej w Polsce.

Metadane publicznych multimediów zweryfikowano 26.12.2026. Nagrania nie zostały odtworzone. Licencje do redystrybucji niepotwierdzone. Prowadzący wybiera wyłącznie kontekst rozróżnienia odczytu, zakresu i potwierdzeń, nie odtwarza instrukcji postępowania klinicznego.

| Autor i materiał | Język, data | Zastosowanie |
| --- | --- | --- |
| AHRQ Patient Safety, [TeamSTEPPS: Check Back (Long-Term Care)](https://www.youtube.com/watch?v=dt3j_LXB76M) | EN, USA, 29.04.2015 | Przykład potwierdzenia treści przekazu; publiczny materiał instytucjonalny, nie kopiujemy filmów. |
| AHA, [Closed-Loop Communication, TeamSTEPPS Video Toolkit](https://www.aha.org/center/project-firstline/teamstepps-video-toolkit/closed-loop-communication) | EN, USA, data publikacji nieustalona w odczytanych metadanych | Przykłady komunikacji zamkniętej pętli; publiczna strona edukacyjna, licencja niepotwierdzona. |
| Rebecca Wills from Australia, [ISBAR Verbal Clinical Handover Tool](https://www.youtube.com/watch?v=mcmlm63md8U) | EN, Australia, 21.07.2023 | Uzupełniająca terminologia przekazu organizacyjnego, nie wytyczna kliniczna; publiczny materiał, licencja niepotwierdzona. |

Wszystkie diagramy i przykłady są autorskimi materiałami kursowymi, nie kopią zewnętrznych ilustracji ani nagrań. Przed zajęciami wymagana jest weryfikacja merytoryczna, dostępności materiałów i podglądu w docelowym środowisku.

## Bibliografia

1. Ministerstwo Zdrowia. System Państwowe Ratownictwo Medyczne [Internet; cyt. 4 gru 2026]. [Zasady wezwania pomocy w Polsce](https://www.gov.pl/web/zdrowie/system-panstwowe-ratownictwo-medyczne).
2. Agency for Healthcare Research and Quality. Inpatient-to-Outpatient Transitions [Internet; cyt. 4 gru 2026]. [Przegląd bezpieczeństwa przekazu](https://www.ahrq.gov/diagnostic-safety/resources/issue-briefs/dxsafety-care-transitions5.html).
3. Agency for Healthcare Research and Quality. TeamSTEPPS: Check-Back (or Repeat-Back) [Internet; cyt. 4 gru 2026]. [Instrukcja metody](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html).

4. AHRQ. [Communication: Overview of Key Concepts and Tools](https://www.ahrq.gov/teamstepps-program/curriculum/communication/overview/index.html); [SBAR in Inpatient Medical Teams](https://www.ahrq.gov/teamstepps-program/resources/additional/sbar.html). Dostęp 26.12.2026. Narzędzia szkoleniowe w kontekście amerykańskim.
5. WHO. [Medication safety in transitions of care](https://www.who.int/publications/i/item/WHO-UHC-SDS-2019.9). 2019.
6. FDA. [Biotin interference with troponin lab tests](https://www.fda.gov/medical-devices/in-vitro-diagnostics/biotin-interference-troponin-lab-tests-assays-subject-biotin-interference). Dostęp 26.12.2026.
7. AHRQ. [Health Literacy Universal Precautions Toolkit: Use the Teach-Back Method](https://www.ahrq.gov/health-literacy/improve/precautions/tool5.html). Wyd. 3. Dostęp 26.12.2026.
