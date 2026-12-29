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

**Projekt banku ośmiu pytań:** osiem pytań opartych na przypadkach z 7.11.9, trzy możliwości wyboru następnego kroku. W tym przebiegu opracowano odrębną mapę H5P z trzema zadaniami, opisaną niżej. Przykład: „Odbiorca prawidłowo powtórzył treść, lecz nie przejął zadania. Co zapisujesz?”. Prawidłowa odpowiedź: odbiór i zrozumienie potwierdzone, odpowiedzialność nadal do ustalenia. Odpowiedź „zadanie zamknięte” myli dwa różne stany. Kolejne pytania powinny odróżniać wynik oczekiwany, skorygowany, nieporównywalny i brak pomiaru. Przed tworzeniem ćwiczenia w Moodle należy sprawdzić dostępność klawiaturową, poprawność informacji zwrotnej oraz zgodność terminologii z placówką.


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

Zespół analizuje dziesięć fikcyjnych przypadków. W ośmiu potwierdzono odbiór wiadomości, w sześciu przejęto zadanie, w czterech potwierdzono wykonanie. Uczestnicy obliczają trzy osobne wskaźniki: 80%, 60% i 40% wszystkich przypadków. Jeśli wszystkie cztery wykonane pozycje należą do zbioru sześciu przejętych (co należy potwierdzić po identyfikatorach), wskaźnik wykonania wśród przejętych zadań wynosi 4/6, około 66,7%; nie jest to 40%. Każdy wskaźnik wymaga podania mianownika i definicji stanu. W przypadku zaległych czynności nie należy tworzyć sztucznych potwierdzeń, aby osiągnąć pożądany wynik. Dane to pomoc w uczeniu się procedury, nie ocena bezpieczeństwa prawdziwej placówki.

[Bank ośmiu pytań GIFT](question-bank/7_11.gift) stanowi tekstową wersję sprawdzianu. Uczestnik powinien potrafić nazwać brakujące dane i właściwy sposób przekazu, nawet gdy nie może postawić rozpoznania. [H5P: mapa otwartego przekazu](h5p/7_11_mapa_przekazu.h5p) zawiera klikalną infografikę, cztery etapy i trzy pytania decyzyjne z objaśnieniami. Alternatywa tekstowa: wynik, odbiór, przejęcie, wykonanie. Autorski GIF przedstawia te cztery pola bez symulacji klinicznej. Test działania pakietu w Moodle i recenzja pozostają otwarte.

## 7.11.14. Pracownia G: kontrola zgodności stanów przekazu

W poprzednim ćwiczeniu liczby potwierdzeń odbioru, przejęcia i wykonania można traktować jako kolejne stany jednej pozycji tylko wtedy, gdy rzeczywiście dotyczą tych samych identyfikatorów oraz tego samego okresu. W nowej fikcyjnej karcie zapisano trzy otwarte pozycje, z których każda ma inny stan. Zespół nie liczy wskaźnika wykonania na podstawie samych sum, dopóki nie sprawdzi, czy wykonane pozycje należą do zbioru przejętych. [AHRQ Check-Back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html) [3] jest sposobem weryfikacji informacji, nie automatycznym dowodem wykonania czynności.

| Pozycja | Raport | Odbiór | Przejęcie | Wykonanie |
|---|---|---|---|---|
| K1 | Wersja skorygowana | Potwierdzono tylko poprzednią | Nieustalone | Nieustalone |
| K2 | Ostateczny | Potwierdzone | Potwierdzone | Niepotwierdzone |
| K3 | Wstępny | Potwierdzone | Potwierdzone | Potwierdzono odczyt, nie końcową decyzję |

W K1 należy odróżnić wersję przekazaną od aktualnej; potwierdzenie wcześniejszego raportu nie zastępuje potwierdzenia korekty. W K2 potwierdzone przejęcie zadania nie jest potwierdzeniem wykonania. W K3 wykonanie jednego kroku nie oznacza zakończenia całej pozycji. Trzeba określić, czy uzgodniony cel to sam odczyt, dalsza ocena, czy jeszcze inna czynność. W realnej pracy priorytet zmiany stanu pacjenta i lokalna ścieżka bezpieczeństwa mają pierwszeństwo przed uzupełnianiem kart. Nie podejmujemy decyzji klinicznych z fikcyjnego rejestru.

**Dodatkowe obliczenie kontrolne:** w oddzielnym zbiorze czterech pozycji potwierdzono odbiór A, B i C, a przejęcie B i D. Część wspólna obejmuje tylko B. Jeżeli pytamy o udział przejętych wśród trzech odebranych, to wynosi 1/3, a nie 2/3. Jednocześnie D wymaga wyjaśnienia niespójnego zapisu. Nie poprawiamy go przez dopisanie potwierdzenia odbioru bez dowodu. Dane dotyczą jakości dokumentacji, nie skuteczności opieki.

## 7.11.15. Pracownia H: wynik otrzymany po zakończeniu pobytu

Roy i wsp. [8] w prospektywnym badaniu przekazów po wypisie zidentyfikowali 1095 osób, których 2033 wyniki wróciły po zakończeniu pobytu. Z tej liczby 191 wyników (9,4%) oceniono jako potencjalnie wymagające działania. Ankiety dotyczące 155 wyników przyniosły 105 odpowiedzi. Lekarze nie byli wcześniej świadomi 65 wyników z tej grupy. Badacze nie ustalili, czy brak wiedzy o wynikach powodował niekorzystne skutki zdrowotne. Dane dotyczą konkretnego badania szpitalnego, nie są wskaźnikiem obecnej jakości opieki w Polsce ani częstości błędów w diagnostyce endokrynologicznej. W kursie analizujemy wyłącznie znaczenie różnych statusów i mianowników.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| PR1 | 2033 wyniki nazwano 2033 pacjentami. | Rozdziel liczbę osób i wyników. |
| PR2 | Potencjalną potrzebę działania uznano za dowód szkody. | To różne punkty końcowe, szkody nie oceniono. |
| PR3 | 65 wyników odniesiono do całej grupy 2033. | Wskaż 105 odpowiedzi jako właściwy mianownik tej analizy. |
| PR4 | Brak odpowiedzi na ankietę uznano za potwierdzenie znajomości wyniku. | Oznacz niewiadomą. |
| PR5 | Wynik po wypisie automatycznie przypisano osobie odpowiedzialnej. | W modelu zapisz potrzebę weryfikacji odbiorcy i statusu przejęcia. |
| PR6 | Potwierdzony odbiór nazwano zakończoną oceną kliniczną. | Rozdziel odbiór, przejęcie i rzeczywistą decyzję. |

Rachunek niezważony: 105/155 ≈ 67,7% odpowiedzi względem wysłanych ankiet. Surowe 65/105 ≈ 61,9% opisuje odpowiedzi z brakiem wcześniejszej świadomości; publikacja podaje oszacowanie 61,6% wraz z przedziałem ufności. Nie traktujemy różnicy jako błędu bez wyjaśnienia metody. Uczestnik przygotowuje modelowy rejestr otwartych pozycji z datą, źródłem, odpowiedzialną rolą i statusem. Nie ustalamy pilności konkretnych wyników, nie interpretujemy oznaczeń hormonalnych i nie inicjujemy kontaktu. H5P pozostaje powiązany.

## Bibliografia

1. Ministerstwo Zdrowia. System Państwowe Ratownictwo Medyczne [Internet; cyt. 4 gru 2026]. [Zasady wezwania pomocy w Polsce](https://www.gov.pl/web/zdrowie/system-panstwowe-ratownictwo-medyczne).
2. Agency for Healthcare Research and Quality. Inpatient-to-Outpatient Transitions [Internet; cyt. 4 gru 2026]. [Przegląd bezpieczeństwa przekazu](https://www.ahrq.gov/diagnostic-safety/resources/issue-briefs/dxsafety-care-transitions5.html).
3. Agency for Healthcare Research and Quality. TeamSTEPPS: Check-Back (or Repeat-Back) [Internet; cyt. 4 gru 2026]. [Instrukcja metody](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html).

4. AHRQ. [Communication: Overview of Key Concepts and Tools](https://www.ahrq.gov/teamstepps-program/curriculum/communication/overview/index.html); [SBAR in Inpatient Medical Teams](https://www.ahrq.gov/teamstepps-program/resources/additional/sbar.html). Dostęp 26.12.2026. Narzędzia szkoleniowe w kontekście amerykańskim.
5. WHO. [Medication safety in transitions of care](https://www.who.int/publications/i/item/WHO-UHC-SDS-2019.9). 2019.
6. FDA. [Biotin interference with troponin lab tests](https://www.fda.gov/medical-devices/in-vitro-diagnostics/biotin-interference-troponin-lab-tests-assays-subject-biotin-interference). Dostęp 26.12.2026.
7. AHRQ. [Health Literacy Universal Precautions Toolkit: Use the Teach-Back Method](https://www.ahrq.gov/health-literacy/improve/precautions/tool5.html). Wyd. 3. Dostęp 26.12.2026.

8. Roy CL, Poon EG, Karson AS, et al. Patient safety concerns arising from test results that return after hospital discharge. Ann Intern Med. 2005;143(2):121–128. [PMID 16027454](https://pubmed.ncbi.nlm.nih.gov/16027454/), doi:10.7326/0003-4819-143-2-200507190-00011. EN, odczyt 29.12.2026; odsyłacz do badania pierwotnego.
