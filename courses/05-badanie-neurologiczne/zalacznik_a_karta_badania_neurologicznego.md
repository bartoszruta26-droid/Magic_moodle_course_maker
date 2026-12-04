# Załącznik A. Karta badania neurologicznego

> **Wyłącznie do symulacji.** To robocza pomoc dydaktyczna, nie formularz dokumentacji medycznej, lista obowiązkowych prób ani narzędzie diagnostyczne. Wypełniaj danymi fikcyjnymi, bez nazwisk, numerów identyfikacyjnych, danych kontaktowych, zdjęć ani kopii rzeczywistych wpisów. W praktyce obowiązują dokumentacja danej placówki, uprawnienia zawodowe i lokalne procedury; w sytuacji alarmowej dokumentowanie nie opóźnia działania.

**Najpierw bezpieczeństwo:** przy nowej zmianie alarmowej [załącznik C](zalacznik_c_objawy_alarmowe_w_neurologii.md) pokazuje, jakie informacje przekazać bez czekania na całą kartę. Jeśli sytuacja na to pozwala, [załącznik D](zalacznik_d_diagnostyka_roznicowa.md) pomaga zapisać hipotezę i jej ograniczenia.

**Pakiet:** [karta do druku](materialy/zalacznik_a_karta_do_druku.html) · [wiersze treningowe CSV](materialy/zalacznik_a_dane_treningowe.csv) · [bank GIFT](question-bank/zalacznik_a.gift) · [symulacja 16.12](16_12_symulacja_pelnego_badania_neurologicznego.md) · [ocena 16.13](16_13_ocena_kompetencji_i_podsumowanie_warsztatow.md).

## Cel i sposób użycia

Po ćwiczeniu uczestnik potrafi: **(1)** oddzielić zgłoszenie od obserwacji i interpretacji; **(2)** zapisać osobno początek, ostatni znany stan bez nowych objawów oraz czas ich zauważenia; **(3)** odróżnić wynik ujemny od braku wyniku; **(4)** wskazać porównywalność dwóch wpisów; **(5)** zamknąć pętlę przekazania bez przypisywania sobie cudzego działania. Prowadzący wybiera fikcyjny scenariusz i bezpieczny zakres. Uczestnik wypełnia kartę, odbiorca powtarza kluczowe informacje, a obserwator identyfikuje niedopowiedzenia. Potem trzy role zamieniają się.

### A.1. Nagłówek i oś czasu

| Pole | Co wpisywać | Co nie wystarcza |
|---|---|---|
| Identyfikator symulacji, rola, miejsce | Np. ENG-A03, uczestnik stacji, gabinet symulacyjny | Nazwisko lub dane osoby rzeczywistej |
| Powód i źródło skierowania | Kto zgłosił zmianę, jak ją opisuje; cytuj tylko fikcyjny scenariusz | „Neurologia” bez powodu |
| Czas oceny | Dzień symulacji i godzina; odrębnie czas wpisu lub dopisku | Jedna godzina dla całej osi |
| Ostatni znany stan bez nowej zmiany | Czas, źródło i pewność; uwzględnij wcześniej występujące ograniczenia | „Wcześniej zdrowy”, jeśli świadek tego nie ustala |
| Początek objawu | Zaobserwowany, oszacowany przez informatora lub nieznany; podaj, skąd wartość | Godzina zauważenia przepisana jako początek |
| Czas zauważenia i zmiany w przebiegu | Kto i kiedy zauważył; co utrzymało się lub ustąpiło w scenariuszu | „Objawy ustały” bez czasu lub źródła |

![Trzy pola scenariusza A01: stan zwykły 07:10 według świadka, początek nieznany, pierwsze zauważenie 07:36 według świadka.](grafiki/zalacznik_a_trzy_czasy.svg)

**Formuła transkrypcji:** „[Czas], [źródło], [opis], [ograniczenie pewności].” Jeśli wiadomo, że dwa zegary nie są zgodne, odnotuj rozbieżność zamiast korygować ją w pamięci. Osobna informacja o tym, czego nie ustalono, jest ważniejsza niż pozornie precyzyjny wpis.

### A.2. Wywiad i dane wpływające na wiarygodność

- Ustal podstawową funkcję przed zdarzeniem: zwykły sposób poruszania się, wykorzystanie pomocy, komunikację, wcześniej występującą asymetrię lub niedosłuch. Zaznacz, kto dostarczył wiadomości.
- Zapisz zgłoszony przebieg i objawy istotne dla powodu badania oraz informacje już dostępne z dokumentów scenariusza; nie zmieniaj zgłoszenia w obserwację własną. Nie przypisuj braku współpracy, gdy przyczyną mogła być bariera słuchu, języka, ból lub niezrozumienie polecenia.
- Pytanie bez odpowiedzi, niezadane i świadomie pominięta próba to trzy różne zdarzenia. Wybierz kod i podaj przyczynę lub skutek dla interpretacji. Ćwiczenie nie wymaga gromadzenia danych od osób spoza symulacji.
- Jeśli scenariusz ujawnia nową zmianę alarmową, karta ma pomóc przekazać najważniejsze fakty, nie zatrzymać przebiegu. Publiczny materiał dla Polski wskazuje 112 lub 999 przy podejrzeniu udaru [1]. Brytyjskie NG127 ilustruje pilność nagłego zaburzenia mowy/języka i odsyła do miejscowej ścieżki [2]; nie zastępuje polskiej organizacji pomocy ani nie wyznacza kompetencji uczestnika.

### A.3. Jak odnotować obecność albo brak wyniku

| Kod szkoleniowy | Znaczenie | Przykład i granice |
|---|---|---|
| OBS | Własna obserwacja w opisanych warunkach | „08:16, w siadzie, samodzielnie unosi obie ręce na pokaz”; nie rozszerzaj na inne próby |
| UJ | Ujemny wynik konkretnej wykonanej i interpretowalnej próby | „Asymetrii twarzy nie zaobserwowano podczas zadanego uśmiechu”; nie oznacza wykluczenia choroby |
| OGR | Próba wykonana częściowo lub nieinterpretowalna | „Prawa strona oceniona, lewa przerwana z powodu bólu”; wpisz osobno rzeczywisty wynik strony prawej |
| NW | Próby nie wykonano | „Chodu nie oceniano: ryzyko upadku, bieżące działanie zespołu”; nie wpisuj zera ani normy |
| BD | Danej z wywiadu brak | Dopisz „nie zapytano”, „informator nie wie” lub „osoba nie odpowiada”; nie oceniaj motywacji |
| ND | Dana nie ma zastosowania do zakresu scenariusza | Podaj dlaczego; nie zastępuje decyzji o pominięciu potrzebnej próby |

Statusy są autorskie; **nie są kodami HL7 FHIR** ani mapowaniem do użycia w systemie medycznym. Terminologia HL7 pomaga jedynie uzasadnić rozróżnienie między nieustaleniem informacji, nieprzeprowadzeniem procedury i innymi przyczynami braku danych [3]. W danych CSV etykieta **REL** oznacza relację przypisaną źródłu, a **WYSLANO** etap przekazu (nie przyjęcie); to nie są wyniki badań. Gdy „ujemny” nie jest właściwą kategorią dla danego pomiaru, wpisz uzyskany wynik wprost. Przy zapisie prawy/lewy zawsze chodzi o stronę osoby badanej.

### A.4. Pola badania: zakres dobrany do sytuacji

| Obszar | Minimalna struktura zapisu | Ograniczenia i odnośnik |
|---|---|---|
| Świadomość i poznanie | Własna obserwacja: kontakt, odpowiedzi, reakcja na polecenie; osobno relacja o zmianie wobec stanu zwykłego | Zapisz warunki, język, słuch, okulary i źródło danych; opisz składowe, jeżeli skorzystano ze skali, zgodnie z jej instrukcją |
| Nerwy czaszkowe | Próba, strona, obserwacja, przyczyna odstąpienia; opisz konkretną cechę | Nie pisz „I–XII w normie”, jeśli badano pojedyncze funkcje |
| Ruch i siła | Pozycja, ruch/staw, strona, przyjęta skala (jeśli rzeczywiście użyta), ból/pomoc i wykonany zakres | Wynik z pozycji zmienionej nie jest automatycznie porównywalny; podaj, czy zapewniono odciążenie |
| Czucie | Bodziec, okolica, po obu stronach w porównywalnych warunkach, sposób odpowiedzi | Nie ekstrapoluj pojedynczego punktu na całą kończynę |
| Odruchy | Nazwa, strona, pozycja, wzmocnienie i wspólna skala opisu; osobno reakcja podeszwowa | Brak badania nie jest brakiem odruchu. Opisz niepewną odpowiedź zamiast przypisywać znak |
| Koordynacja, równowaga i chód | Zadanie, pozycja, liczba prób lub odcinek, pomoc, nawierzchnia i obserwacja | Gdy istnieje ograniczenie bezpieczeństwa, zapisz odroczenie; nie wymuszaj wykonania dla pola |
| Inne w zakresie scenariusza | Wynik już dostępny; metoda, urządzenie/źródło, czas, jednostka, rola osoby wykonującej | Nie oznaczaj planowanego pomiaru jako wykonanego |

### A.5. Porównanie, interpretacja i przekazanie

1. **Ustaw punkt odniesienia:** pierwszy pomiar i informacja o stanie wyjściowym to różne źródła. Jeżeli to możliwe, podaj czas, pozycję, metodę, pomoc, stronę i stan osoby.
2. **Oceń porównywalność:** gdy różni się warunek istotny dla wyniku (np. pomoc przy chodzie), opisz różnicę. Gdy wiadomo o zmianie funkcji, ale nie wiadomo, w jakim stopniu pomiar jest jej odbiciem, jawnie zaznacz obydwa fakty.
3. **Zapisz wniosek warunkowy:** oddziel możliwą lokalizację lub kategorię problemu od danych i od tego, czego nie ustalono. Nie zastępuj niepewności kategorycznym rozpoznaniem, nie wpisuj potwierdzenia tylko dlatego, że zdarzenie wygląda znajomo.
4. **Przekaż odpowiedzialność:** kto, komu, kiedy, jaka prośba i jakie potwierdzenie; czy odbiorca przyjął zadanie? „Wysłano”, „przekazano”, „odebrano”, „przyjęto” i „wykonano” mają inne znaczenia. Jeśli brak potwierdzenia, zapisz otwarty krok oraz osobę, która go śledzi w scenariuszu. SBAR jest ramą do porządkowania przekazu [4–5], nie zastępuje lokalnej procedury.
5. **Dopisek po uzyskaniu danych:** podaj czas dopisku i źródło, nie przepisuj wstecz wcześniejszej niepewności. Po zmianie interpretacji lub pilności uaktualnij przekaz i sprawdź odbiór.

```mermaid
flowchart TD
    Z["Fakt, źródło i czas"] --> P{"Czy uzyskano interpretowalny wynik?"}
    P -->|Tak| W["Zapisz próbę, stronę i warunki"]
    P -->|Nie| B["Zaznacz brak i przyczynę"]
    W --> K["Zapisz ograniczony wniosek"]
    B --> K
    K --> R["Przekaż prośbę dalej"]
    R --> T{"Czy odbiorca potwierdził przyjęcie?"}
    T -->|Tak| J["Zapisz odbiorcę, czas i przyjęty krok"]
    T -->|Nie| N["Pozostaw krok otwarty i wskaż osobę śledzącą"]
```

[Karta do druku z polami do uzupełnienia](materialy/zalacznik_a_karta_do_druku.html). W razie alarmu działanie ma pierwszeństwo, niezależnie od miejsca w diagramie.

### A.6. Sześć scenek kalibracyjnych z kluczem

| Scenka fikcyjna | Przykładowy wpis zaliczający kryterium | Błąd do skorygowania |
|---|---|---|
| A01. Osoba bliska rozmawiała o D1 07:10 bez nowej zmiany; o 07:36 zauważa trudność mówienia. Nikt nie widział początku. | „D1 07:10 stan zwykły wg świadka telefonicznego, 07:36 pierwsze zauważenie wg tej samej osoby; początek nieznany. Przekaz niezwłoczny w symulacji.” | „Początek 07:36”; oczekiwanie na pełną kartę przed przekazem |
| A02. Łagodna asymetria w spoczynku znana wcześniej z opisu. Podczas polecenia uśmiechu nie odnotowano dodatkowej zmiany; innych prób twarzy nie wykonywano. | „Stan wcześniej wg relacji; brak nowej różnicy w wykonanym uśmiechu, pozostałych funkcji nie oceniano.” | „VII w normie”; jedna obserwacja zastępuje całe badanie |
| A03. Próba lewej kończyny zakończona z powodu bólu; pierwszy fragment ruchu widoczny, prawej próba pełna. | „Lewo OGR: rozpoczęcie ruchu obserwowane, przerwano z powodu zgłoszonego bólu; prawo opisać osobno.” | „Lewa 0”; skala nie opisuje przerwy proceduralnej |
| A04. Wpis z D1 09:00 zawiera 8 m z pomocą, o 09:20 pokonano 6 m bez niej, inną trasą. | „Dwa obserwowane wyniki; nieporównywalne do wnioskowania o zmianie z samej odległości.” | „Pogorszenie o 25%”; pozorna arytmetyka |
| A05. Ze względu na bezpieczeństwo nie wykonano chodu, po czym wysłano wiadomość, ale nie ma odbioru. | „NW: bezpieczeństwo. Wiadomość wysłana 09:40 bez potwierdzenia odbioru; ćwiczący śledzi potwierdzenie i stosuje procedurę stacji.” | Uznanie wysłania za przejęcie zadania |
| A06. Po przekazaniu drugi świadek doprecyzowuje poprzedni wpis. | „Dopisek 10:12, stan zwykły o 08:05 według drugiego świadka; wcześniejszy wpis zachowany; uzupełnienie przekazane i odbiór odnotowany.” | Zmiana starego czasu bez rejestru źródła i czasu dopisku |

**Rozmowa po ćwiczeniu:** odbiorca ma odpowiedzieć, co było widziane, co zgłoszono, co pozostaje nieznane oraz kto ma wykonać dalszy krok. Jeśli zgaduje, uczestnik poprawia precyzję wiadomości zamiast dopisywać niewidziane szczegóły. Obserwator odnotowuje jedno zachowanie do utrzymania i jedno do ponownego przećwiczenia. Ten arkusz nie ustala progu zaliczenia OSCE.

### A.7. Kontrola jakości przed zakończeniem stacji

- [ ] Wszystkie identyfikatory i dane są fikcyjne. Zapis ma datę/czas symulacji i rolę autora.
- [ ] Nie zrównano początku, pierwszego zauważenia i ostatniego stanu bez nowej zmiany.
- [ ] Mocne stwierdzenie o wyniku ma wykonaną próbę, stronę i warunki. Brak wyniku ma przyczynę.
- [ ] Przy wniosku podano najważniejszą wątpliwość i ograniczenie porównania.
- [ ] Postępowania alarmowego nie odroczono na rzecz dokumentowania.
- [ ] Jest odbiorca i prośba albo jawny otwarty krok. Potwierdzenie nie jest domniemane.
- [ ] Korekta ma osobny czas i źródło. Nie trzeba kopiować tego samego wpisu w inną tabelę.
- [ ] Zapis jest czytelny dla osoby spoza stacji i żadna informacja nie zależy wyłącznie od koloru.

## Materiały audiowizualne i źródła internetowe

Sprawdzenie adresów i opisu wydawców: 4.12.2026. **Nie potwierdzono odtwarzania, ścieżki napisów ani licencji pozwalającej kopiować nagrania; są tu wyłącznie odnośniki.** Arkusz i scenki po polsku stanowią samodzielne ćwiczenie bez konieczności obejrzenia filmu.

| Materiał | Wydawca, platforma i język | Zastosowanie i ograniczenie |
|---|---|---|
| [SBAR: What is SBAR?/See It In Action](https://www.aha.org/center/project-firstline/teamstepps-video-toolkit/sbar) | American Hospital Association, strona wydawcy z osadzonymi materiałami i tekstem, EN | Porównanie opisu sytuacji z prośbą o działanie; amerykański materiał szkoleniowy, nie polski protokół |
| [SBAR in Inpatient Medical Teams](https://www.ahrq.gov/teamstepps-program/resources/additional/sbar.html) | AHRQ, strona wydawcy i osadzony YouTube, EN; wydawca podaje 1:36. To materiał omówiony już w [16.12](16_12_symulacja_pelnego_badania_neurologicznego.md) | Krótkie ćwiczenie przełożenia struktury rozmowy na własne polskie sformułowania, bez przenoszenia decyzji klinicznych |
| [SBAR on Inpatient Medical Unit: przewodnik do omówienia PDF](https://www.ahrq.gov/sites/default/files/wysiwyg/teamstepps-program/video/sbar-inpatient-guide.pdf) | AHRQ, oficjalny PDF, EN | Dodatkowe pytania prowadzącego; nie jest transkrypcją ani zastępczym zestawem napisów |

## Źródła (Vancouver)

1. Ministerstwo Zdrowia, Narodowy Fundusz Zdrowia. Niespodziewany udar [Internet]. pacjent.gov.pl [cyt. 4 gru 2026]. [Źródło](https://pacjent.gov.pl/zapobiegaj/niespodziewany-udar).
2. National Institute for Health and Care Excellence. Suspected neurological conditions: recognition and referral. Recommendations for adults aged over 16. NICE guideline NG127 [Internet]. [cyt. 4 gru 2026]. [Wytyczne](https://www.nice.org.uk/guidance/ng127/chapter/recommendations-for-adults-aged-over-16).
3. Health Level Seven International. DataAbsentReason. HL7 Terminology 7.5.0, CodeSystem 2.0.0 [Internet]. [cyt. 4 gru 2026]. [Schemat pojęć](https://terminology.hl7.org/en/CodeSystem-data-absent-reason.html).
4. Agency for Healthcare Research and Quality. Tool: SBAR. TeamSTEPPS [Internet]. [cyt. 4 gru 2026]. [Rama komunikacji](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/sbar.html).
5. American Hospital Association. SBAR. TeamSTEPPS Video Toolkit [Internet]. [cyt. 4 gru 2026]. [Materiał szkoleniowy](https://www.aha.org/center/project-firstline/teamstepps-video-toolkit/sbar).

*Status: materiał roboczy. Do potwierdzenia pozostają niezależna recenzja kliniczna, użyteczność formularza w warsztacie i import do Moodle.*
