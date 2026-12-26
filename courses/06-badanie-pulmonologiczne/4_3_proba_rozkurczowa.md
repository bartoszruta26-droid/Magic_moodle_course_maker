# 4.3. Próba rozkurczowa

**Status:** szkic do niezależnego przeglądu klinicznego i pilotażu w Moodle. Lekcja uczy czytania wyniku u dorosłych. Nie jest instrukcją samodzielnego przeprowadzenia próby, kwalifikowania do badania, wyboru leku ani odstawiania terapii.

## 1. Przeczytaj dwa zestawy pomiarów

Po lekcji uczestnik potrafi przypisać wynik do zestawu przed albo po leku, rozpoznać, którego parametru dotyczy zmiana, i odczytać mianownik użyty w wyniku procentowym. Zanim obliczysz różnicę, sprawdź akceptowalność i jakość FEV₁ oraz FVC w każdym zestawie. Gdy któregoś pomiaru brakuje albo dokument nie rozróżnia serii, nazwij brak i zapytaj pracownię. Nie dopisuj zera ani nie podstawiaj wartości sprzed leku w miejsce wyniku po leku [1].

## 2. Dwa kryteria odpowiadają na różne pytania

| Źródło i kontekst | Jak odczytać wynik u dorosłych? | Granica wniosku |
|---|---|---|
| ERS/ATS, standard techniczny interpretacji badań czynnościowych [2] | Zmianę FEV₁ lub FVC dzieli się przez odpowiednią wartość należną danego parametru i mnoży przez 100. Istotna odpowiedź to zmiana **większa niż** 10% wartości należnej. | To sposób opisu odpowiedzi w badaniu czynnościowym, nie samodzielne rozpoznanie astmy. |
| GINA 2026, tabela rozpoznawania astmy [3] | Wśród kryteriów zmienności przepływu u dorosłych GINA ujmuje wzrost FEV₁ lub FVC o **co najmniej** 12% względem wartości sprzed leku **i** co najmniej 200 ml. | Jest to element szerszej oceny. Nie zastępuje odpowiedniego wywiadu i nie zmienia definicji technicznej ERS/ATS. |

**Przykład fikcyjny:** FEV₁ przed lekiem 2,00 l, po leku 2,25 l, wartość należna 3,00 l. Zmiana wynosi 0,25 l (250 ml). W odniesieniu do wyniku sprzed leku jest to 12,5%, a w odniesieniu do wartości należnej około 8,3%. Przykładowy wynik FEV₁ spełnia wymienione kryterium GINA dla dorosłych, ale nie przekracza progu technicznego ERS/ATS dla tego parametru. Bez wyniku FVC nie orzekamy, czy FVC spełnia którykolwiek próg; bez kontekstu klinicznego nie stawiamy rozpoznania. Nie rozstrzygaj wartości granicznej na podstawie przedwcześnie zaokrąglonego wydruku.

```mermaid
flowchart TD
    A["Ustal parametr i jakość obu zestawów"] --> B{"Czy wyniki da się porównać?"}
    B -->|Nie| C["Zapisz ograniczenie i zapytaj pracownię"]
    B -->|Tak| D["Oblicz zmianę i określ użyty mianownik"]
    D --> E["Nazwij kryterium i granicę wniosku"]
```

**Wersja tekstowa:** ustal parametr i jakość przed oraz po leku. Jeśli pomiary nie są porównywalne, zapisz powód. Jeśli są porównywalne, oblicz zmianę, określ jej mianownik, a potem podaj zastosowane kryterium bez nadawania etykiety choroby.

## 3. Warsztat: liczba, kryterium, wniosek

W [karcie dwóch kryteriów](materialy/4_3_karta_dwoch_kryteriow.csv) wyjaśnij różnicę między odsetkiem wyniku wyjściowego a odsetkiem wartości należnej. PR2 ma celowo wynik równy 10% wartości należnej; PR4 nie dostarcza wyniku pozwalającego na obliczenie. To dane fikcyjne. Przy rzeczywistym raporcie szczegóły procedury i decyzje ustala uprawniony zespół zgodnie z lokalnymi zasadami.

[Bank GIFT dla prowadzącego](question-bank/4_3.gift).

## 4. Jakość serii przed i po leku: czego różnica liczb nie pokaże?

Standard ATS/ERS [1] opisuje oddzielne raportowanie zestawów przed i po leku. Stopień jakości FEV₁ nie przenosi się automatycznie na FVC, a ocena przed lekiem nie mówi o jakości serii po leku. To ważne szczególnie dla FVC: zapis końca wydechu i ocena kolejnych manewrów mają znaczenie dla akceptowalności tego parametru. Sam brak plateau nie jest samodzielnym dowodem, że każdy manewr należy odrzucić; stosuje się pełne kryteria standardu i komentarz pracowni. W ćwiczeniu nie rekonstruujemy ich z samych dwóch wydrukowanych liczb.

| Scena fikcyjna | Co jest dostępne? | Wniosek w granicach opisu |
| --- | --- | --- |
| JR1. FEV₁ ma porównywalną jakość w obu seriach; FVC po leku oceniono jako nieużyteczne. | Porównanie FEV₁, nie FVC. | Nie przenoś dostępności jednego parametru na drugi ani nie uzupełniaj FVC zerem. |
| JR2. Zestaw po leku zaznaczono jako akceptowalny; FVC sprzed leku jest nieużyteczne. | Duża arytmetyczna różnica z nieodpowiedniego punktu odniesienia. | Nie oznaczaj odpowiedzi na podstawie tej różnicy. Zapisz stronę i powód ograniczenia. |
| JR3. Obie liczby są obecne, ale raport nie rozróżnia serii. | Dane bez potwierdzonego przypisania. | Poproś pracownię o identyfikację zestawów. Wyższej liczby nie przypisuj automatycznie do serii po leku. |
| JR4. Raport nie podaje, w jakich warunkach wykonano przygotowanie. | Sam zapis pomiarów, bez pełnego kontekstu przygotowania. | Zanotuj brak i jego zakres. Nie dopisuj, że lek odstawiono, ani nie zalecaj tego samodzielnie. |

W [karcie jakości serii (CSV)](materialy/4_3_karta_jakosci_serii.csv) opisz: parametr, informację z serii przed, informację z serii po i granicę porównania. Bez pobierania pliku użyj tych czterech pól w notatce. Porównaj JR1 i JR2: w obu brakuje porównywalnego FVC, ale niewystarczający pomiar dotyczy innej serii. Określenie „nie można porównać na podstawie raportu” nie jest równoznaczne z „brak odpowiedzi rozkurczowej”. Procedury, dobór leków i decyzje należą do właściwego zespołu.

### 4.1. Dłuższy wydech może zmienić porównanie FVC

**Cel:** sprawdzić, czy czas natężonego wydechu (**FET**) opisuje właściwy manewr w każdej serii. [ATS/ERS 2019, „Reported Values”, tabela 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/) wskazuje, że raportowany FET pochodzi z manewru o największej raportowanej FVC w danym zestawie. Nie obejmuje czasu zerowego przepływu na końcu. Jeśli największe FEV₁ i FVC wybrano z różnych manewrów, nie przenoś czasu z manewru FEV₁ na FVC.

Zwłaszcza u osób z ograniczeniem przepływu dłuższy wydech może zmienić zarejestrowaną FVC. To uwaga do interpretacji, nie przelicznik korygujący wynik. Nie odejmuj „nadmiarowej” objętości i nie przypisuj wyniku w całości ani czasowi, ani lekowi na podstawie tych kart. Jednakowy FET nie zastępuje niezależnej kontroli jakości, warunków i właściwego przypisania zestawów.

| Karta | FVC przed → po (l) | FET przed → po (s) | Pochodzenie czasu | Bezpieczny zapis |
| --- | --- | --- | --- | --- |
| WQ1 | 3,10 → 3,35 | 5,2 → 8,4 | Czasy odnoszą się do źródłowych manewrów | FVC +0,25 l i czas dłuższy o 3,2 s. Różnica czasu może współtłumaczyć zmianę liczby. |
| WQ2 | 2,80 → 3,02 | 7,0 → 7,0 | Czasy dotyczą tych samych wybranych pomiarów co FVC | FVC +0,22 l. Z dostępnych zapisów nie widać różnicy FET; to nie dowodzi przyczyny zmiany. |
| WQ3 | 3,20 → 3,44 | 6,0 → brak danych | Czas po leku nieudokumentowany | FVC +0,24 l. Nie można porównać czasu; brak wartości to nie równość czasów. |
| WQ4 | 2,50 → 2,70 | 6,0 → 8,0 | Czas po leku pochodzi z manewru o największym FEV₁; wpis FVC dotyczy innej próby | FVC +0,20 l. Nie przypisuj FVC czasu z manewru, którego źródłem jest FEV₁. |

**Ćwiczenie:** [karta czasu wydechu (CSV)](materialy/4_3_karta_czasu_wydechu.csv). Oblicz zmianę FVC, następnie zapisz osobno, czy FET jest porównywalny i skąd pochodzi. Dla WQ1 podaj oba przesunięcia; w WQ4 poproś o czas właściwego manewru zamiast przenosić podaną wartość. Liczby są fikcyjne. W tym ćwiczeniu nie wykonuje się badania i nie stosuje progów odpowiedzi rozkurczowej. Źródło [1], odczyt 7 XII 2026.

<a id="cztery-pola-jakosci-spirometrii"></a>

### 4.2. Cztery pola jakości: parametr × seria

**Cel:** przypisz stopień jakości do konkretnego parametru i właściwej serii, zanim porównasz liczby. [ATS/ERS 2019, „Grading the Quality of the Test Session”, tabela 10](https://www.aarc.org/wp-content/uploads/2026/06/ers-ats-standardization-of-spirometry.pdf#page=14) [1] opisuje oddzielne stopnie dla FEV₁ i FVC oraz dla zestawów manewrów przed i po leku. Stopień dotyczy zestawu, nie pojedynczej próby, i nie jest oceną zdrowia płuc. W tym ćwiczeniu nie nadajemy stopni z niepełnych danych; odczytujemy to, co potwierdza raport.

| Karta | Fikcyjna sytuacja | Zapis i granica wniosku |
|---|---|---|
| CJS1 | Raport wskazuje: przed FEV₁ A i FVC C, po FEV₁ B i FVC A. | Zachowaj cztery przypisania. Ocena A dla FVC po leku nie zmienia jakości FVC przed lekiem ani FEV₁ po leku. |
| CJS2 | Na skróconym wydruku widnieje tylko „A”; nie podano parametru ani serii. | Nie kopiuj A do czterech pól. Poproś o pełny raport lub odnotuj brak identyfikacji. |
| CJS3 | Oprogramowanie pokazuje, że jeden manewr po leku miał akceptowalne FVC, lecz brak stopnia serii FVC po leku. | Ocena pojedynczego manewru nie zastępuje stopnia całej serii, który uwzględnia m.in. liczbę akceptowalnych prób i powtarzalność. |
| CJS4 | W raporcie FEV₁ po leku ma stopień U, a FVC po leku ma A. | U i A dotyczą dwóch różnych parametrów. U oznacza wartość użyteczną mimo braku akceptowalnego manewru dla tego parametru, nie potwierdzenie rozpoznania ani wykluczenie odpowiedzi. |

**Ćwiczenie:** uzupełnij [kartę CJS (CSV)](materialy/4_3_karta_stopni_jakosci_serii.csv) i rozwiąż [pytania GIFT](question-bank/4_3.gift). W notatce zapisz osobno cztery przypisania: FEV₁ przed, FVC przed, FEV₁ po i FVC po. Brak danych oznacz w tym polu, którego dotyczy. Bez dostępu do pełnego raportu nie wyliczaj stopnia z jednej wartości ani nie interpretuj go jako wyniku próby rozkurczowej. Źródło sprawdzono 8 XII 2026; przypadki nie rozstrzygają jakości badania żadnej osoby.

## 5. Nie łącz procentu z FEV₁ z objętością z FVC

W przykładach dla dorosłych sprawdź oba warunki z tabeli GINA [3] **dla tego samego parametru**. Wzrost FEV₁ może spełnić warunek procentowy, a wzrost FVC warunek objętościowy. Jeżeli żaden parametr osobno nie spełnia obu warunków, nie łącz dwóch części w jeden dodatni wynik. W technicznym opisie ERS/ATS [2] z kolei używa się odpowiedniej wartości należnej tego samego parametru, nie wyjściowej wartości z drugiej kolumny. Ćwiczenie dotyczy odczytu, nie ustalenia rozpoznania ani wyboru procedury.

| Karta | Dane fikcyjne w litrach przed i po leku | Co wolno zapisać według GINA u dorosłych? |
| --- | --- | --- |
| PK1 | FEV₁ 1,20 → 1,38; FVC 3,00 → 3,24. | FEV₁: 15% i 180 ml; FVC: 8% i 240 ml. Dwa różne parametry nie dają łącznie spełnionego kryterium. |
| PK2 | FEV₁ 1,50 → 1,70; FVC 3,00 → 3,24. | FEV₁: ok. 13,33% i dokładnie 200 ml, więc spełnia podany warunek. FVC odczytujemy osobno. |
| PK3 | FEV₁ 1,660 → 1,859; FVC nieudostępnione. | Zmiana FEV₁ wynosi 199 ml i mniej niż 12%. Nie zaokrąglaj liczb przed porównaniem. Dla FVC brak danych. |
| PK4 | FEV₁ po leku opisano jako nieużyteczne; porównywalne FVC 3,00 → 3,36. | FVC: dokładnie 12% i 360 ml. Wniosek dotyczy FVC; nie przypisuj FEV₁ odpowiedzi ani jej braku. |

W [karcie par kryteriów (CSV)](materialy/4_3_karta_par_kryteriow.csv) oblicz dla każdego dostępnego parametru zmianę w ml oraz procent względem jego własnej wartości wyjściowej. Wariant bez pliku: ułóż dwa oddzielne wiersze dla PK1 i zaznacz osobno, który warunek spełnia każdy parametr. Jeżeli raport podaje wyłącznie zaokrąglone wartości, a rozstrzygnięcie wypada na granicy, nazwij ograniczenie zamiast dopisywać niewidoczną precyzję. W rzeczywistej ocenie interpretacja jakości i znaczenia wyniku należy do właściwego zespołu.

## 6. Metryka przygotowania: przed badaniem i w pracowni to dwa odrębne zapisy

Standard ATS/ERS [1, części *Patient Preparation* i *Bronchodilator Responsiveness Testing*] rozróżnia cel badania, informacje o lekach mogących wpływać na pomiar i procedurę wykonania próby. Przed interpretacją oddziel to, co wiadomo o lekach stosowanych przed wizytą, od tego, co odnotowano o podaniu w pracowni. Pole „przygotowanie” z samym słowem „tak” nie dostarcza daty ostatniego użycia ani szczegółów podania w pracowni. Pusta rubryka nie oznacza „nie przyjęto”; „osoba nie pamięta” też nie znaczy „nie przyjęto”.

| Karta | Dane z fikcyjnego raportu | Uczciwy zapis |
| --- | --- | --- |
| MP1 | W skierowaniu jest lista leków; nie opisano ostatniego użycia. | „Lista dostępna, czas ostatniego użycia nieudokumentowany”. Nie odczytuj listy jako dowodu rzeczywistego przyjęcia lub odstawienia. |
| MP2 | W raporcie obie serie są oznaczone; brak godziny podania w pracowni i godziny drugiej serii. | „Przypisanie serii potwierdzone, odstęp nieudokumentowany”. Jeśli potrzebny jest odczyt zgodności z protokołem, zapytaj pracownię. |
| MP3 | Osoba pamięta przyjęcie leku przed wizytą, ale nie pamięta godziny; pracownia odnotowała własne podanie. | Zachowaj osobno zgłoszenie osoby i wpis pracowni. Nie używaj godziny z pracowni jako czasu dawki sprzed wizyty. |
| MP4 | Dwa pomiary wykonano w innym celu; tylko jeden raport opisuje przygotowanie. | Nazwij cel i pola potwierdzone w każdym raporcie. Różnej dokumentacji nie sprowadzaj do jednego domyślnego protokołu. |

W [karcie metryki przygotowania (CSV)](materialy/4_3_karta_metryki_przygotowania.csv) wpisz osobno cel, źródło wiadomości, informację sprzed badania, podanie w pracowni i granicę wniosku. Zamiast pliku możesz użyć pięciu pól w notatce. Porównaj MP1 z MP2: w pierwszym scenariuszu nieznany jest wcześniejszy kontekst przyjmowania leku, w drugim odstęp wewnątrz samego badania. Nie wyznaczaj na podstawie tych kart schematu przygotowania ani nie doradzaj samodzielnych zmian leczenia. Parametry i interpretacja rzeczywistej próby pozostają po stronie właściwego zespołu.

<a id="przypisanie-manewru-przed-i-po"></a>

### 6.1. Błędna etykieta „przed” lub „po”: korekta nie zmienia pomiaru

**Cel:** sprawdź, czy etykieta na wydruku odpowiada faktycznej kolejności wykonania. Standard [ATS/ERS 2019, „Test Procedure” i „Reported Values”](https://www.aarc.org/wp-content/uploads/2026/06/ers-ats-standardization-of-spirometry.pdf#page=12) [1] przewiduje, że spirometr pozwala operatorowi poprawić oznaczenie manewru między zestawami przed i po podaniu leku. Dzięki temu prawidłowy technicznie manewr nie przepada wyłącznie z powodu omyłki w oznaczeniu. Wyniki raportuje się osobno dla obu zestawów. Opis funkcji urządzenia nie daje odbiorcy raportu uprawnienia do samodzielnej edycji dokumentacji.

| Karta | Dane z fikcyjnego raportu | Odczyt i granica wniosku |
| --- | --- | --- |
| PKM1 | Pierwotna etykieta „przed”. Dziennik pracowni jednoznacznie przypisuje ten sam identyfikator manewru do zestawu po leku. | Przekaż rozbieżność pracowni. W ćwiczeniu odczytaj aktualny, udokumentowany zestaw „po”, jeżeli pracownia potwierdziła korektę. |
| PKM2 | Na wydruku brak etykiety serii i dziennika; manewr ma najwyższe FEV₁ wśród pokazanych prób. | Wartość FEV₁ nie identyfikuje serii. Bez potwierdzenia nie przypisuj manewru do porównania przed–po. |
| PKM3 | Pracownia zatwierdziła korektę: manewr M4 trafia z zestawu „przed” do zestawu „po”. Stary PDF pozostaje w dokumentacji. | Zachowaj identyfikator i powiąż pomiar z właściwą wersją raportu. Nie licz manewru M4 dwukrotnie. |
| PKM4 | Dane źródłowe potwierdzają zestaw „po”, ale pracownia odnotowała ograniczenie jakości FVC tego manewru. | Poprawna etykieta nie zmienia jakości wyniku. Zachowaj osobno przypisanie serii oraz ocenę FVC. |

**Ćwiczenie:** [karta PKM (CSV)](materialy/4_3_karta_przypisania_manewru.csv) i dwa nowe pytania w [banku GIFT](question-bank/4_3.gift). W zapisie dydaktycznym podaj identyfikator manewru, pierwotną etykietę, źródło potwierdzenia oraz status korekty. Po potwierdzonej korekcie porównuj tylko właściwie przypisane zestawy i zachowaj ocenę jakości dla każdego parametru. Przy braku potwierdzenia opisz niepewność. Nie odgaduj etykiety z wielkości FEV₁ lub FVC. To kontrola dokumentacji, nie zalecenie ponawiania badania, czasu oczekiwania ani leczenia. Odczyt źródła 8 XII 2026.

<a id="dwa-punkty-odniesienia-czasu"></a>

### 6.2. Czas od ostatniego manewru a czas od podania leku

**Cel:** rozpoznaj, od którego zdarzenia liczony jest odstęp. W standardzie technicznym [ATS/ERS 2019, „Test Procedure”](https://www.aarc.org/wp-content/uploads/2026/06/ers-ats-standardization-of-spirometry.pdf#page=12) [1] program przy rozpoczęciu pierwszego manewru w serii po leku wyświetla czas od ostatniego manewru w serii przed lekiem. To nie jest automatycznie czas od podania leku. Jeśli potrzebna jest ocena odstępu od podania według protokołu pracowni, punktem wyjścia jest udokumentowana godzina podania w tej samej sesji. Zapis o leku przyjętym przed wizytą nie zastępuje tej godziny.

| Karta | Ostatni manewr przed | Podanie w pracowni | Pierwszy manewr po | Co wolno zapisać |
| --- | --- | --- | --- | --- |
| PCR1 | 09:00 | 09:04 | 09:22 | 22 min od manewru; 18 min od podania. |
| PCR2 | 10:12 | Brak godziny | 10:31 | 19 min od manewru; odstęp od podania nieustalony. |
| PCR3 | Brak godziny | 11:08 | 11:29 | 21 min od podania; odstęp od manewru nieustalony. |
| PCR4 | 12:02 | 12:09 | 12:07 | Dane są niespójne z etykietą „po”. Sprawdź źródło, przypisanie sesji i kolejność zdarzeń; nie zamieniaj różnicy ujemnej na dodatnią. |

**Ćwiczenie:** uzupełnij [kartę PCR (CSV)](materialy/4_3_karta_punktow_odniesienia_czasu.csv), a następnie sprawdź rozróżnienie w [pytaniach GIFT](question-bank/4_3.gift). Zapisz zdarzenie początkowe, końcowe i źródło godziny. Jeżeli w eksporcie jest tylko „czas 22 min” bez nazwy pola lub definicji, nie przypisuj mu punktu początkowego przez domysł. Pokazane godziny są fikcyjne. Nie oznaczają zalecanego odstępu ani nie rozstrzygają jakości manewru, odpowiedzi rozkurczowej lub dalszego postępowania. Odczyt źródła: 8 XII 2026.


<a id="data-manewru-a-sesja"></a>

### 6.3. Data manewru a data wydruku i tożsamość sesji

**Cel:** odtwórz chronologię manewrów bez łączenia pomiarów z różnych sesji. [ATS/ERS 2019, „Reporting”](https://www.aarc.org/wp-content/uploads/2026/06/ers-ats-standardization-of-spirometry.pdf#page=13) [1] wymaga rejestrowania daty i czasu każdego manewru. Godzina wykonania pomaga zweryfikować przypisanie do serii przed i po leku, ale nie zastępuje potwierdzenia sesji, etykiety serii i źródła danych. W porównaniu odrębnych badań pora dnia może mieć znaczenie. Nie jest jednak podstawą do samodzielnej korekty wyniku według stałego procentu.

| Karta | Fikcyjna sytuacja | Co można odczytać | Granica wniosku |
| --- | --- | --- | --- |
| DMR1 | Eksport pokazuje „przed 09:00” z 4 grudnia i „po 09:20” z 5 grudnia; są to różne sesje. | Godziny pozornie dzieli 20 minut, ale pomiary dzieli data i sesja. | Nie zestawiaj tych manewrów jako jednej próby. |
| DMR2 | Wydruk utworzono o 12:00. W sesji A manewr wykonano o 08:53, co potwierdza rejestr aparatu. | 12:00 to czas utworzenia wydruku, 08:53 to czas wykonania manewru. | Do odtworzenia kolejności użyj godziny wykonania. |
| DMR3 | Dwa wiersze mają datę 7 grudnia i godzinę 10:06 podaną z dokładnością do minuty. Brak kolejności, identyfikatora oraz informacji o serii. | Zapis czasu nie rozróżnia pomiarów. | Nie nadawaj etykiet „przed” i „po” na podstawie kolejności w tabeli. |
| DMR4 | Niezależne badania z 2 i 6 grudnia wykonano o 08:15 i 15:10. Raport nie zawiera porównywalnego opisu warunków. | Godzina badania różni się. To informacja o warunkach porównania. | Nie przypisuj różnicy wyłącznie porze dnia i nie stosuj stałej poprawki. |

**Ćwiczenie:** w [karcie DMR (CSV)](materialy/4_3_karta_dat_manewrow.csv) zapisz oddzielnie datę i godzinę wykonania, datę i godzinę utworzenia raportu, sesję i źródło potwierdzenia. Jeżeli rekord nie pozwala ustalić kolejności, oznacz ją jako niepotwierdzoną. [Pytania GIFT](question-bank/4_3.gift) sprawdzają rozpoznanie kuszącej, lecz błędnej pary pomiarów z różnych dni i odróżnienie pomiaru od wydruku. Dane są fikcyjne. To ćwiczenie dokumentacji technicznej, bez oceny wskazań, jakości klinicznej ani decyzji o leczeniu. Źródło sprawdzono 8 XII 2026.

## 7. „Nie spełnia progu” nie kończy oceny klinicznej

Najpierw rozdziel trzy poziomy zapisu: **czy porównanie było możliwe**, **czy zmiana spełniła wskazane kryterium w tej próbie** i **czego nadal nie rozstrzygnięto klinicznie**. ERS/ATS [2] traktuje wynik próby jako opis odpowiedzi fizjologicznej; sama odpowiedź nie rozróżnia wiarygodnie chorób dróg oddechowych. GINA [3, s. 9] wskazuje, że jeśli nie udokumentowano zmienności przepływu, może być potrzebna dalsza ocena, zwłaszcza gdy obraz kliniczny nadal budzi podejrzenie astmy. To ramy interpretacji, a nie instrukcja powtarzania badania ani zmiany leczenia.

| Karta | Fikcyjna sytuacja | Proponowany zapis |
| --- | --- | --- |
| WG1 | Oba parametry mają porównywalną jakość. Raport stosuje kryterium GINA dla dorosłych i żaden parametr go nie spełnia. | „W tej próbie nie osiągnięto wskazanego progu”. Nie pisz „astma wykluczona”. |
| WG2 | Pracownia potwierdza, że FVC po leku jest nieużyteczne. Wynik FEV₁ nie osiąga wskazanego progu. | „FEV₁: próg nieosiągnięty; FVC: brak porównywalnego pomiaru”. Nie zamieniaj ograniczenia FVC na wynik ujemny. |
| WG3 | FEV₁ spełnia techniczne kryterium ERS/ATS, ale brak wystarczającego opisu objawów. | „Stwierdzono odpowiedź FEV₁ według ERS/ATS”. Nie zastępuj tym rozpoznania przyczyny. |
| WG4 | Bieżący pomiar nie wykazuje odpowiedzi według podanego kryterium, ale starszy raport opisuje zmienność. | Zapisz datę, rodzaj pomiaru i kryterium dla obu dokumentów. Jeden aktualny wynik nie unieważnia wcześniejszego udokumentowanego wyniku. |

**Ćwiczenie:** w [karcie granic wniosku (CSV)](materialy/4_3_karta_granic_wniosku.csv) dla każdej sceny ułóż dwa zdania: jedno o wyniku próby i drugie o ograniczeniu. Możesz wykonać zadanie bez pobierania pliku, korzystając z tabeli. Dla WG2 oba zdania powinny odróżniać wynik FEV₁ od braku porównywalnego FVC. O dalszej diagnostyce i warunkach ewentualnego kolejnego pomiaru decyduje uprawniony zespół zgodnie z kontekstem klinicznym i lokalnymi zasadami.

<a id="iloraz-a-odpowiedz-rozkurczowa"></a>

## 8. Zmiana FEV₁/FVC to nie procent odpowiedzi rozkurczowej

**Cel:** rozdziel iloraz opisujący wzorzec przed lub po leku od zmiany konkretnej objętości. W [standardzie ERS/ATS 2022](https://publications.ersnet.org/content/erj/60/1/2101499/) [2] odpowiedź opisuje się oddzielnie dla FEV₁ lub FVC, w odniesieniu do wartości należnej tego samego parametru. Przy odczycie przykładu z [GINA 2026, tabela 1](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8) [3] dla osoby dorosłej ocenia się wzrost FEV₁ lub FVC w odniesieniu do wyniku sprzed leku, z warunkiem procentowym i objętościowym. W żadnym z tych obliczeń nie podstawiaj zmiany FEV₁/FVC. Iloraz i objętości opisują różne informacje.

| Karta | FEV₁ przed → po | FVC przed → po | Odczyt do ćwiczenia |
| --- | --- | --- | --- |
| IZR1 | 2,00 → 2,30 l | 3,00 → 3,60 l | Iloraz maleje z ok. 0,667 do 0,639, choć obie objętości rosną. FEV₁ rośnie o 300 ml. |
| IZR2 | 2,40 → 2,40 l | 3,20 → 3,00 l | Iloraz rośnie z 0,750 do 0,800, bo maleje mianownik. FEV₁ się nie zmienia. |
| IZR3 | 2,00 → 2,24 l | 3,00 → 3,36 l | Iloraz pozostaje równy 2/3. FEV₁ i FVC zmieniają się, więc stały iloraz nie jest dowodem braku odpowiedzi. |
| IZR4 | Brak wartości | Brak wartości | W wydruku są tylko ilorazy 0,66 i 0,70. Bez wartości składowych nie obliczysz zmiany FEV₁ ani FVC. |

**Ćwiczenie:** [karta IZR (CSV)](materialy/4_3_karta_ilorazu_i_zmiany.csv). Zapisz osobno zmianę FEV₁ i FVC w mililitrach oraz zmianę ilorazu. Dla IZR3 wyjaśnij, czemu iloraz się nie zmienił. W IZR4 nazwij brakujące informacje zamiast oszacowywać odpowiedź. To liczby fikcyjne, bez podstaw do rozpoznania choroby, wyboru leku albo weryfikacji jakości rzeczywistej próby.

## 9. Gdy nie ma spirometrii: zmiana PEF nie zastępuje technicznego wyniku FEV₁

GINA 2026 [3,4] opisuje PEF jako mniej wiarygodną alternatywę w sytuacji, gdy spirometria nie jest dostępna; w tabeli dla dorosłych wskazano zmianę PEF o co najmniej 20% względem wartości sprzed leku w odpowiednim kontekście diagnostycznym. Standard ERS/ATS [2] dotyczący technicznej interpretacji odpowiedzi rozkurczowej używa natomiast zmiany FEV₁ lub FVC względem odpowiedniej wartości należnej. Te obliczenia nie są zamienne. Nie przenosimy progu 10% wartości należnej na PEF, nie podstawiamy PEF do pola FEV₁ i nie obliczamy mililitrów objętości z litrów przepływu na minutę.

Pracownia obejmuje wyłącznie gotowe, fikcyjne odczyty opisane jako przed i po leku. Nie przeprowadzamy rzeczywistej próby, nie dobieramy środka farmakologicznego i nie zalecamy wstrzymywania terapii. Dla każdej karty sprawdź tożsamość metody, urządzenia, serii, jednostki i jakość dokumentacji.

| Karta | Dane do odczytu | Granica wniosku |
|---|---|---|
| PBD1 | PEF 300 → 360 L/min | +60 L/min i 20% od wartości wyjściowej; przy założonej porównywalności spełnia wartość graniczną alternatywnego kryterium GINA dla dorosłych. Nie jest technicznym wynikiem BDR FEV₁ ani rozpoznaniem astmy. |
| PBD2 | PEF 400 → 460 L/min | +60 L/min, ale 15%. Taka sama różnica bezwzględna nie oznacza identycznej zmiany względnej. |
| PBD3 | PEF 5,0 L/s przed oraz 360 L/min po | 5,0 L/s to 300 L/min. Rachunkowo +20%, ale warunki i tożsamość urządzenia muszą być potwierdzone. |
| PBD4 | Przed podano FEV₁ 2,10 l, po tylko PEF 450 L/min | Nie można obliczyć zmiany tego samego parametru. |
| PBD5 | PEF 350 L/min sprzed leku, brak pomiaru po leku | Brak obliczalnej odpowiedzi, nie wynik ujemny. |
| PBD6 | PEF 300 rano i 365 L/min wieczorem, brak informacji o podaniu leku | Zmianę czasową można opisać, ale nie jest to udokumentowana para przed/po. Nie stosować do niej progu tej próby. |

Uczestnik wyjaśnia partnerowi różnicę między przepływem wyrażanym w L/min lub L/s a objętością w litrach. W PBD1 i PBD2 zapisuje wartość bezwzględną i procent z użytym mianownikiem. W PBD6 wskazuje brak danych o warunkach i odróżnia pomiar poranny i wieczorny od udokumentowanej odpowiedzi na bronchodilator. [GINA 2026, pełny raport, tabela kryteriów diagnostycznych](https://www.ginasthma.org/wp-content/uploads/2026/05/GINA-2026-Strategy-Report-WMS.pdf#page=29) [4], EN, jest materiałem źródłowym do odczytu, bez kopiowania tabeli. Nie używamy go do samodzielnej kwalifikacji ani wykonywania badania.

## Bibliografia

1. Graham BL, Steenbruggen I, Miller MR, et al. Standardization of Spirometry 2019 Update. Am J Respir Crit Care Med. 2019;200(8):e70–e88. [doi:10.1164/rccm.201908-1590ST](https://doi.org/10.1164/rccm.201908-1590ST).
2. Stanojevic S, Kaminsky DA, Miller MR, et al. ERS/ATS technical standard on interpretive strategies for routine lung function tests. Eur Respir J. 2022;60(1):2101499. [doi:10.1183/13993003.01499-2021](https://doi.org/10.1183/13993003.01499-2021).
3. Global Initiative for Asthma. Summary Guide for Asthma Management and Prevention. 2026. [Tabela 1, kryteria wstępnej diagnostyki](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=8) oraz [dalsza ocena przy nieudokumentowanej zmienności, s. 9](https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf#page=9); sprawdzono 6 gru 2026.

4. Global Initiative for Asthma. [Global Strategy for Asthma Management and Prevention, 2026](https://www.ginasthma.org/wp-content/uploads/2026/05/GINA-2026-Strategy-Report-WMS.pdf#page=29). EN; tabela kryteriów dla dorosłych, PEF jako alternatywa w razie niedostępności spirometrii. Odczyt 26 gru 2026.

**Do uzupełnienia:** niezależna recenzja i pilotaż. Nie przeprowadzono importu Moodle.
