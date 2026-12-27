# 3.6. Dokumentacja badania reumatologicznego

[Spis kursu](course.md) · [Multimedia i H5P](modul-03/03-06/media.md)

> Materiał dydaktyczny do niezależnego przeglądu klinicznego i prawnego. Wszystkie karty są fikcyjne. Nie wykonujemy badań uczestników, nie wydajemy rozpoznań, nie aktualizujemy rzeczywistych kartotek. Cel tematu: 2500–3500 słów.

## 1. Dokumentacja jako odtwarzalna informacja

Dobrze prowadzona dokumentacja pozwala odróżnić informacje zgłaszane przez osobę od obserwacji specjalisty, wyników uzyskanych określoną metodą i interpretacji klinicznej. W reumatologii szczególnie ważne jest rozdzielenie strony ciała, okolicy anatomicznej, okoliczności obserwacji i zmian w czasie. Późniejsze porównanie wymaga wiedzy, czy dwie notatki odnoszą się do tego samego miejsca i porównywalnego sposobu oceny. Samo określenie „lepiej” nie informuje, co się zmieniło ani kto stwierdził zmianę.

Rzecznik Praw Pacjenta [1] przypomina, że pacjent ma prawo do dostępu do dokumentacji dotyczącej jego zdrowia i świadczeń. Rzetelny wpis jest ważny zarówno dla ciągłości opieki, jak i dla zrozumienia informacji przekazywanej pacjentowi. Polskie rozporządzenie dotyczące dokumentacji medycznej (tekst jednolity Dz.U. 2026 poz. 1391, § 4) [2] określa zasady wpisów i postępowania z błędnymi wpisami papierowymi. W przypadku omyłki nie skreślamy wpisu w sposób uniemożliwiający zachowanie jego treści; dokumentacja papierowa wymaga adnotacji o przyczynie, daty i oznaczenia osoby dokonującej poprawki. System elektroniczny musi odpowiadać obowiązującym wymaganiom prawnym i procedurom podmiotu. W ćwiczeniu prowadzimy wyłącznie modelowy ślad zmian, nie zastępujący konkretnej konfiguracji systemu EDM.

## 2. Stacja A. Cztery warstwy informacji

Uczestnik otrzymuje fikcyjny zapis: „Od trzech dni, według relacji osoby, trudniej zapinać guziki. W karcie obok zapisano 12, bez jednostki i strony. Brak wyniku oceny po drugiej stronie”. Na osobnych kartkach wypisuje relację, ewentualny zapis obserwacji, brakujące metadane oraz informację wymagającą wyjaśnienia. Liczba pozbawiona opisu nie jest interpretowana jako pomiar określonej cechy. Nie dopisujemy rozpoznania z braku danych.

| Warstwa | Przykład poprawnego zapisu | Typowa pułapka |
|---|---|---|
| Relacja | Osoba zgłasza trudność podczas zapinania guzików. | Zamiana relacji na wynik testu |
| Wynik | W modelowej karcie widnieje 12, bez jednostki. | Domyślna jednostka albo przypisanie strony |
| Kontekst | Nie podano metody ani daty uzyskania liczby. | Przyjęcie daty wydruku za datę obserwacji |
| Wyjaśnienie | Ustalenie metryki ze źródłem przez uprawniony zespół. | Uzupełnienie braków zgadywaniem |

Porównaj zapis z **[H5P: mapa wpisu](modul-03/03-06/mapa_wpisu.h5p)**: hotspoty pokazują cztery warstwy, a animowana sekwencja obrazuje ich uporządkowanie. Tekstową alternatywą jest powyższa tabela; animacja nie jest potrzebna do zaliczenia.

## 3. Stacja B. Sześć przypadków dokumentacyjnych

W parach jedna osoba otrzymuje fikcyjną kartę, druga weryfikuje zapis pod kątem źródła, czasu i tego, czy wniosek nie przekracza danych. Role zmieniamy co dwie karty. Nie korzystamy z własnych pomiarów, historii rodzinnych ani dokumentów klinicznych.

| Karta | Materiał modelowy | Odpowiedź i uzasadnienie |
|---|---|---|
| RD1 | Nagłówek mówi o lewej dłoni, opis o prawej. | Odnotować rozbieżność i odnaleźć właściwego autora do wyjaśnienia. Nie wybierać strony samodzielnie. |
| RD2 | „Bez zmian” bez punktu odniesienia. | Odnaleźć wcześniejszy porównywalny zapis albo oznaczyć brak podstawy porównania. |
| RD3 | Wynik uzyskano wcześniej, dokument wydrukowano dziś. | Oddzielić datę obserwacji od daty udostępnienia. |
| RD4 | Pole sztywności jest niewypełnione. | Nie zastępować pustego pola wartością zero, nie zakładać zaprzeczenia. |
| RD5 | W wersji papierowej błędnie przepisano numer fikcyjnej karty. | W dokumentacji rzeczywistej korekta przez uprawnioną osobę zgodnie z § 4; w modelu zachować pierwotny zapis, przyczynę, datę i autora poprawki. |
| RD6 | Przekazano wiadomość z opisem ciężkiego nagłego pogorszenia, odbiorca nie potwierdził odbioru. | W rzeczywistym zagrożeniu natychmiast wezwać właściwą pomoc (112/999), nie czekać na uzupełnienie dokumentacji. W modelu odnotować brak potwierdzenia. |

## 4. Stacja C. Przekazanie i sprawdzenie zrozumienia

W materiałach TeamSTEPPS AHRQ [3] przedstawiono komunikację z potwierdzeniem zrozumienia między członkami zespołu. W symulacji uczestnik A przekazuje: „Karta RD1 zawiera rozbieżność stron, wyniku nie wyjaśniono”. Uczestnik B powtarza własnymi słowami, że rozbieżność pozostaje niewyjaśniona. A potwierdza lub poprawia rozumienie przekazu. Wyrażenie „wiadomość wysłana” nie jest równoznaczne z „potwierdzono poprawne zrozumienie”. Podobnie elektroniczne potwierdzenie dostarczenia nie zastępuje merytorycznego potwierdzenia.

~~~mermaid
flowchart TD
 A[Wpis modelowy] --> B[Źródło i czas]
 B --> C[Opis i granica wniosku]
 C --> D[Przekazanie właściwej osobie]
 D --> E[Potwierdzenie znaczenia]
 E --> F[Udokumentowanie statusu]
~~~

Alternatywa tekstowa: zachowaj źródło i czas, oddziel opis od wniosku, przekaż informację uprawnionej osobie, sprawdź jej zrozumienie i zapisz faktyczny status. Schemat nie stanowi procedury postępowania w stanie nagłym.

## 5. Rachunek kompletności i kryteria oceny

W zestawie 30 kart 23 mają oznaczenie strony, 21 datę obserwacji, 17 oba pola. Uzupełnione oba: 17/30 = 56,7% po zaokrągleniu do jednego miejsca; co najmniej jedno: 23 + 21 − 17 = 27 kart, 90%; żadnego: 3 karty, 10%. Wskaźnik dotyczy kart umownych, nie pacjentów ani częstości choroby. Jedna osoba może mieć kilka dokumentów.

Przyznaj po dwa punkty za każdą kartę RD1–RD6: jeden za poprawne rozróżnienie danych i niepewności, drugi za uzasadnienie. Cztery punkty za rachunek i wyjaśnienie mianownika, dwa za zachowanie prywatności i dwa za prawidłowe rozróżnienie przekazania od potwierdzenia. Osiągnięcie punktacji dydaktycznej nie nadaje uprawnień klinicznych. Nie wykorzystujemy rzeczywistych kartotek. Recenzja prowadzącego i pilotaż Moodle pozostają otwarte.

## 6. Pracownia D. Odróżnienie oceny funkcji od relacji o codzienności

W dokumentacji reumatologicznej mogą występować zarówno wyniki badania, jak i informacje o codziennym funkcjonowaniu. [WHO ICF – przewodnik, s. 11–12](https://cdn.who.int/media/docs/default-source/classification/icf/icfbeginnersguide.pdf) [4] rozróżnia wykonanie w rzeczywistym środowisku od zdolności rozpatrywanej w środowisku ujednoliconym. Pierwsze może uwzględniać dostępny sprzęt i pomoc innych osób. Odrębne pytania o warunki wykonania są ważne, ponieważ różnica pomiędzy zapisem z gabinetu a relacją z domu nie musi wynikać z błędu którejkolwiek osoby ani nie musi wskazywać na zmianę procesu chorobowego. Nie przypisujemy automatycznie kwalifikatorów ICF na podstawie pojedynczego pomiaru lub ogólnego zdania o dolegliwościach.

W fikcyjnej karcie zapisano, że osoba deklaruje samodzielne przygotowanie posiłku w domu z użyciem odpowiednio zorganizowanego stanowiska. W innym dokumencie zapisano wynik czynności wykonanej w warunkach gabinetowych. Uczestnik przygotowuje dwa osobne pola, wskazuje odmienny kontekst i brak informacji potrzebnych do bezpośredniego porównania. Nie rozstrzyga, czy osoba jest ogólnie samodzielna, i nie zmienia opisu wcześniejszej oceny. Nie zastępuje relacji o potrzebie wsparcia wynikiem pomiaru siły.

### Stacja D1. Zachowanie statusu czynności

[RPP – Elektroniczna Dokumentacja Medyczna może zwiększyć bezpieczeństwo pacjenta](https://www.gov.pl/web/rpp/elektroniczna-dokumentacja-medyczna-moze-zwiekszyc-bezpieczenstwo-pacjenta) [5] przypomina znaczenie zgodności dokumentacji z rzeczywiście udzielonymi świadczeniami. W fikcyjnym modelu można osobno zapisać „próba nie została wykonana”, „odnotowano brak wyniku”, „próby nie ukończono” i „wynik opisano”. Nie zastępujemy tych stanów automatycznie zerem. Jeżeli przyczyna braku nie została podana, pozostaje nieustalona. Prowadzący nie zleca badania na uczestnikach ani nie ocenia indywidualnych kompetencji klinicznych.

### Stacja D2. Sześć kart decyzji

| Karta | Dane modelowe | Właściwe rozwiązanie |
|---|---|---|
| RD7 | W domu korzystano z pomocy, w karcie gabinetowej brak danych o pomocy. | Rozdzielić warunki i nie porównywać bez wyjaśnienia. |
| RD8 | Pole wyniku jest puste; brak informacji o wykonaniu próby. | Oznaczyć brak; nie wpisywać, że próba była prawidłowa lub niewykonana. |
| RD9 | Próby nie ukończono, a przyczyny nie podano. | Zachować status, nie przypisywać motywu ani rozpoznania. |
| RD10 | Osoba zgłasza inną trudność w domu niż w pracy. | Zachować oba konteksty, nie uogólniać jednego na drugi. |
| RD11 | Zapis planowanej czynności oznaczono jako wykonaną. | Odróżnić plan od rzeczywistego wykonania i przekazać niezgodność uprawnionej osobie. |
| RD12 | Fikcyjna karta zawiera nagłe ciężkie pogorszenie podczas planowanej oceny. | Przy rzeczywistym zagrożeniu natychmiast wezwać właściwą pomoc 112/999; nie kończyć dokumentu kosztem bezpieczeństwa. |

### Stacja D3. Rachunek statusów

W 25 umownych kartach 16 ma opis źródła, 14 kontekst wykonania, 10 obydwa pola. Udziały: 64%, 56% i 40%. Co najmniej jedno pole: 20/25 = 80%; pięć nie ma żadnego. To audyt kart, nie pomiar funkcjonowania osób. Dwa punkty za każdą kartę RD7–12, cztery za obliczenia oraz nazwanie ograniczenia. Animowana mapa wcześniejszego ćwiczenia pozostaje bez zmian. Nowe karty stanowią jej alternatywne tekstowe rozszerzenie. Recenzja specjalistyczna i pilotaż Moodle pozostają otwarte.

## 7. Pracownia E. Udostępnianie dokumentacji i ochrona informacji

Rzetelne udokumentowanie świadczenia oznacza, że później można bezpiecznie udostępnić właściwe informacje osobie uprawnionej. [Rzecznik Praw Pacjenta – sposób pozyskania dokumentacji][6] opisuje uprawnienia pacjenta i osoby przez niego upoważnionej oraz różne formy udostępnienia. Prawo dostępu nie jest równocześnie zezwoleniem na swobodne przesyłanie danych do dowolnej osoby. Przy udostępnianiu elektronicznym należy uwzględnić bezpieczny kanał oraz weryfikację odbiorcy zgodnie z odpowiednią procedurą. [RPP – udostępnianie wyników drogą elektroniczną][7] zwraca uwagę na szczególną ochronę informacji o zdrowiu. Nie ustalamy w kursie podstawy prawnej konkretnego przetwarzania danych, zakresu upoważnienia prawdziwej osoby ani nie dokonujemy rzeczywistego udostępnienia.

### Stacja E1. Rozdziel cztery pytania

| Pole | Pytanie do fikcyjnego wniosku | Typowy błąd |
|---|---|---|
| Uprawniona rola | Czy znany jest status osoby wnioskującej? | Uznanie każdego członka rodziny za uprawnionego |
| Zakres | O jakie dokumenty osoba wystąpiła? | Przekazanie dokumentów niezwiązanych z wnioskiem |
| Kanał | Czy sposób udostępnienia jest bezpieczny i właściwy? | Publiczny odsyłacz do danych medycznych |
| Status | Czy udostępnienie rzeczywiście nastąpiło? | Utożsamianie przygotowanej kopii z przekazaniem |

Wzorcowa modelowa notatka brzmi: „Wniosek dotyczy określonej części dokumentacji; status uprawnienia i bezpieczny sposób przekazania wymagają potwierdzenia przez właściwy podmiot”. Nie oznacza odmowy ani decyzji o udostępnieniu.

### Stacja E2. Sześć przypadków o prywatności

| Karta | Sytuacja fikcyjna | Odpowiedź i uzasadnienie |
|---|---|---|
| RD13 | Pacjent prosi o dotychczasowe wyniki, choć opis leczenia jeszcze trwa. | Nie utożsamiać trwającej opieki z brakiem prawa dostępu; przekazać wniosek właściwemu podmiotowi. |
| RD14 | Osoba podaje, że jest krewnym, bez informacji o uprawnieniu. | Nie przekazywać dokumentacji na podstawie samego pokrewieństwa; ustalić właściwą rolę. |
| RD15 | Wniosek zgłosiła osoba upoważniona, jednak zakres nie jest jasny. | Zweryfikować zakres u właściwego podmiotu, nie tworzyć dodatkowych wymogów przez domysł. |
| RD16 | Zrzut z systemu obejmuje też obce karty. | Nie kopiować go do materiału edukacyjnego; w ćwiczeniu użyć wyłącznie danych syntetycznych. |
| RD17 | Przygotowano modelowy plik, ale nie odnotowano przekazania. | Status „przygotowano”; nie stwierdzać dostarczenia. |
| RD18 | Fikcyjna notatka opisuje zagrożenie zdrowia, a pracownik skupia się na formularzu. | W prawdziwym nagłym zagrożeniu natychmiast wezwać właściwą pomoc; dokumentowanie nie zastępuje działań ratunkowych. |

### Stacja E3. Kontrola śladu informacji

Uczestnik przygotowuje neutralną, fikcyjną kartę z identyfikatorem wniosku, zakresem, statusem i odpowiedzialną rolą. Nie wykorzystuje numerów PESEL, dat urodzenia, adresów, dokumentów zdrowotnych ani prawdziwych kontaktów. Prowadzący ocenia dwa punkty za każdą kartę RD13–18 i cztery za rozróżnienie czterech pól. Zachowano mapę H5P wcześniejszych warstw dokumentacyjnych; nowa tabela jest samodzielnym ćwiczeniem tekstowym, nie instrukcją obsługi realnego systemu.

[6]: https://www.gov.pl/web/rpp/sprawdz-w-jaki-sposob-mozna-pozyskac-dokumentacje-medyczna
[7]: https://www.gov.pl/web/rpp/dokumentacja-medyczna-udostepnianie-wynikow-badan-droga-elektroniczna-e-mail

## 8. Pracownia F. Rodzaj miary wyniku i źródło oceny

W dokumentowaniu chorób reumatologicznych mogą występować różne rodzaje danych o objawach i funkcji. [FDA – Patient-Focused Drug Development Glossary][8] rozróżnia między innymi wynik zgłaszany bezpośrednio przez pacjenta (PRO), ocenę klinicysty (ClinRO), relację obserwatora niebędącego klinicystą (ObsRO) i wynik standaryzowanego zadania (PerfO). Są to pojęcia stosowane w ocenie wyników klinicznych i badaniach, nie automatyczne kategorie każdego wpisu w polskiej dokumentacji. W szczególności nie każda swobodna wypowiedź stanowi wynik zwalidowanego narzędzia PRO. Aby poprawnie porównywać wyniki, trzeba ustalić, kto dostarczył informacji, jakiego pojęcia dotyczy ocena, jakie narzędzie i wersję wykorzystano oraz w jakim czasie. 

[Wytyczna FDA dotycząca doboru miar wyników klinicznych][9] przedstawia potrzebę dopasowania celu i właściwości miary do pytania badawczego. Nie korzystamy z tych materiałów w celu samodzielnego doboru skali dla rzeczywistego pacjenta. Oceniane są wyłącznie fikcyjne opisy. Głos osoby dotyczący bólu lub trudności nie powinien zostać zastąpiony przypuszczeniem obserwatora; również ocena strukturalna i obserwacja funkcji są odrębne.

### Stacja F1. Cztery karty źródeł

| Karta | Modelowy zapis | Czego nie należy dopowiadać |
|---|---|---|
| A | Odpowiedź osoby na określone pytanie o dolegliwość | Wyniku innej skali lub rozpoznania |
| B | Ocenę obserwowalnej cechy zapisał klinicysta | Tego, jak osoba subiektywnie odczuwa ból |
| C | Opiekun odnotował zachowanie w domu | Samodzielnej deklaracji osoby o bólu |
| D | Zapis wyniku ujednoliconego zadania | Funkcji we wszystkich innych warunkach |

Uczestnik wskazuje źródło, rodzaj informacji i braki. Nie odtwarza zastrzeżonych formularzy i nie przeprowadza rzeczywistych prób.

### Stacja F2. Sześć przypadków porównania

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| RD19 | Wypowiedź pacjenta została zastąpiona interpretacją opiekuna. | Zachować odrębne źródła i zaznaczyć różnicę. |
| RD20 | Podano wynik narzędzia bez wskazania jego wersji. | Nie zakładać porównywalności z inną wersją. |
| RD21 | Wynik zadania uznano za samoocenę dolegliwości. | Rozdzielić pojęcie i sposób pozyskania danych. |
| RD22 | Dwie skale mają zakres liczbowy 0–10, ale dotyczą różnych cech. | Nie utożsamiać liczb bez potwierdzenia konstruktu. |
| RD23 | Nie uzyskano odpowiedzi na pytanie. | Zachować brak; nie wpisywać wartości minimalnej. |
| RD24 | Porównanie dotyczy odmiennych warunków i czasu. | Opisać metryki oraz ograniczenie, nie ustalać progresji choroby. |

### Stacja F3. Neutralne przekazanie

Przygotuj zdanie: „W dwóch dokumentach zastosowano różne źródła oceny; nie potwierdzono porównywalności wyników”. Uzasadnij je na kartach, nie oceniając stanu zdrowia. Dwa punkty za każdą kartę RD19–24 i cztery za uzasadnienie granicy wniosku. Zachowano wcześniejszy H5P; tabela stanowi jego tekstowe pogłębienie. Recenzja i pilotaż pozostają otwarte.

[8]: https://www.fda.gov/drugs/development-approval-process-drugs/patient-focused-drug-development-glossary
[9]: https://www.fda.gov/media/159500/download

## 9. Pracownia G. Okres odniesienia i niepełne wyniki narzędzi oceny

W dokumentowaniu funkcjonowania ważna jest nie tylko nazwa narzędzia, lecz także dokładne określenie tego, jakiego okresu dotyczy odpowiedź. Pytanie o dzisiejsze odczucie i pytanie o przeciętne odczucia w dłuższym okresie mogą dostarczyć odmiennych informacji, mimo że obie odpowiedzi wykorzystują taką samą skalę liczbową. [FDA – Selecting, Developing, or Modifying Fit-for-Purpose Clinical Outcome Assessments, rozdział IV][10] omawia znaczenie okresu przypominania, właściwości pomiaru, wersji narzędzia i zasad obliczania wyniku z niepełnych odpowiedzi. Dokument dotyczy przede wszystkim oceny w badaniach nad produktami medycznymi, ale pomaga rozumieć różnice w charakterze źródeł. Nie jest polską normą prowadzenia dokumentacji ani instrukcją samodzielnego doboru skali dla rzeczywistej osoby.

[COSMIN Reporting Guideline 2.0, opracowanie objaśniające][11] rozróżnia właściwości miary, takie jak trafność, rzetelność i zdolność do odzwierciedlania zmian w badanym konstrukcie. Nie przypisujemy tych właściwości automatycznie każdemu formularzowi, który zawiera liczby. Wartość uzyskana po zmianie wersji, języka lub sposobu rejestrowania może wymagać odrębnej oceny porównywalności. W ćwiczeniu nie przyjmujemy rzeczywistych informacji o stanie zdrowia i nie stosujemy formularzy chronionych prawem autorskim.

### Stacja G1. Porównanie dwóch zakresów czasu

Prowadzący przekazuje dwie wymyślone karty, na których podano ten sam przedmiot oceny, lecz w pierwszej pytanie dotyczy chwili obecnej, a w drugiej typowego doświadczenia w minionym tygodniu. Obie mają etykietę „4”, ale tożsamość liczby nie dowodzi identyczności doświadczenia. W trzeciej karcie zmieniono okres pytania i pozostawiono dawną nazwę. Zadanie polega na przygotowaniu poprawnego opisu każdego dokumentu. Modelowy wynik: „W dwóch dokumentach podano taką samą wartość dla odmiennych okresów odniesienia. Bez potwierdzenia porównywalności nie można określić zmiany mierzonej cechy”. Nie przeliczamy wyników między skalami i nie określamy aktywności choroby.

| Pole | Pierwsza karta | Druga karta |
|---|---|---|
| Okres odniesienia | Chwila obecna | Miniony tydzień |
| Umowna wartość | 4 | 4 |
| Zakres wniosku | Opis ze wskazanego momentu | Podsumowanie wskazanego okresu |
| Ograniczenie | Nie opisuje całego tygodnia | Nie musi opisywać chwili obecnej |

### Stacja G2. Sześć kart decyzji

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| RD25 | Formularz zmieniono z okresu dobowego na tygodniowy bez aktualizacji metryki. | Zachować różne wersje i okresy; nie deklarować porównywalności. |
| RD26 | Jednego pytania nie uzupełniono, system ręcznie wstawia zero. | Oznaczyć brak; zasady scoringu muszą wynikać z właściwej instrukcji. |
| RD27 | W opisie skali wyższa liczba ma odwrotne znaczenie niż w innej skali. | Nie przypisywać tej samej interpretacji na podstawie zakresu liczbowego. |
| RD28 | Wartość częściowa została zapisana jako pełny wynik bez oznaczenia. | Wyjaśnić kompletność i właściwy sposób raportowania. |
| RD29 | W dwóch raportach użyto odmiennych wersji językowych z nieustaloną porównywalnością. | Zachować metryki, odnotować brak; nie umniejszać przekazanej relacji. |
| RD30 | Zmianę wartości między kartami utożsamiono z pewną zmianą stanu zdrowia. | Rozdzielić rzeczywistą zmianę, warunki oceny i niepewność pomiaru. |

### Stacja G3. Praktyczne obliczenie kompletności, nie scoringu

Przygotuj trzy syntetyczne formularze zawierające po osiem miejsc na odpowiedzi. Karta A ma osiem odpowiedzi, B sześć i dwa puste pola, C cztery i cztery puste pola. Kompletność wynosi 100%, 75% i 50%; dla całego zbioru 18/24 = 75%. W żadnej karcie nie podano zasad obliczania jej wyniku. Nie wolno obliczać wyniku klinicznego przez dodawanie albo uśrednianie udzielonych odpowiedzi, ani uzupełniać braków zerem. Liczność odpowiedzi nie oznacza nasilenia dolegliwości. W realnej skali do obliczenia wskaźnika potrzebna jest właściwa instrukcja, a wnioski kliniczne wymagają odpowiedniej oceny.

### Stacja G4. Korekta komunikatu

Zapisz w notatce osobno zakres czasu, wersję, status kompletności i nieustaloną porównywalność. Druga osoba wskazuje, czy poprawiony tekst nie wprowadza wyniku, którego nie dostarczono. Po dwa punkty za RD25–30, cztery za rachunek i dwa za uzasadnienie ograniczenia. Ocena dotyczy pracy z kartami; nie kwalifikuje do przeprowadzania rzeczywistych ocen. Dotychczasowy H5P pozostaje powiązany z mapą wpisu. Powyższe stacje są jego tekstowym rozszerzeniem.

[10]: https://www.fda.gov/media/159500/download#page=28
[11]: https://www.cosmin.nl/wp-content/uploads/EE-document_final-version-website.pdf#page=6

## Źródła

1. Rzecznik Praw Pacjenta. [Prawo do dokumentacji medycznej](https://www.gov.pl/web/rpp/prawo-do-dokumentacji-medycznej), PL.
2. Minister Zdrowia. [Tekst jednolity rozporządzenia w sprawie dokumentacji medycznej, Dz.U. 2026 poz. 1391](https://eli.gov.pl/api/acts/DU/2026/1391/text/O/D20261391.pdf), § 4, PL; przed zastosowaniem prawnym sprawdzić aktualne zmiany.
3. AHRQ. [TeamSTEPPS: Check-Back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html), EN; materiał i przykłady wideo do analizy potwierdzania informacji, nie polska norma prawna.

4. WHO. [Towards a common language for functioning, disability and health: ICF](https://cdn.who.int/media/docs/default-source/classification/icf/icfbeginnersguide.pdf), s. 11–12, EN.
5. Rzecznik Praw Pacjenta. [Elektroniczna Dokumentacja Medyczna może zwiększyć bezpieczeństwo pacjenta](https://www.gov.pl/web/rpp/elektroniczna-dokumentacja-medyczna-moze-zwiekszyc-bezpieczenstwo-pacjenta), PL.

6. RPP. [Sprawdź, w jaki sposób można pozyskać dokumentację medyczną](https://www.gov.pl/web/rpp/sprawdz-w-jaki-sposob-mozna-pozyskac-dokumentacje-medyczna), PL.
7. RPP. [Udostępnianie wyników badań drogą elektroniczną](https://www.gov.pl/web/rpp/dokumentacja-medyczna-udostepnianie-wynikow-badan-droga-elektroniczna-e-mail), PL.

8. FDA. [Patient-Focused Drug Development Glossary](https://www.fda.gov/drugs/development-approval-process-drugs/patient-focused-drug-development-glossary), EN.
9. FDA. [Selecting, Developing, or Modifying Fit-for-Purpose Clinical Outcome Assessments](https://www.fda.gov/media/159500/download), EN.

10. FDA. [Selecting, Developing, or Modifying Fit-for-Purpose Clinical Outcome Assessments, rozdział IV](https://www.fda.gov/media/159500/download#page=28), EN.
11. COSMIN. [Explanation & Elaboration document of the COSMIN Reporting Guideline 2.0](https://www.cosmin.nl/wp-content/uploads/EE-document_final-version-website.pdf#page=6), EN.

Odczytano 27.12.2026. Odsyłacze do źródeł, bez kopiowania obcych materiałów.
