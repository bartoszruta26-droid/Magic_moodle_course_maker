# 3.10. Dokumentowanie badania przedmiotowego

**Status:** szkic do niezależnego przeglądu klinicznego i pilotażu w Moodle. Ćwiczenie polega na redagowaniu fikcyjnych notatek. Nie uczy stawiania rozpoznań, samodzielnej kwalifikacji ani zastępowania lokalnych zasad dokumentowania.

## 1. Cel: inna osoba ma wiedzieć, co zrobiono i co stwierdzono

Po ćwiczeniu uczestnik potrafi:
1. rozróżnić własną obserwację, relację osoby badanej i informację z wcześniejszego zapisu;
2. opisać metodę, obszar i stronę bez dopisywania wyniku niezbadanemu obszarowi;
3. wskazać warunki i ograniczenia istotne dla porównania kolejnych zapisów;
4. osobno ująć spostrzeżenie i wniosek wymagający dalszej oceny.

Podręcznik *Clinical Methods* odróżnia oglądanie, badanie palpacyjne, opukiwanie i osłuchiwanie klatki piersiowej [1]. W tym warsztacie każdą obserwację przypisuj do tej czynności, której naprawdę dotyczy. Ogólny opis czynności nie jest aktualną wytyczną kliniczną. Brytyjska norma zawodowa GMC podkreśla czytelność, dokładność i bliskość zapisu względem zdarzenia; jako elementy zwykle istotne wskazuje m.in. odpowiednie ustalenia kliniczne, autora oraz czas utworzenia [2]. Przywołano ją jako punkt odniesienia do nauki, nie jako polski akt prawny ani instrukcję dla wszystkich zawodów.

## 2. Znaczenie krótkich sformułowań

| Zapis | Co wolno z niego wnioskować | Czego nie dopisywać |
| --- | --- | --- |
| „W prawym dolnym polu tylnym zapisano określoną cechę osłuchową” | Opis dotyczy danej strony, obszaru i metody. | Że ustalono przyczynę albo że lewa strona była prawidłowa. |
| „Tylne pola niebadane; osoba nie mogła przyjąć pozycji” | Ocenę w tym obszarze ograniczały warunki badania. | „Obustronnie bez zmian”. |
| „Osoba zgłasza gorszą tolerancję wysiłku” | To relacja osoby badanej, z jej zakresu doświadczenia. | Że samodzielnie zmierzono tolerancję wysiłku. |
| „Poprzednia notatka nie określa strony; dziś cechę opisano po prawej” | Dzisiejszy zapis jest umiejscowiony. | Że wynik po prawej stronie jest nowy lub że różnica została potwierdzona. |

~~~mermaid
flowchart TD
    A["Ustal źródło i czas informacji"] --> B["Zapisz metodę, stronę i obszar"]
    B --> C{"Czy ocena objęła deklarowany zakres?"}
    C -->|Tak| D["Zapisz wyłącznie zaobserwowany wynik"]
    C -->|Nie| E["Nazwij obszar pominięty i znane ograniczenie"]
    D --> F["Oddziel obserwację od interpretacji"]
    E --> F
~~~

**Wariant tekstowy:** ustal źródło i czas. Następnie zapisz metodę oraz umiejscowienie. Opisz to, co stwierdzono; wskaż odrębnie, czego nie oceniono lub czego nie da się rozstrzygnąć.

## 3. Warsztat: popraw cztery fikcyjne notatki

| Karta | Materiał do odczytu | Co trzeba poprawić |
| --- | --- | --- |
| D1 | Osłuchiwanie objęło przednie pola. W szkicu wpisano „całość klatki bez odchyleń”. | Ogranicz zapis do zbadanych pól. Nie dopisuj wyniku dla pól tylnych. |
| D2 | W opukiwaniu po prawej opisano cechę, ale w przekazaniu wpisano ją jako wynik osłuchiwania. | Przywróć właściwą metodę i umiejscowienie; nie zmieniaj obserwacji w rozpoznanie. |
| D3 | Osoba zgłasza zmianę, a autor notatki nie wykonał pomiaru. | Wskaż relację osoby oraz brak pomiaru; nie wpisuj zera ani normy. |
| D4 | Poprzedni i bieżący zapis dotyczą różnych pozycji, a wcześniejszy nie podaje obszaru. | Opisz warunki i ograniczoną porównywalność; nie nazywaj tego poprawą ani pogorszeniem bez dalszych danych. |

Pracuj na [karcie zapisu badania (CSV)](materialy/3_10_karta_zapisu_badania.csv) albo na papierze. Ułóż zwięzłe zdanie o tym, co wiadomo, i drugie o ograniczeniu. Partner wskazuje, czy z notatki można odtworzyć źródło, miejsce i warunki obserwacji. Uczestnicy nie wprowadzają prawdziwych danych osobowych. [Siedem pytań GIFT](question-bank/3_10.gift) służą do samokontroli.

### 3.1. Kiedy dwie liczby są porównywalnymi obserwacjami?

Dwie notatki mogą podawać częstość oddechów w tej samej jednostce, lecz opisywać odmienne warunki: inną fazę aktywności, inny sposób uzyskania liczby albo inny czas obserwacji. Zapis „oddechy/min” nie mówi sam, czy liczbę policzono, odczytano z urządzenia czy przejęto z wcześniejszej dokumentacji. Cecha jakościowa, np. „oddech okresowo nieregularny” w opisanym czasie, odpowiada na inne pytanie i nie zastępuje wartości ilościowej.

Badanie eksperymentalne Hilla i współautorów u dorosłych wykazało różnice oszacowań związane m.in. z długością obserwacji [3]. Używamy go tu, aby uzasadnić zapis metody i czasu oraz ostrożność przy porównaniach. Nie przenosimy liczbowych efektów na poszczególnych pacjentów i nie wyprowadzamy z tego badania progów ani instrukcji prowadzenia oceny.

| Karta | Fikcyjna notatka | Co można porównać? |
| --- | --- | --- |
| M1 | W obu zapisach widnieje 18/min, ale pierwszy dotyczy spoczynku, drugi okresu po aktywności. | Zgodna jest wartość liczbowa. Nie oznacza to zgodnych warunków ani niezmienionego stanu. |
| M2 | W pierwszym zapisie jest liczba z urządzenia, w drugim liczba uzyskana ręcznie, bez opisu okna obserwacji. | Oznacz odrębne źródła i brak opisu metody. Nie interpretuj samej różnicy jako zmiany stanu. |
| M3 | W notatce wpisano „nieregularny rytm” bez wartości ilościowej. | Zachowaj obserwację jakościową. Nie dopisuj liczby ani nie zakładaj, że częstość oceniono. |
| M4 | Wcześniejszą wartość przeniesiono z notatki poprzedniego dnia. W bieżącej ocenie pomiaru nie wykonano. | Zachowaj datę i źródło poprzedniej wartości. Nie zapisuj jej jako bieżącego pomiaru. |

Przy pomocy [karty kontekstu liczby (CSV)](materialy/3_10_karta_kontekstu_liczby.csv) wypisz: **wartość i jednostkę / rzeczywiste źródło / moment i warunki / element, którego brakuje**. Następnie sformułuj jeden wniosek, który jest możliwy na podstawie danych. To analiza fikcyjnych zapisów, nie ćwiczenie kliniczne na uczestnikach.

### 3.2. Jak zachować rzetelność nazewnictwa osłuchowego?

Termin osłuchowy opisuje zaobserwowaną cechę. Jeżeli w notatce nazwano ją jednym słowem, sprawdź, czy podano miejsce i fazę oddechu, o ile je odnotowano. Wypowiedź pacjenta „słyszę świst” zapisz jako relację. Nie zamieniaj jej automatycznie w udokumentowaną obserwację osłuchową.

W badaniu Melbye i współautorów dwunastu lekarzy klasyfikowało dźwięki z nagrań. Zgodność ocen była wyższa przy szerszych kategoriach niż przy niektórych bardziej szczegółowych rozróżnieniach [4]. To wynik dotyczący zgodności opisów w warunkach badania, nie dowód trafności rozpoznań u konkretnych pacjentów ani sposób na rozstrzygnięcie każdego sporu o nazewnictwo. Ćwiczenie uczy zachowywać dokładność, którą rzeczywiście uzasadnia zapis, bez dopisywania szczegółów.

| Karta | Fikcyjna sytuacja | Jak zapisać to wiernie? |
| --- | --- | --- |
| O1 | Osoba zgłasza świst w domu, a w dokumentacji nie ma wyniku osłuchiwania. | Oddziel relację osoby od stanu dokumentacji. Nie wpisuj ani dodatniego, ani ujemnego wyniku osłuchowego. |
| O2 | Dwóch czytających nagranie różni się co do podtypu dźwięku, lecz zgadza co do szerszej kategorii. | Zachowaj wspólną kategorię i odnotuj rozbieżność. Nie wybieraj podtypu samodzielnie. |
| O3 | W jednym zapisie podano stronę i fazę, w drugim tylko nazwę cechy. | Nie uzupełniaj drugiej notatki informacją z pierwszej bez potwierdzenia, że dotyczy tej samej obserwacji. |
| O4 | Obserwacja po prawej została przepisana jako obustronna. | Przywróć udokumentowaną stronę; o drugiej zapisz tylko to, co rzeczywiście wiadomo. |

Wypełnij [kartę nazewnictwa (CSV)](materialy/3_10_karta_nazewnictwa_osluchowego.csv). Najpierw wskaż **źródło i metodę**, potem miejsce i fazę, jeżeli są znane, a na końcu samą cechę i granicę rozróżnienia. W scenach fikcyjnych nie próbuj rozpoznawać choroby z pojedynczego sformułowania.


### 3.3. 🗂️ Pracownia wersji notatki: korekta, nowe badanie i ślad przekazania

**Czas pracy: 90 minut.** Materiały: wydruk fikcyjnych kart, papier i długopis. Pracujemy na neutralnych etykietach danych, nie na rzeczywistej dokumentacji medycznej. Nie wykonujemy badań przedmiotowych, pomiarów, osłuchiwania, opukiwania ani innych procedur; nie wprowadzamy zmian do żadnego systemu klinicznego i nie diagnozujemy. Ćwiczenie uczy odtworzenia kontekstu obserwacji i rozpoznawania historii informacji. Nie stanowi wzoru prawnego dokumentacji, nie nadaje uprawnień do prowadzenia rejestrów i nie zastępuje procedur właściwej placówki.

**Po zakończeniu uczestnik potrafi:** odróżnić czas zdarzenia od czasu utworzenia i korekty notatki; rozpoznać, kiedy dwa wpisy opisują ten sam epizod i nie są niezależnymi wynikami; zachować przyczynę korekty, źródło oraz numer wersji; rozdzielić pierwotną obserwację od powtórzonego tekstu; odróżnić wysłanie sprostowania od potwierdzenia jego dotarcia; przekazać istotną zmianę zgodnie z regułami bezpieczeństwa i kompetencjami, nie tworząc klinicznego wniosku na podstawie samego przepływu dokumentów.

**1. Trzy czasy i jeden identyfikator zdarzenia.**

Dokumentacja badania może powstawać w wielu etapach. Najpierw ma miejsce obserwacja. Następnie uprawniona osoba sporządza zapis. Dodatkowo może pojawić się potrzeba sprostowania, uzupełnienia lub opisania nowego badania. Czas znajdujący się przy nagłówku dokumentu nie zawsze informuje o czasie wykonania obserwacji, zwłaszcza gdy zapis jest odtworzony z istniejącej notatki albo gdy zgromadzono informacje z różnych źródeł. Dlatego w ćwiczeniu posługujemy się trzema polami:

- **T_zdarzenia:** moment, którego dotyczy obserwacja, o ile został potwierdzony.
- **T_zapisu:** moment sporządzenia notatki lub danej wersji.
- **T_zmiany:** czas sprostowania, uzupełnienia bądź innej modyfikacji zapisu, wraz ze wskazaniem autora modyfikacji i jej zakresu.

Ta konstrukcja jest modelem dydaktycznym. Nazwy pól w prawdziwych systemach różnią się, a sposób dokumentowania wyznaczają obowiązujące przepisy i udokumentowane procedury. Czas zdarzenia nie może zostać arbitralnie zastąpiony aktualnym czasem w chwili podpisywania notatki. Jeżeli nie ma go w źródle, oznaczamy brak lub znany zakres czasu. Nie nadajemy pozornej dokładności, na przykład przez wpisanie godziny 10:00 tylko dlatego, że informacja dotyczyła przedpołudnia.

Identyfikator epizodu pomaga rozróżnić, czy zapis dotyczy tej samej obserwacji czy kolejnego zdarzenia. Samo podobieństwo numeru, treści lub godzin nie wystarcza do połączenia rekordów. W modelu identyfikatory są dostarczone na kartach. W prawdziwej pracy trzeba opierać się na wiarygodnych metadanych i zasadach identyfikacji stosowanych w placówce; kursant nie uzyskuje prawa do edytowania rzeczywistej historii pacjenta.

Rozróżnienie momentów jest istotne także dla bezpieczeństwa. Przykładowo opis świstu odnotowany przy wcześniejszym epizodzie nie staje się wynikiem z obecnej godziny po otwarciu poprzedniego dokumentu. Jeśli obecnie stwierdzono coś innego, mamy do czynienia z dwiema obserwacjami, potencjalnie o różnym zakresie i warunkach. Jeśli natomiast w pierwotnej notatce wskutek pomyłki zapisano niewłaściwą stronę, a kolejne sprostowanie dotyczy tego samego epizodu, nie są to dwie niezależne obserwacje. Zmieniła się dokumentacja, nie powstało nowe badanie.

**2. Integralność informacji a wygoda kopiowania.**

Standard brytyjskiego General Medical Council, część 3 Good medical practice, podkreśla potrzebę rzetelnej, czytelnej dokumentacji tworzonej blisko momentu zdarzenia, z identyfikacją autora oraz czasu. W Polsce tekst jednolity rozporządzenia Ministra Zdrowia dotyczącego dokumentacji medycznej opublikowano jako Dz.U. 2026 poz. 1391. W szczególności jego § 1 ust. 6 obejmuje zasady integralności, identyfikacji autora wpisu i zmian oraz informacje czasowe w systemie teleinformatycznym. Późniejsze rozporządzenie zmieniające z 25.11.2026 (Dz.U. poz. 1573) dotyczy m.in. rodzajów dokumentów i konsultacji. Na dzień sprawdzenia nie zmienia wskazanego § 1 ust. 6. Odnośniki do tekstu jednolitego i nowelizacji pozostawiono jako źródła do dalszej weryfikacji prawnej; ten rozdział nie jest wykładnią prawa dla konkretnego zawodu lub podmiotu.

W praktyce dokumentowanie zdarzeń zależy również od rodzaju dokumentu, statusu wersji, ról i uprawnień użytkowników oraz procedur ochrony danych. Nie istnieje uzasadnione pedagogicznie polecenie „po prostu usuń stary zapis i wpisz prawidłowy”. W przypadku zauważenia błędu właściwa osoba powinna móc go sprawdzić, udokumentować jego zakres i poprawę zgodnie z zasadami. Szkoleniowo modelujemy to przez zachowanie obu kart i wyraźne oznaczenie, która wersja ma aktualny status. Nie pokazujemy obchodzenia mechanizmów kontroli ani rzeczywistego przerabiania zapisów.

Osobną kwestią jest kopiowanie istniejących danych. Skopiowany fragment może być przydatny, o ile jego źródło i czas pozostają jawne, a jego adekwatność do aktualnego kontekstu zostaje sprawdzona przez właściwą osobę. Ryzyko pojawia się, gdy historyczny lub cudzy zapis wygląda jak nowa obserwacja autora. Materiał AHRQ PSNet dotyczący kopiowania oraz automatycznie wstawianego tekstu w elektronicznych rekordach opisuje rzeczywiste problemy z przenoszeniem błędów do kolejnych notatek. Nie chodzi wyłącznie o długość tekstu, lecz o utratę rozróżnienia między zweryfikowanym faktem, informacją historyczną i automatycznym wpisem. [AHRQ PSNet, Copy and Paste Notes and Autopopulated Text in the Electronic Health Records](https://psnet.ahrq.gov/web-mm/copy-and-paste-notes-and-autopopulated-text-electronic-health-record).

**3. 📋 Model kart: cztery wersje, trzy rodzaje zdarzeń dokumentacyjnych.**

Dane są fikcyjne. Cecha K i cecha L to umowne nazwy tekstowe, nie objawy medyczne ani rozpoznania. Ograniczony zakres badania jest już podany w karcie; uczestnik nie wykonuje badania.

| Karta i wersja | ID epizodu | Czas zdarzenia | Czas zapisu | Treść karty |
| --- | --- | --- | --- | --- |
| A / v1 | SIM-310-01 | 09:00 | 09:05 | „Cecha K, prawe pole przednie”, opis osłuchowy |
| B / v2 | SIM-310-01 | 09:00 | 09:25 | Fikcyjny autor EDU-W1 sprostował: „Cecha K, lewe pole przednie”, powód: błąd przepisania strony |
| C / v1 | SIM-310-02 | 10:10 | 10:15 | „Cecha L, lewe pole przednie”, odrębna obserwacja |
| D / szkic | brak potwierdzonego ID | brak danych | 10:20 | Automatycznie wstawiony tekst z A; brak dowodu nowej obserwacji |
| E / wiadomość | SIM-310-01 | odniesienie do 09:00 | 09:07 | Przekazano treść wersji A do odbiorcy R |
| F / wiadomość | SIM-310-01 | odniesienie do 09:00 | 09:30 | Przekazano sprostowanie B do R; dostarczenie i przeczytanie niepotwierdzone |

**Rozwiązany przykład, etap pierwszy:** A i B noszą ten sam identyfikator oraz dotyczą tej samej chwili. W B podano autorstwo i powód sprostowania. W tym modelu obecnie przytaczamy treść B, zachowując informację o poprawie strony. Nie obliczamy „zmiany stanu” między prawą a lewą stroną, ponieważ nie ma dwóch różnych obserwacji. Różnica dotyczyła treści notatki. Możemy jednocześnie pokazać, że wersja A występowała wcześniej; nie należy jednak cytować A jako obowiązującego opisu zdarzenia.

C ma nowy identyfikator epizodu i nowy czas. To odrębna obserwacja, którą należy zachować niezależnie od B. Nie mamy jednak podstawy do wniosku, że cecha K biologicznie „zamieniła się” w cechę L. Różnice obszaru, metody, warunków oraz zakresu oceny wymagają kontekstu. Karty nie zawierają też informacji o obszarze prawym dla nowego epizodu, więc nie możemy dopisać tam wyniku ujemnego.

D jest przykładem szkicu wprowadzonego później niż C. Gdy kursant sortuje pliki wyłącznie według czasu utworzenia, może go błędnie uznać za najnowszą obserwację. Brak potwierdzonego identyfikatora oraz pochodzenie automatycznie wstawionej treści nie pozwalają na taki wniosek. Prawidłowo zachowujemy D jako niezweryfikowany szkic modelowy, przeznaczony do sprawdzenia przez kompetentnego autora. Nie jest trzecią obserwacją ani dowodem, że powróciła cecha K po prawej stronie.

**Rozwiązany przykład, etap drugi:** E i F nie są badaniami przedmiotowymi, lecz zdarzeniami komunikacyjnymi. E dokumentuje przekaz wersji A przed jej sprostowaniem. F dokumentuje wysłanie istotnej zmiany. W tym modelu nie ma potwierdzenia otrzymania korekty przez R. Nie należy zapisać „R wie o korekcie”, ponieważ samo skierowanie wiadomości do odbiorcy tego nie dowodzi. Nie oznacza to także, że R wiadomości na pewno nie otrzymał. Stan brzmi: „wysłano sprostowanie, potwierdzenie odbioru nieudokumentowane”.

W realnej sytuacji sposób oraz pilność przekazania istotnego sprostowania zależą od znaczenia klinicznego, procedur i uprawnień. Gdy informacja jest ważna dla bezpieczeństwa, nie wolno zakładać, że automatyczne odświeżenie notatki wystarczyło. Właściwy zespół dba o przepływ korekty zgodnie z przyjętym kanałem komunikacji. Uczestnik modelu nie wysyła rzeczywistych wiadomości ani nie kontaktuje się z pacjentami.

**4. 🧭 Schemat odczytu wersji i statusu przekazania.**

```mermaid
flowchart TD
 A["Nowy wpis lub korekta opisu"] --> B["Sprawdź ID zdarzenia i źródło"]
 B --> C{"Nowe badanie czy zmiana dokumentu?"}
 C -->|Nowe badanie| D["Odrębne zdarzenie z datą i zakresem"]
 C -->|Korekta| E["Zachowaj identyfikator, wersję, powód i autora"]
 C -->|Nie wiadomo| F["Oznacz nierozstrzygnięte połączenie"]
 D --> G["Sprawdź, co przekazano i komu"]
 E --> G
 F --> G
 G --> H["Przekaż istotną zmianę zgodnie z uprawnieniami i procedurą"]
```

Alternatywa tekstowa: sprawdź identyfikator zdarzenia i źródło zapisu. Ustal, czy występuje nowe badanie, czy korekta istniejącego opisu. W przypadku nowego badania zachowaj odrębne zdarzenie wraz z datą i udokumentowanym zakresem. Dla korekty zachowaj identyfikator, wersję, powód i autora; w razie braku danych oznacz nierozstrzygnięte połączenie. Następnie sprawdź, co przekazano właściwemu odbiorcy oraz czy dostępne jest potwierdzenie. Istotną zmianę przekazuje się w zgodnym z uprawnieniami i procedurą trybie. Gdy ujawniono bezpośrednie zagrożenie zdrowia lub życia, alarm ma pierwszeństwo przed uzupełnianiem diagramu.

**5. Jak napisać krótkie streszczenie bez utraty historii?**

Dobry przekaz o zdarzeniu nie musi powtarzać całej dokumentacji. Powinien odróżnić informację aktualną, wcześniejszą oraz niezweryfikowaną. Nie wstawiamy niepotrzebnych danych osobowych nawet wtedy, gdy są dostępne w źródle. W naszej fikcji identyfikator epizodu jest wystarczający.

Przykładowa notatka: „SIM-310-01, obserwacja 09:00, aktualna karta B v2 z 09:25: cecha K w lewym przednim polu. W A v1 wystąpiła udokumentowana pomyłka strony. Treść A była przekazana o 09:07; o 09:30 wysłano sprostowanie, bez potwierdzenia odbioru. SIM-310-02 to odrębny opis z 10:10. Szkic D z 10:20 nie stanowi zweryfikowanego wyniku nowego badania; wymaga sprawdzenia pochodzenia”. Ten opis zachowuje kolejność i nie zamienia aktualnej wersji w niezależny dowód kliniczny.

W narzędziu AHRQ TeamSTEPPS opis przekazania obejmuje dostarczenie istotnej informacji i możliwość potwierdzenia wspólnego zrozumienia. Nie każda sytuacja wymaga takiego samego formularza; znaczenie i wybór procedury zależą od środowiska opieki. W ćwiczeniu wystarcza pytanie, czy posiadamy dowód, że sprostowanie dotarło do uprawnionego odbiorcy. Brak dowodu jest statusem dokumentacji, a nie oskarżeniem wobec osoby.

**6. Samodzielne zadania i klucz.**

Przeznacz 20 minut na odpowiedzi i 10 minut na omówienie. Jeżeli prowadzący pracuje z dwiema grupami, obie dostają identyczne karty. Nie dopisuje brakujących faktów w trakcie oceny bez oznaczenia ich jako nowy materiał.

1. Wskaż trzy czasy odnotowane w A i B. Podaj, ile odrębnych obserwacji dotyczą te dwa wpisy, i uzasadnij.
2. W C opis dotyczy innego epizodu. Czy do notatki C wolno automatycznie dopisać wynik prawych pól na podstawie A albo B? Wyjaśnij.
3. D sporządzono później niż C. Czy późniejszy czas dokumentu wystarcza do uznania go za najnowszy wynik przedmiotowy? Wskaż dwie informacje wymagające weryfikacji.
4. Wysłanie E potwierdzono w modelowej karcie, a F zapisano jako wysłane bez potwierdzenia odbioru. Napisz dokładny status sprostowania, nie oceniając zachowania odbiorcy.
5. Fikcyjna karta G zawiera „cecha K, strona nieodnotowana”, a późniejszy raport H posiada wzmiankę o stronie, ale nie ma identyfikatora epizodu. Czy można traktować H jako formalną korektę G? Podaj właściwy sposób zapisu braku.
6. W oddzielnej karcie szkoleniowej pojawia się informacja o nagłym ciężkim pogorszeniu oddychania podczas porządkowania dokumentacji. Co ma pierwszeństwo: uzupełnienie historii wersji czy przekaz alarmu? Odpowiedz bez opisu czynności klinicznych.

Klucz:
1. Zdarzenie o 09:00, zapis A o 09:05, korekta/zapis B o 09:25. Jedna obserwacja, dwie wersje, ten sam identyfikator i powód sprostowania.
2. Nie. Odrębny epizod wymaga własnego udokumentowania zakresu; dodatkowo A zawierało błąd. Brak informacji nie jest ujemnym wynikiem.
3. Nie. Sprawdzić identyfikator i źródło treści oraz rzeczywisty moment obserwacji/status szkicu. Sam czas zapisu 10:20 nie wystarcza.
4. „Sprostowanie wersji B wysłane o 09:30 do R, potwierdzenie odbioru nieudokumentowane.” Nie wnioskujemy, że R przeczytał lub zignorował wiadomość.
5. Nie. Brakuje potwierdzenia, że H dotyczy G i jest jego formalnie odnotowaną korektą. Zachować odrębne wpisy oraz zaznaczyć nierozstrzygnięte powiązanie.
6. Natychmiastowy przekaz alarmu właściwemu zespołowi zgodnie z procedurą. Nie opóźniać pomocy dla odtworzenia historii dokumentu.

**Rubryka (12 pkt):** 2 pkt za każde zadanie. Pełne punkty wymagają poprawnego powiązania czasu i identyfikatora, zachowania zakresu obserwacji, rozpoznania szkicu i jego ograniczeń, właściwego statusu przekazania, oznaczenia nieustalonego powiązania oraz nadania alarmowi pierwszeństwa. Jeżeli kursant eliminuje wcześniejsze wersje, tworzy nieudokumentowane wyniki lub opóźnia alarm, zadanie wymaga omówienia i ponownej próby papierowej. Oceniana jest poprawność dokumentowania modelu, nie uprawnienie do wykonywania zawodu.

**7. 📚 Źródła i materiały wieloregionalne — sprawdzenie 25.12.2026.**

- Polska, [rozporządzenie Ministra Zdrowia, tekst jednolity Dz.U. 2026 poz. 1391](https://eli.gov.pl/eli/DU/2026/1391/ogl), polski, 23.10.2026; [nowelizacja Dz.U. 2026 poz. 1573](https://eli.gov.pl/eli/DU/2026/1573/ogl), 27.11.2026. Sprawdzone pod kątem źródła zasad integralności i identyfikacji zmian, nie jako instrukcja prowadzenia każdej formy dokumentacji.
- Wielka Brytania, GMC, [Good medical practice, Domain 3](https://www.gmc-uk.org/professional-standards/the-professional-standards/good-medical-practice/domain-3-colleagues-culture-and-safety), angielski: standard zawodowy, pkt 69–70. Uzasadnienie potrzeby rzetelnego i czasowo osadzonego opisu; nie polski przepis prawny.
- USA, AHRQ PSNet (2023), angielski: [Copy and Paste Notes and Autopopulated Text in the Electronic Health Records](https://psnet.ahrq.gov/web-mm/copy-and-paste-notes-and-autopopulated-text-electronic-health-record). Materiał analityczny przypadków bezpieczeństwa. Zajęcia wykorzystują własny model, nie kopiują rzeczywistych historii.
- USA, AHRQ TeamSTEPPS, [Tool: Handoff](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/handoff.html), angielski, oraz [TeamSTEPPS: Handoff (Subacute Care)](https://www.youtube.com/watch?v=BXUYalA1nmU), edukacyjne wideo z 2015 r. Zadanie dodatkowe: po przeczytaniu opisu lub obejrzeniu filmu, jeśli dostępny, wskazać różnicę między przekazem a jego potwierdzeniem. Nie odtwarzamy klinicznych procedur z filmu, nie kopiujemy nagrania.
- USA, AHRQ, [TeamSTEPPS Patient Videos](https://www.ahrq.gov/teamstepps-program/resources/patient/index.html), angielski: oficjalna strona trzech materiałów edukacyjnych z perspektywą pacjenta lub opiekuna, w tym komunikacją z pulmonologiem. Materiał do dyskusji o wspólnym rozumieniu, nie do gromadzenia prywatnych historii uczestników.

Dla filmów sprawdzono opisy i powiązania instytucjonalne, nie odtwarzanie ani prawa do dalszej dystrybucji. Brak zweryfikowanych dodatkowych materiałów w innych językach nie uzasadnia wprowadzania fikcyjnych odnośników. Żadne nagranie nie jest potrzebne do zaliczenia.

**Wniosek:** historia informacji nie jest tożsama z historią zmian stanu klinicznego. W dokumentacji przedmiotowej należy oddzielić to, co zaobserwowano, od czasu zapisu, korekty, kopiowania i przekazania. Rzetelna notatka pomaga następnej uprawnionej osobie zrozumieć, co naprawdę stwierdzono oraz co pozostaje nieznane.

## 4. Bibliografia i dostępność

Nie dodano nagrania: przykłady, karta CSV i tekstowy opis diagramu pozwalają wykonać zadanie bez odtwarzacza.

1. Tuteur PG. [Chest Examination](https://www.ncbi.nlm.nih.gov/sites/books/NBK368/?report=reader). W: Walker HK, Hall WD, Hurst JW, red. *Clinical Methods: The History, Physical, and Laboratory Examinations*. Wyd. 3. Boston: Butterworths; 1990. Rozdz. 46. Źródło podręcznikowe, EN; odczyt 5 gru 2026.
2. General Medical Council. [Good medical practice. Domain 3: Colleagues, culture and safety](https://www.gmc-uk.org/professional-standards/the-professional-standards/good-medical-practice/domain-3-colleagues-culture-and-safety). Pkt 69–70, prowadzenie zapisów. Brytyjski standard zawodowy, EN; odczyt 5 gru 2026.
3. Hill A, Kelly E, Horswill MS, Watson MO. [The effects of awareness and count duration on adult respiratory rate measurements: an experimental study](https://pubmed.ncbi.nlm.nih.gov/28426897/). J Clin Nurs. 2018;27(3–4):546–554. doi:10.1111/jocn.13861. Badanie pierwotne, abstrakt EN; odczyt 5 gru 2026.
4. Melbye H, Garcia-Marcos L, Brand P, et al. [Wheezes, crackles and rhonchi: simplifying description of lung sounds increases the agreement on their classification](https://doi.org/10.1136/bmjresp-2016-000136). BMJ Open Respir Res. 2016;3(1):e000136. Badanie pierwotne, EN; odczyt 5 gru 2026.
