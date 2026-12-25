# 4.5. Pletyzmografia i ocena objętości płuc

**Status:** szkic do niezależnego przeglądu klinicznego i pilotażu w Moodle. Nie jest instrukcją samodzielnego przeprowadzenia badania ani podstawą rozpoznania. Po ćwiczeniu nazwiesz TLC, RV i FRC, odróżnisz metodę od wyniku oraz wskażesz, co jeszcze trzeba ustalić przed opisaniem wzorca.

## 1. Co mierzy pracownia?

| Skrót | Jak go odczytać? | Pułapka w notatce |
| --- | --- | --- |
| TLC | Całkowita pojemność płuc: ilość gazu w płucach po maksymalnym wdechu. | Nie jest tym samym co pojemność życiowa; obejmuje także objętość zalegającą. |
| RV | Objętość zalegająca po maksymalnym wydechu. | Nie pojawia się w wyniku jako objętość, którą można wydmuchać do spirometru. |
| FRC | Czynnościowa pojemność zalegająca: objętość po spokojnym wydechu. | „Po wydechu” bez opisu nie rozstrzyga, czy chodzi o spokojny, czy maksymalny wydech. |

W uproszczonym przykładzie rachunkowym FRC jest sumą RV i wydechowej objętości zapasowej, a TLC jest sumą RV i pojemności życiowej [1]. Odczytując raport, nie składaj wartości z różnych dni, metod lub nieporównywalnych prób tylko dlatego, że równanie arytmetyczne jest znane.

## 2. Metoda, jakość, dopiero potem interpretacja

Pletyzmografia wykorzystuje zmiany ciśnienia w kabinie do oszacowania objętości gazu w klatce piersiowej; pracownia łączy ten pomiar z odpowiednimi manewrami objętościowymi [1]. Metody rozcieńczenia lub wypłukiwania gazu opierają się na mieszaniu gazu z wentylowanymi przestrzeniami. Zwłaszcza przy niejednorodnej wentylacji metody mogą dać różne wyniki. Różnica nie jest sama w sobie dowodem usterki ani rozstrzygnięciem przyczyny. Zapisz metodę, uwagi o jakości i to, czy raport podaje zakres odniesienia. Nie zastępuj niepełnego badania liczbami z innej metody.

```mermaid
flowchart TD
    A["Zidentyfikuj metodę i ocenę jakości"] --> B{"Czy TLC jest dostępna i ocenialna?"}
    B -->|Nie| C["Zapisz ograniczenie; nie potwierdzaj restrykcji na podstawie samej FVC"]
    B -->|Tak| D["Odczytaj TLC względem właściwego odniesienia"]
    D --> E["Oddzielnie opisz RV lub RV/TLC i kontekst"]
    C --> F["Przekaż obserwację i granicę wniosku"]
    E --> F
```

**Tekstowy odpowiednik:** ustal metodę i jakość. Jeżeli TLC jest nieoznaczona lub próba nie jest ocenialna, nie potwierdzaj wzorca restrykcyjnego z samej FVC. Jeśli TLC jest dostępna, porównaj ją z odniesieniem podanym przy danej metodzie i populacji, a następnie odczytaj RV oraz stosunek RV/TLC w kontekście całego raportu [2].

### 2.1. Raport z FRC nie zawsze jest raportem z TLC i RV

Oddziel ocenę pomiaru FRC od oceny spirometrii powiązanej z tym pomiarem. [Standard ERS/ATS z 2023 r., tabela 4 i jej przypis](https://publications.ersnet.org/content/erj/62/4/2201519.full) [1] uwzględnia jakość obu części oraz powtarzalność. Gdy wszystkie powiązane próby spirometryczne są nieakceptowalne i nieprzydatne, raport może zawierać tylko FRC, o ile sam ten pomiar nadaje się do raportowania. Nie przeliczaj z samej FRC brakujących TLC ani RV. Nie zastępuj pustej rubryki wartością zero. W kursie odczytujemy ocenę pracowni, a nie samodzielnie przypisujemy klasę jakości.

| Fikcyjna sytuacja | Co należy zachować w opisie? |
| --- | --- |
| Raport zawiera ocenialną FRC, ale nie zawiera TLC ani RV z powodu jakości powiązanych prób. | Zapisz FRC i przyczynę braku pozostałych liczb. Wzorzec oparty na TLC pozostaje nierozstrzygnięty. |
| Pomiar FRC pracownia uznała za przydatny z zastrzeżeniem, nie w pełni akceptowalny. | Przenieś zastrzeżenie razem z wartością; obie kategorie nie są równoważne. |
| Notatka streszcza badanie jako „powtarzalne”, lecz nie mówi, które próby oceniono. | Zachowaj określenie jako opis z notatki. Zapytaj o jakość FRC, spirometrii i ocenę całej sesji oddzielnie. |
| W podsumowaniu ręcznie wyliczono TLC, korzystając ze spirometrii z innego dnia. | Oddziel wyliczenie pomocnicze od autoryzowanego wyniku pracowni; nie dopisuj go jako TLC z tej sesji. |

Użyj [karty jakości raportu (CSV)](materialy/4_5_karta_jakosci_raportu.csv) bez danych osób. Przy JR1 opisz „co oceniono / co można odczytać / czego brakuje”. W JR3 odróżnij zgodność powtórzeń od pełnej oceny przydatności. Przykładowe pytanie do pracowni: „Które objętości są interpretowalne i jakie zastrzeżenie powinno im towarzyszyć?”. Nie podajemy reguł samodzielnego przeprowadzenia próby ani wskazań dla indywidualnej osoby.

<a id="metoda-frc-i-powiazanie-spirometrii"></a>

### 2.2. Spirometria niepowiązana z FRC: reguła zależy od metody

**Cel:** sprawdź, czy opisane manewry były powiązane z pomiarem FRC, zanim odczytasz wyprowadzone TLC (całkowitą pojemność płuc) i RV (objętość zalegającą). Według [sprostowanej tabeli 3 ERS/ATS](https://doi.org/10.1183/13993003.51519-2022) [3] niepowiązana spirometria nie jest przydatna do tego wyliczenia w pletyzmografii. Przy FRC mierzonej metodą rozcieńczenia helu albo wielooddechowego wypłukiwania gazu taka spirometria może być przydatna z zastrzeżeniem przy spełnionym warunku stabilności końca wydechu przed fazą pomiaru. To kryterium jednej części badania, nie gwarancja jakości całego wyniku. Nie używaj daty wizyty jako zastępczego dowodu powiązania.

| Karta | Fikcyjna informacja | Wniosek do zapisania |
|---|---|---|
| MPS1 | Pletyzmografia; przy TLC użyto osobnej niepowiązanej spirometrii z tej samej wizyty. | Ta sama wizyta nie oznacza powiązania prób. Nie potwierdzaj TLC i RV na tej podstawie; zapytaj pracownię o raportowalne objętości. |
| MPS2 | Rozcieńczenie helu; pracownia potwierdziła stabilną objętość końcowo-wydechową przed fazą pomiaru i oceniła niepowiązaną próbę jako przydatną z zastrzeżeniem. | Zachowaj metodę i zastrzeżenie. To nie jest pełna akceptowalność manewru ani potwierdzenie wszystkich elementów jakości sesji. |
| MPS3 | Wielooddechowe wypłukiwanie gazu (MBW); niepowiązana spirometria, a przed pomiarem FRC objętość końcowo-wydechowa była niestabilna. | W tej konfiguracji skorygowana tabela 3 wskazuje odrzucenie niepowiązanej spirometrii do wyprowadzania TLC i RV. |
| MPS4 | W skrócie raportu zapisano tylko „FRC wykonano”, bez metody, sposobu powiązania i oceny jakości. | Nie przenoś wyjątku przewidzianego dla metod rozcieńczeniowych na nieznaną metodę. Poproś o pełny opis pracowni. |

**Ćwiczenie:** uzupełnij [kartę MPS (CSV)](materialy/4_5_karta_metody_i_powiazania_spirometrii.csv) i rozwiąż dwa nowe pytania w [banku GIFT](question-bank/4_5.gift). W MPS1 i MPS4 nazwij pierwsze pytanie do pracowni. W MPS2 i MPS3 wyjaśnij, dlaczego nie wolno pominąć opisu stabilności. Materiał dotyczy lektury fikcyjnych raportów, nie samodzielnego prowadzenia manewru ani rozpoznania.

<a id="frc-powtarzalnosc-i-metoda"></a>

### 2.3. Powtarzalność FRC: ten sam rachunek, próg zależny od metody

**Cel:** rozpoznaj, czego dotyczy procent w roboczej ocenie jakości pomiaru czynnościowej pojemności zalegającej (FRC). [Standard ERS/ATS z 2023 r., część o odtwarzalności pomiarów i tabele klasyfikacji jakości](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=16) [1] opisuje względny rozstęp: od najwyższej wartości odjąć najniższą, podzielić przez średnią z rozpatrywanych prób i wyrazić w procentach. Najlepszy próg zgodności to nie więcej niż 5% dla pletyzmografii, a nie więcej niż 10% dla MBW i rozcieńczenia helu. Pracownia ustala, które próby są akceptowalne lub użyteczne według kryteriów danej metody. W kartach z trzema liczbami przyjęto te pomiary jako materiał do rachunku; nie uczy to pomijania prób, by zmieścić się w progu.

| Karta | Metoda | Fikcyjne FRC (l) | Względny rozstęp | Granica wniosku |
|---|---|---|---|---|
| RFM1 | Pletyzmografia | 2,925 / 3,000 / 3,075 | 5,00% | Na granicy 5%. Spełniono analizowane kryterium liczbowe, nie potwierdzono klasy całej sesji. |
| RFM2 | Pletyzmografia | 2,900 / 3,000 / 3,100 | 6,67% | Powyżej 5%. Nie stosuj progu 10% tylko dlatego, że wszystkie wartości dotyczą FRC. |
| RFM3 | Rozcieńczenie helu | 2,850 / 3,000 / 3,150 | 10,00% | Na granicy 10% dla tej metody. Nie interpretuj wyniku jako porównania z wartością należną. |
| RFM4 | Wielooddechowe wypłukiwanie gazu (MBW) | 3,000 (jeden pomiar) | Nie oblicza się | Pojedynczy pomiar nie wykazuje zgodności między próbami; nie wpisuj 0% jako dowodu powtarzalności. |

**Ćwiczenie:** [karta RFM (CSV)](materialy/4_5_karta_powtarzalnosci_frc.csv). W RFM1 oblicz (3,075 − 2,925)/3,000 × 100 = 5,00%. W RFM2 nie podejmuj decyzji na podstawie różnicy w litrach ani zaokrąglonej liczby. W RFM4 zapisz, dlaczego jeden odczyt nie jest serią. Progi dotyczą jakości technicznej, nie rozpoznania ani zmiany między wizytami. Stanowisko międzynarodowe odczytano 9 XII 2026.

<a id="frc-klasa-calej-sesji"></a>

### 2.4. Ocena sesji uwzględnia najsłabszą składową

**Cel:** czytaj klasy nadane przez pracownię, nie punktuj samodzielnie manewrów. [ERS/ATS 2023, tabela 4](https://publications.ersnet.org/index.php/ers-lookup/tab-link/TB4/600034) [1] uwzględnia ocenę prób FRC, powolnej pojemności życiowej (SVC) i powtarzalności FRC. Na ocenę ogólną wpływa najniższa z tych trzech klas, a nie ich średnia. Brak jednej klasy w kopii raportu nie oznacza klasy A ani sam przez się nie dowodzi odrzucenia próby. Przypis tabeli odrębnie opisuje przypadek, w którym żadna próba spirometryczna nie nadaje się do wykorzystania: nie wyprowadzamy TLC i RV z samej FRC.

| Karta | Fikcyjna informacja | Wniosek do zapisania |
|---|---|---|
| KSF1 | Próby FRC: A. Powtarzalność FRC: A. Powolna pojemność życiowa (SVC): B. | Klasa ogólna B. Wysoka ocena FRC nie usuwa ograniczenia SVC. |
| KSF2 | Próby FRC: A. Powtarzalność FRC: B. SVC: A. | Klasa ogólna B. Ograniczeniem jest powtarzalność, nie liczba prób. |
| KSF3 | Próby FRC: A. SVC: A. W kopii raportu brakuje klasy powtarzalności. | Nie potwierdzaj klasy A. Nazwij brakujący składnik. |
| KSF4 | Żadna próba spirometryczna nie nadaje się do wykorzystania. Pracownia podała raportowalną wartość FRC. | Zachowaj FRC i zastrzeżenie. Nie dopisuj TLC ani RV. |

**Ćwiczenie:** [karta KSF (CSV)](materialy/4_5_karta_klasy_sesji_frc.csv) oraz [bank GIFT](question-bank/4_5.gift). W KSF1 i KSF2 wskaż różne źródła tej samej oceny B. W KSF3 nazwij brakujący składnik. Źródło odczytano 9 XII 2026. Ocena jakości technicznej nie zastępuje rozpoznania ani decyzji o powtórzeniu rzeczywistego badania.

<a id="frc-tlc-i-rv-raportowanie"></a>

### 2.5. Średnia FRC, pary FRC–IC i wybór pojemności życiowej

**Cel:** odtwórz rachunek z już ocenionych przez pracownię, fikcyjnych danych. W części o powiązanej spirometrii [standard ERS/ATS 2023, s. 5 PDF](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=5) [1] opisuje raportowaną FRC jako średnią z akceptowalnych pomiarów wykorzystanych do obliczenia TLC. Raportowana TLC jest średnią sum tych FRC i odpowiadających im powiązanych IC (pojemności wdechowych). RV to różnica między raportowaną TLC a największą odpowiednią VC (pojemnością życiową) z badania. Nie jest to przepis na dobieranie niesprawdzonych prób ani na interpretację pojedynczej liczby bez pełnego raportu.

| Karta | Fikcyjna informacja | Wniosek do zapisania |
|---|---|---|
| SPF1 | Pracownia zatwierdziła trzy pary FRC/IC: 2,95/2,05; 3,00/2,15; 3,05/1,95 l. | Raportowana FRC wynosi 3,00 l, a TLC wynosi 5,05 l jako średnia sum 5,00; 5,15; 5,00 l. |
| SPF2 | Na osobnej kartce jest FRC 3,40 l bez powiązanej IC. Pracownia nie włączyła jej do wyznaczenia TLC. | Nie mieszaj jej ze zbiorem zatwierdzonym dla TLC. Brak przypisania IC nie oznacza IC równej zero. |
| SPF3 | Raportowana TLC to 5,05 l. Przydatne, uznane przez pracownię VC wynoszą 3,20; 3,35 i 3,30 l. | W tym ćwiczeniu RV wynosi 1,70 l: od raportowanej TLC odjęto największą VC, a nie średnią VC. |
| SPF4 | W skrócie raportu zapisano FRC i IC z różnych dni, bez opisu powiązania prób. | Nie odtwarzaj TLC z tych liczb. Ustal, czy istnieje wynik pracowni oparty na odpowiednich próbach z tej samej sesji. |

**Ćwiczenie:** [karta SPF (CSV)](materialy/4_5_karta_sredniej_i_par_frc.csv) oraz [bank GIFT](question-bank/4_5.gift). Dla SPF1 zapisz trzy sumy przed obliczeniem średniej. Dla SPF3 zachowaj źródło TLC i wskaż, dlaczego zastosowano 3,35 l, a nie średnią VC. Źródło odczytano 9 XII 2026. Te wyliczenia dotyczą interpretacji fikcyjnego raportu, nie przebiegu manewru ani decyzji klinicznej.

<a id="frc-panting-i-jakosc"></a>

### 2.6. Szybkość pantingu i jakość pojedynczej próby FRC

**Cel:** wyjaśnij, dlaczego sama częstość niewielkich ruchów oddechowych przy zamkniętej zastawce nie wystarcza do zaakceptowania pomiaru. [Standard ERS/ATS z 2023 r., tabela 2](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=17) [1] dotyczy tutaj pojedynczej próby pomiaru objętości gazu w klatce piersiowej w pletyzmografii, a nie klasy całej sesji ani pomiaru oporu dróg oddechowych. Ocenia m.in. stabilność poziomu końcowowydechowego, kształt i nakładanie się zapisów, dryf oraz częstość. Podstawowy zakres to 0,5–1,0 Hz; możliwość akceptacji powyżej 1,0 do 1,5 Hz zależy m.in. od braku lub minimalnej obturacji w spirometrii. Najpierw oceń pojedynczą próbę, potem powtarzalność i spirometrię powiązaną (§§2.2–2.5).

| ID | Fikcyjna sytuacja | Klucz do oceny |
|---|---|---|
| CPF1 | 0,8 Hz; stabilny poziom końcowowydechowy i pokrywające się proste odcinki przebiegu, bez dryfu. | Częstość mieści się w podstawowym zakresie. Pozostałe warunki podane w karcie także przemawiają za akceptowalnością; nie oznacza to oceny całej sesji. |
| CPF2 | 1,3 Hz; brak lub minimalna obturacja w spirometrii; wszystkie pozostałe kryteria akceptowalne. | Tabela dopuszcza ten zakres przy braku lub minimalnej obturacji. Nie odrzucaj automatycznie tylko dlatego, że wartość przekracza 1,0 Hz. |
| CPF3 | 1,6 Hz i istotna obturacja potwierdzona w spirometrii. Pozostałe elementy podane jako poprawne. | W tym połączeniu częstości i obturacji tabela nakazuje odrzucić próbę pomiaru FRC. |
| CPF4 | 0,4 Hz przy prawidłowo wyglądających pozostałych elementach próby. | Częstość poniżej 0,5 Hz jest kryterium odrzucenia. Uzasadnienie dotyczy jakości pomiaru, nie stanu klinicznego. |
| CPF5 | 0,8 Hz, ale sygnał ciśnienia w ustach został obcięty po przekroczeniu zakresu przetwornika. | Próbę należy odrzucić mimo właściwej częstości. Poprawny parametr nie usuwa nieprawidłowości zapisu. |
| CPF6 | 1,3 Hz; nie podano danych spirometrycznych o stopniu obturacji. Brakuje także opisu przebiegów. | Z dostępnego opisu nie da się potwierdzić akceptowalności. Wskaż, o jakie dane należy uzupełnić raport, zamiast wpisywać klasę całej sesji. |

**Praca własna:** [karta CPF (CSV)](materialy/4_5_karta_czestosci_pantingu.csv) i [bank GIFT lekcji](question-bank/4_5.gift). Porównaj CPF1 i CPF5: przy tej samej częstości zmienia się jakość zapisu. W CPF6 wskaż brakujące dane i uzasadnij, dlaczego nie wolno dopisać oceny całej sesji. Scenki służą do czytania opisu pomiaru, nie do samodzielnego przeprowadzania badania ani podejmowania decyzji klinicznych. Źródło odczytano 9 XII 2026.

<a id="frc-stabilnosc-przed-zastawka"></a>

### 2.7. Stabilny poziom końcowowydechowy przed zamknięciem zastawki

**Cel:** rozdziel jakość oddechów przed zamknięciem zastawki od oceny powtarzalności między próbami (§2.3). [ERS/ATS 2023, tabela 2 i jej przypis](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=17) [1] opisuje stabilność na podstawie co najmniej trzech spokojnych oddechów. Różnica między największą a najmniejszą objętością końcowowydechową ma mieścić się w granicy 15% objętości oddechowej. W ćwiczeniach objętość oddechowa jest jawnie podana; **nie** dziel przez średnią poziomów końcowowydechowych ani przez średnią FRC. Stabilność przed zamknięciem nie zastępuje kontroli zapisu przy zamkniętej zastawce (§2.6), oceny powiązanej spirometrii ani oceny sesji.

| ID | Fikcyjna sytuacja | Klucz do odczytu |
|---|---|---|
| SPZ1 | Trzy spokojne oddechy; objętości końcowowydechowe 2,50; 2,54; 2,55 l. Objętość oddechowa w ćwiczeniu 0,50 l. | Rozstęp 0,05 l to 10% objętości oddechowej. Spełnia warunek stabilności, a nie wszystkie kryteria akceptowalności próby. |
| SPZ2 | Trzy narastające kolejne poziomy 2,50; 2,55; 2,60 l. Objętość oddechowa 0,50 l. | Rozstęp 0,10 l to 20%. Nie spełnia warunku; narastanie w spokojnych oddechach jest osobną obserwacją jakościową. |
| SPZ3 | Trzy poziomy 2,500; 2,545; 2,575 l. Objętość oddechowa 0,500 l. | 0,075 l to dokładnie 15%. Mieści się w granicy dla tej obserwacji. Nie zaokrąglaj liczb przed porównaniem. |
| SPZ4 | Zapisano tylko dwa udokumentowane końce wydechu o różnicy 0,01 l. | Liczby są sobie bliskie, ale dwa oddechy nie wystarczają do potwierdzenia warunku co najmniej trzech. |
| SPZ5 | W notatce wpisano 5% dla rozstępu odrębnych FRC w sesji. Brak zapisu oddechów przed zamknięciem zastawki. | Powtarzalność między próbami nie dowodzi stabilności oddechów przed zamknięciem. Wskaźniki odnoszą się do innych danych i mianowników. |

**Praca własna:** [karta SPZ (CSV)](materialy/4_5_karta_stabilnosci_przed_zastawka.csv) i [bank GIFT lekcji](question-bank/4_5.gift). Oblicz stosunki dla SPZ1–SPZ3, a następnie zapisz osobno, co można udokumentować dla SPZ4 i SPZ5. Scenki służą czytaniu raportu technicznego; nie są instrukcją samodzielnego badania ani poradą kliniczną. Źródło odczytano 9 XII 2026.

<a id="frc-ksztalt-zapisu-i-dryf"></a>

### 2.8. Kształt zapisu podczas zamknięcia zastawki i dryf

**Cel:** nie mylić przebiegu akceptowalnego z przebiegiem użytecznym z ostrożnością ani z zapisem odrzuconym. [Tabela 2 standardu ERS/ATS z 2023 r.](https://doi.org/10.1183/13993003.01519-2022) [1] rozróżnia m.in. pokrywające się proste bez dryfu lub proste z minimalnym dryfem, od prostych równoległych rozdzielonych przez dryf. Nadmierny dryf lub brak prostych odcinków jest kryterium odrzucenia, nie tylko powodem obniżenia oceny. W fikcyjnych przypadkach poniżej oceniamy pojedynczy zapis FRC w pletyzmografii, nie tor ciśnienia w innym badaniu, klasę całej sesji ani przyczynę objawów.

| ID | Fikcyjna sytuacja | Klucz techniczny |
|---|---|---|
| KZF1 | Po stabilnym oddechu i przy właściwej częstości zapisy są zamknięte, proste odcinki się pokrywają, bez dryfu. | Opis kształtu spełnia warunki akceptowalności dla tego przykładu. Potwierdź pozostałe kryteria oddzielnie. |
| KZF2 | Po zamknięciu zastawki proste odcinki są równoległe, ale rozdzielone wskutek dryfu termicznego. Nie zgłoszono kryteriów odrzucenia. | Tabela 2 pozwala rozważyć kategorię użyteczną z ostrożnością. Nie oznaczaj śladu jako akceptowalnego. |
| KZF3 | Tylko część przebiegów jest domknięta lub tylko część prostych się pokrywa. Nie podano jawnego kryterium odrzucenia. | Rozważ kategorię użyteczną z ostrożnością i poproś o pełny zapis. Nie zamieniaj częściowego spełnienia warunku w pełne. |
| KZF4 | Częstość mieści się w podstawowym zakresie, ale w zapisie nie ma prostych odcinków. | Kształt stanowi kryterium odrzucenia tej próby mimo właściwej częstości. Nadal oceń pozostałe próby osobno. |
| KZF5 | Opis mówi tylko o dryfie bez rozróżnienia jego nasilenia, kształtu i nakładania się odcinków. | Nie przypisuj kategorii z samej informacji o obecności dryfu. Potrzebny jest opis lub zapis pozwalający zastosować kryteria tabeli. |

**Ćwiczenie:** [karta KZF (CSV)](materialy/4_5_karta_ksztaltu_zapisu_frc.csv) i [bank GIFT](question-bank/4_5.gift). Porównaj KZF1 i KZF2: proste nie zawsze się pokrywają. Dla KZF5 napisz jedno pytanie do pracowni o brakujący opis. Źródło odczytano 9 XII 2026. Ćwiczenie nie zastępuje instrukcji urządzenia ani oceny osoby uprawnionej do badania.

<a id="frc-roznica-svc-fvc"></a>

### 2.9. Różnica SVC i FVC: granica akceptowalności a granica użyteczności

**Cel:** przeczytać poprawioną tabelę jakości spirometrii stosowanej do wyliczania objętości zalegającej (RV) i całkowitej pojemności płuc (TLC) po pomiarze FRC. W [oficjalnym sprostowaniu tabeli 3 ERS/ATS z 2023 r.](https://doi.org/10.1183/13993003.51519-2022) [3] dla wieku powyżej 6 lat SVC może być niższa od FVC najwyżej o 150 ml w kryterium akceptowalnej spirometrii powiązanej. Jeżeli nie spełnia tego progu, ale różnica nie przekracza 250 ml, to kryterium może dać kategorię użyteczną z ostrożnością, o ile nie ma przesłanki odrzucenia. Różnica ponad 250 ml w tej grupie wieku jest przesłanką odrzucenia. Dla wieku do 6 lat obowiązują inne progi opisane w sprostowaniu. Nie jest to kryterium rozpoznania obturacji ani samodzielna ocena całej sesji.

| ID | Fikcyjna sytuacja | Klucz techniczny |
|---|---|---|
| SFV1 | Wiek 45 lat. SVC 3,85 l; FVC 4,00 l z tej samej sesji. Spirometria powiązana, pozostałe wymagania dla próby spełnione. | Różnica 150 ml mieści się na granicy kryterium akceptowalności. To ocena spirometrii użytej do wyliczenia objętości, nie rozpoznanie. |
| SFV2 | Wiek 45 lat. SVC 3,80 l; FVC 4,00 l. W pozostałych danych nie wskazano kryterium odrzucenia. | Różnica 200 ml nie spełnia progu 150 ml, ale mieści się w granicy użyteczności 250 ml. Interpretuj technicznie z ostrożnością. |
| SFV3 | Wiek 45 lat. SVC 3,75 l; FVC 4,00 l; wartości w ćwiczeniu niezaokrąglone. | Różnica równa 250 ml jest na granicy użyteczności, nie powyżej granicy odrzucenia. Nadal sprawdź inne warunki. |
| SFV4 | Wiek 45 lat. SVC 3,749 l; FVC 4,000 l, wartości niezaokrąglone. | Różnica 251 ml przekracza granicę użyteczności. Nie zaokrąglaj liczb tak, żeby próba osiągnęła próg 250 ml. |
| SFV5 | Nie wykonano spirometrii natężonej w tej sesji. Udokumentowano tylko dwie pojemności życiowe spełniające kryteria pojedynczego manewru. | Nie podstawiaj największej z dwóch jako zamiennika w tej tabeli. Sprostowanie przewiduje co najmniej trzy kwalifikujące się pomiary i wybór największego. |

**Ćwiczenie:** [karta SFV (CSV)](materialy/4_5_karta_svc_fvc.csv) i [bank GIFT](question-bank/4_5.gift). Przelicz litry na mililitry w SFV1–SFV4, a w SFV5 odróżnij liczbę prób od liczby kwalifikujących się pomiarów. Źródło odczytano 9 XII 2026. Przykłady nie zastępują oceny pracowni.

<a id="frc-rownowaga-helu"></a>

### 2.10. Rozcieńczenie helu: kiedy zapis potwierdza osiągnięcie równowagi?

**Cel:** odróżnić kryterium zakończenia wyrównywania stężenia helu od kontroli analizatora i od oceny całego badania. [Standard ERS/ATS z 2023 r., część „Helium dilution”, rysunek 8](https://doi.org/10.1183/13993003.01519-2022) [1] opisuje stężenie monitorowane w czasie, m.in. dla oceny nieszczelności. Wyrównywanie uznaje się za zakończone, gdy zmiana stężenia jest mniejsza niż 0,02% w ciągu 30 sekund. W kartach wartości są zapisane na skali procentowej, więc odejmujemy je w punktach procentowych, nie liczymy procentowej zmiany względem liczby początkowej. Nie przypisujemy temu kryterium znaczenia progu dla rozpoznania choroby, jakości całej sesji ani powtarzalności między próbami.

| ID | Fikcyjna sytuacja | Klucz techniczny |
|---|---|---|
| RHE1 | Pod koniec rejestracji zawartość helu zmieniła się z 6,420% na 6,405% w 30 sekund. Przebieg nie wskazuje nieszczelności. | Zmiana wynosi 0,015 punktu procentowego; mieści się poniżej 0,02. To spełnia opisany warunek końca wyrównywania, nie wszystkie warunki jakości FRC. |
| RHE2 | W 30 sekund stężenie zmieniło się z 6,420% na 6,400%; w ćwiczeniu liczby są niezaokrąglone. | Zmiana wynosi dokładnie 0,020 punktu procentowego. Nie jest mniejsza od granicy opisanej w standardzie. |
| RHE3 | Osoba odczytująca dokumentację ma tylko 25 sekund zapisu z małą zmianą stężenia. | Nie potwierdzaj kryterium z 30 sekund. Zaznacz, że dokumentacja nie pokazuje wymaganego okna. |
| RHE4 | Końcowe liczby są bliskie, ale na wykresie wcześniej wystąpił nagły spadek i pracownia odnotowała podejrzenie nieszczelności. | Oceń kompletność zapisu i zestaw wynik z adnotacją o nieszczelności w dokumentacji. Mała końcowa zmiana nie unieważnia zdarzenia technicznego. |
| RHE5 | W karcie kontroli technicznej zapisano dryf analizatora w 10 minut. W raporcie próby nie pokazano przebiegu stężenia w wymaganym przedziale. | Nie zastępuj przebiegu rejestracji wynikiem kontroli analizatora. Są to osobne dowody z różnymi oknami czasu. |

**Ćwiczenie:** [karta RHE (CSV)](materialy/4_5_karta_rownowagi_helu.csv) i [bank GIFT](question-bank/4_5.gift). Porównaj RHE1 z RHE2 oraz oceń, czego brakuje w RHE3 i RHE5. W RHE4 nie wydawaj rozpoznania z kształtu samego zapisu. Źródło odczytano 9 XII 2026. To odczyt fikcyjnych danych, nie instrukcja wykonania badania.

<a id="frc-hel-korekta-momentu-wlaczenia"></a>

### 2.11. Rozcieńczenie helu: co potwierdza korektę momentu włączenia do obiegu?

**Cel:** rozróżnić warunek początkowej objętości od ustabilizowania stężenia na końcu. [Standard ERS/ATS z 2023 r., „Measurement of FRC using helium dilution”, „Calculations”, rycina uzupełniająca S5](https://doi.org/10.1183/13993003.01519-2022) [1] opisuje korektę, gdy włączenie do obiegu nie nastąpiło na poziomie FRC. Wskazuje wartość ciągłego zapisu spirometrii, na którym operator może potwierdzić lub skorygować ocenę programu. Z wydruku samej wartości nie odtwarzaj własnej poprawki. Odróżnij korektę momentu włączenia od przeliczenia warunków gazu na BTPS, równowagi stężenia i oceny nieszczelności.

| ID | Fikcyjna sytuacja | Klucz techniczny |
|---|---|---|
| KWH1 | Wydruk pokazuje znacznik włączenia do obiegu oraz ciągły zapis spirometrii wokół znacznika. Widać, że nie przypada on na spokojny koniec wydechu. | Oddziel obserwację momentu włączenia od końca wyrównywania stężenia. Zapis umożliwia uprawnionemu operatorowi ocenę udokumentowanej korekty. |
| KWH2 | Na wydruku jest adnotacja „korekta automatyczna”, ale brakuje zapisu spirometrii wokół włączenia do obiegu. | Można potwierdzić adnotację, nie można niezależnie potwierdzić zasadności ani wartości korekty z przedstawionej dokumentacji. |
| KWH3 | Krzywa stężenia helu ustabilizowała się pod koniec, lecz wydruk nie pokazuje chwili włączenia do obiegu. | Nie traktuj równowagi stężenia jako dowodu prawidłowej objętości na początku. To inne zdarzenia i inne fragmenty zapisu. |
| KWH4 | W zapisie stężenia pojawił się nagły spadek, a program podaje osobno korektę momentu włączenia. | Korekta momentu włączenia nie usuwa nieszczelności. Zgłoszenie nagłego spadku i ocenę jakości prześledź oddzielnie w dokumentacji. |
| KWH5 | W podsumowaniu jest tylko wartość FRC po korekcie do BTPS. Czy da się stąd odczytać miejsce włączenia do obiegu? | Nie. Przeliczenie warunków gazu na BTPS i korekta momentu włączenia mają różne cele. Jeden zapis nie jest dowodem drugiego. |

**Ćwiczenie:** [karta KWH (CSV)](materialy/4_5_karta_korekty_wlaczenia_helu.csv) i [bank GIFT](question-bank/4_5.gift). W KWH2 zapisz osobno: co deklaruje system, jaki zapis pokazano i czego nie można sprawdzić. Przykłady uczą odczytu dokumentacji, nie przygotowania aparatury ani wykonywania badania. Źródło odczytano 9 XII 2026.

<a id="frc-hel-czas-przerwy"></a>

### 2.12. Rozcieńczenie helu: odstęp między dwiema próbami to osobny warunek

**Cel:** sprawdzić, czy dokumentacja pozwala odróżnić czas rozcieńczania od przerwy między manewrami. [Standard ERS/ATS z 2023 r., „Measurement of FRC using helium dilution”, tabela 6](https://doi.org/10.1183/13993003.01519-2022) [1] jako ogólne minimum wskazuje co najmniej dwukrotność czasu rozcieńczania; przy ciężkiej obturacji lub chorobie pęcherzowej może być potrzebna dłuższa przerwa. Nie zamieniaj kryterium akceptowalności zapisu w instrukcję samodzielnego przeprowadzania badania. Spełnienie odstępu nie potwierdza szczelności, równowagi stężenia ani zgodności obu wyników FRC.

| ID | Fikcyjna sytuacja | Klucz techniczny |
|---|---|---|
| PKH1 | Rozcieńczanie helu trwało 3 min 20 s, a udokumentowana przerwa między manewrami 6 min 40 s. Nie wskazano potrzeby przedłużenia odstępu. | 400 s to dwukrotność 200 s. Spełniona jest ogólna granica czasu, nie wszystkie warunki jakości. |
| PKH2 | Rozcieńczanie trwało 3 min 20 s, a przerwa wyniosła 6 min 39 s. Czasy zapisano z dokładnością do sekundy. | 399 s jest krótsze niż 400 s. Nie zaokrąglaj w górę; tabela 6 klasyfikuje zbyt krótki odstęp jako kryterium odrzucenia. |
| PKH3 | Udokumentowano godzinę rozpoczęcia obu prób, lecz nie zapisano końca ani czasu trwania rozcieńczania w pierwszej. | Nie utożsamiaj różnicy startów z przerwą między manewrami. Potrzebny jest czas trwania rozcieńczania i możliwy do wyodrębnienia odstęp. |
| PKH4 | W dokumentacji ciężkiej obturacji pracownia odnotowała potrzebę dłuższej przerwy. Zapis pokazuje jedynie dwukrotność czasu rozcieńczania. | Nie zastępuj oceny pracowni ogólnym minimum. Standard dopuszcza potrzebę dłuższego odstępu; z danych nie wynika jedna uniwersalna dodatkowa liczba minut. |
| PKH5 | Przerwa odpowiada ogólnemu warunkowi, ale pracownia odnotowała nieszczelność w powtórzeniu. | Warunek czasu nie usuwa nieszczelności. Zapisz oba kryteria oddzielnie i nie uznawaj powtórzenia za pełnowartościowe tylko na podstawie odstępu. |

**Ćwiczenie:** [karta PKH (CSV)](materialy/4_5_karta_przerwy_miedzy_probami_helu.csv) i [bank GIFT](question-bank/4_5.gift). Zamień czasy w PKH1 i PKH2 na sekundy; w PKH3 zapisz, której informacji brakuje. Przykłady uczą odczytu zapisów, nie wykonywania badania. Źródło odczytano 9 XII 2026.

<a id="frc-hel-kaszel-a-przeciek"></a>

### 2.13. Rozcieńczenie helu: kaszel, przeciek i ocena pojedynczej próby

[Tabela 6 standardu ERS/ATS z 2023 r.](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=20) rozróżnia zapis akceptowalny, użyteczny z ostrożnością i odrzucony. Podczas rozcieńczania pojedyncze westchnienie, kaszel lub wstrzymanie oddechu **bez przecieku** nie wykluczają użyteczności, jeśli pozostałe warunki są spełnione. Potwierdzony przeciek lub niespełnienie warunku końca próby są natomiast podstawą odrzucenia. Oceniaj przyczynę i moment zakłócenia osobno; reguła dotyczy rozcieńczania helu, nie jest automatycznie regułą dla wypłukiwania gazu ani oceną całej sesji.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
|---|---|---|
| KPH1 | W trakcie rozcieńczania wystąpił pojedynczy kaszel. Nie ma przecieku, a pozostałe kryteria są spełnione. | Próba może być użyteczna z ostrożnością, lecz kaszel nie pozwala uznać jej za w pełni akceptowalną. |
| KPH2 | W trakcie rozcieńczania wystąpił kaszel i udokumentowano przeciek. Końcowy odcinek wygląda płasko. | Przeciek wymusza odrzucenie niezależnie od wyglądu końcowego odcinka. |
| KPH3 | Krzywa rozcieńczania jest niejednorodna. Nie wykryto przecieku, warunek końca i pozostałe kryteria spełniono. | Niejednorodność należy opisać; pojedyncza próba może być użyteczna z ostrożnością. |
| KPH4 | Po włączeniu do obiegu wystąpiło krótkie wstrzymanie oddechu i nie osiągnięto kryterium końca próby. | Brak przecieku nie usuwa drugiego powodu odrzucenia. Odnotuj niespełnienie kryterium końca. |
| KPH5 | Raport wskazuje kaszel i podaje FRC. Nie ma danych pozwalających sprawdzić przeciek. | Nie wpisuj, że przeciek wykluczono. Na podstawie skrótu nie potwierdzisz użyteczności próby. |

**Ćwiczenie:** [karta KPH (CSV)](materialy/4_5_karta_zaburzenia_oddychania_helu.csv) i [pytania GIFT](question-bank/4_5.gift). W KPH1 i KPH2 wskaż, który element zmienia klasyfikację mimo tego samego objawu w trakcie próby. W KPH5 zapisz informację brakującą, a nie pozornie prawidłowy wynik. Odczyt źródła: 9 XII 2026. Ćwiczenie dotyczy fikcyjnej dokumentacji, nie daje podstaw do rozpoznania ani prowadzenia badania.

<a id="frc-mbw-kaszel-i-gaz-znacznikowy"></a>

### 2.14. Wielooddechowe wypłukiwanie gazu: moment kaszlu i przebieg znacznika

[Tabela 5 standardu ERS/ATS z 2023 r.](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=19) rozróżnia pierwszy oddech wypłukiwania od kolejnych. Kaszel, westchnienie lub wstrzymanie oddechu w pierwszym oddechu stanowią powód odrzucenia. W dalszej fazie takie zdarzenie bez wzrostu końcowowydechowego stężenia znacznika może pozostawić próbę użyteczną z ostrożnością, jeżeli nie występuje inne kryterium odrzucenia. Jeśli stężenie wzrosło w związku z zakłóceniem, próbę odrzuca się. Kryterium końca ocenia się oddzielnie: chodzi o trzy kolejne oddechy objętości oddechowej poniżej stężenia docelowego. Nie przenoś tu reguły dla rozcieńczenia helu z §2.13.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
|---|---|---|
| KMZ1 | Kaszel wystąpił w pierwszym oddechu fazy wypłukiwania. Nie widać wzrostu stężenia znacznika. | Odrzuć manewr: tabela 5 osobno wymienia kaszel w pierwszym oddechu. |
| KMZ2 | Kaszel wystąpił później; stężenie końcowowydechowe znacznika nie wzrosło, pozostałe warunki spełniono. | Manewr może być użyteczny z ostrożnością. Nie jest w pełni akceptowalny. |
| KMZ3 | Po późnym kaszlu stężenie końcowowydechowe znacznika wzrosło. | Odrzuć manewr. Zanotuj wzrost w związku z zakłóceniem i nie wnioskuj z niego o rozpoznaniu choroby. |
| KMZ4 | Przy późnym kaszlu nie pokazano przebiegu znacznika po zdarzeniu. | Brak zapisu nie jest dowodem braku wzrostu. Oznacz brak podstawy do klasyfikacji tej cechy. |
| KMZ5 | W późnej części próby odnotowano westchnienie bez wzrostu znacznika, ale nie było trzech kolejnych oddechów poniżej stężenia docelowego. | Nie uznawaj próby za użyteczną: kryterium końca próby nie zostało spełnione. |

**Ćwiczenie:** [karta KMZ (CSV)](materialy/4_5_karta_kaszlu_i_znacznika_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). W KMZ1 i KMZ2 wskaż, dlaczego identyczna informacja o braku wzrostu może prowadzić do innej oceny użyteczności. W KMZ4 odróżnij wynik nieznany od potwierdzonego braku wzrostu. Odczyt źródła: 9 XII 2026. Materiał dotyczy fikcyjnych zapisów, nie samodzielnego prowadzenia badania.

<a id="frc-mbw-kryterium-konca"></a>

### 2.15. MBW: stężenie docelowe i trzy kolejne oddechy

Końcowowydechowe stężenie znacznika ma być **poniżej jednej czterdziestej stężenia wyjściowego** w co najmniej trzech kolejnych oddechach przy objętości oddechowej. Wynik równy granicy nie jest poniżej niej. Jeśli raport przedstawia jedynie wartości zaokrąglone, nie ustalaj wyniku granicznego na podstawie takiego wydruku. Spełnienie kryterium końca nie przesądza o użyteczności całego manewru.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| KOM1 | Stężenie wyjściowe 80,00%; trzy kolejne wartości to 1,98%; 1,97%; 1,96%. | Granica 2,00%; kryterium końca spełniono przy trzecim oddechu, o ile wartości są wiarygodne i dotyczą właściwego sygnału. |
| KOM2 | Stężenie wyjściowe 80,00%; wartości dokładne 1,98%; 2,00%; 1,97%. | Równość 2,00% przerywa sekwencję oddechów poniżej granicy. |
| KOM3 | Wydruk pokazuje 2,00%, ale podaje tylko dwa miejsca po przecinku. Granica wynosi 2,00%. | Nie wiadomo, czy wartość niezaokrąglona jest poniżej granicy. Potrzebny zapis o odpowiedniej precyzji. |
| KOM4 | Zapisano 1,93%; 1,88%; brak odczytu; 1,91% przy granicy 2,00%. | Trzy niskie odczyty nie dokumentują trzech kolejnych oddechów bez przerwy w danych. |
| KOM5 | Udokumentowano trzy oddechy poniżej granicy, lecz zapis wykazuje przeciek. | Kryterium końca jest odrębnym polem. Przeciek pozostaje podstawą odrzucenia manewru. |

**Ćwiczenie:** [karta KOM (CSV)](materialy/4_5_karta_koniec_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Ćwiczenie dotyczy odczytu fikcyjnego zapisu, nie samodzielnego prowadzenia badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Procedura MBW](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=12) i [tabela 5](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=19). Odczyt 9 XII 2026.

<a id="frc-mbw-odstep-i-powrot"></a>

### 2.16. MBW: odstęp między manewrami a powrót znacznika

Przy ocenie odstępu między manewrami porównaj rzeczywisty czas oczekiwania z co najmniej dwukrotnością czasu poprzedniego wypłukiwania i sprawdź, czy końcowowydechowe stężenie znacznika powróciło do wartości wyjściowej. Według tabeli 5 za krótki odstęp lub brak powrotu stanowią podstawę odrzucenia. Czas od jednego początku do drugiego obejmuje poprzedni manewr i nie jest czasem oczekiwania. Nie zastępuj nieznanego przebiegu informacją o czasie.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| OPM1 | Wypłukiwanie trwało 150 s. Oczekiwanie trwało 300 s, a powrót znacznika udokumentowano. | Oba warunki odstępu spełniono; nadal odrębnie sprawdź pozostałą jakość manewru. |
| OPM2 | Wypłukiwanie trwało 150 s. Oczekiwanie wyniosło 299 s, choć znacznik wrócił do poziomu wyjściowego. | 299 s jest krótsze niż 300 s. Powrót znacznika nie zastępuje kryterium czasu. |
| OPM3 | Po wypłukiwaniu 150 s czekano 330 s. Znacznik nadal nie wrócił do wartości wyjściowej. | Czas spełniony, powrót nie. Nie uznawaj odstępu za prawidłowy. |
| OPM4 | Po wypłukiwaniu 150 s czekano 330 s, ale raport nie podaje stężenia przed powtórzeniem. | Czas potwierdzony, powrót nieznany. Nie zaznaczaj spełnienia obu warunków. |
| OPM5 | Faza wypłukiwania trwała 150 s, a początki dwóch faz dzieliło 420 s. | Na pozostałe etapy i oczekiwanie zostaje najwyżej 270 s, mniej niż 300 s. Nie licz 420 s jako przerwy. |

**Ćwiczenie:** [karta OPM (CSV)](materialy/4_5_karta_przerwa_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Ćwiczenie dotyczy odczytu fikcyjnego zapisu, nie samodzielnego prowadzenia badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Procedura MBW](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=12) i [tabela 5](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=19). Odczyt 9 XII 2026.

<a id="frc-mbw-zmiennosc-przeplywu"></a>

### 2.17. MBW: zmienność przepływu i zapis CO₂

W tabeli 5 i przykładowych zapisach S4 rozróżnia się umiarkowaną zmienność przepływu bez forsowania lub oznak hiperwentylacji od silnie nieregularnego wejścia lub przebiegu manewru. Jeśli mierzono CO₂, przebieg zgodny z zakresem 4–6% w przykładzie wspiera ocenę wzorca oddychania, ale prawidłowa wartość CO₂ nie usuwa silnej nieregularności. Jeśli nie mierzono CO₂, zapisz to wprost; ocenę przepływu oprzyj na rzeczywistym zapisie, nie na wpisanej domyślnie liczbie.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| ZPM1 | W fazie wstępnej i wypłukiwaniu przepływ jest umiarkowanie zmienny bez forsowania; CO₂ wynosi około 5%, nie ma innego kryterium odrzucenia. | Zapis może być użyteczny z ostrożnością. Umiarkowana zmienność nie jest tym samym co brak odstępstwa. |
| ZPM2 | Przepływ w fazie wypłukiwania jest silnie nieregularny, chociaż CO₂ wynosi około 5%. | Silna nieregularność jest podstawą odrzucenia; CO₂ jej nie unieważnia. |
| ZPM3 | W opisie jest umiarkowana zmienność bez widocznego forsowania; CO₂ nie mierzono. | Odnotuj brak CO₂ i to, co potwierdza wykres. Nie dopisuj wartości ani nie utożsamiaj jej braku z udokumentowaną hiperwentylacją. |
| ZPM4 | Przy silnie nieregularnym przepływie zapis wskazuje CO₂ poza zakresem 4–6%, lecz na końcu spełniono kryterium znacznika. | Odrzuć manewr na podstawie wzorca. Poprawny koniec nie unieważnia wcześniejszego zakłócenia. |
| ZPM5 | Raport zawiera tylko średnią CO₂, bez przebiegu przepływu w ocenianej fazie. | Sama średnia nie ustala regularności. Należy odnotować brak podstawy do oceny tej cechy. |

**Ćwiczenie:** [karta ZPM (CSV)](materialy/4_5_karta_zmiennosc_przeplywu_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Ćwiczenie dotyczy odczytu fikcyjnego zapisu, nie samodzielnego prowadzenia badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Tabela 5](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=19) i [rycina uzupełniająca S4](https://publications.ersnet.org/content/erj/62/4/2201519/DC1/embed/inline-supplementary-material-1.pdf#page=17). Odczyt 9 XII 2026.

<a id="frc-mbw-przesuniecie-objetosci"></a>

### 2.18. MBW: przesunięcie objętości końcowowydechowej w dwóch fazach

Przed włączeniem wypłukiwania ocenia się stabilność końcowowydechowej objętości płuc w ostatnich trzech oddechach fazy wstępnej. Wyraźne przesuwanie się poziomu końca wydechu w jednym kierunku jest osobnym powodem odrzucenia. W fazie wypłukiwania oceń również, czy przesunięciu towarzyszy wzrost końcowowydechowego stężenia znacznika. Jeżeli przy niestabilności nie ma tego wzrostu, zapis może być użyteczny z ostrożnością przy braku innych powodów odrzucenia. Brak zapisu stężenia nie potwierdza braku wzrostu.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| POM1 | Tuż przed włączeniem wypłukiwania końcowa objętość płuc rośnie w każdym z ostatnich trzech oddechów; przesunięcie jest wyraźne. | Taki przebieg fazy wstępnej przemawia za odrzuceniem. Nie przenoś na tę fazę warunku o późniejszym wzroście znacznika. |
| POM2 | W trakcie wypłukiwania poziom końca wydechu się zmienił, a końcowowydechowe stężenie znacznika wzrosło w związku ze zmianą. | Odrzuć manewr i zapisz obie obserwacje; nie rozpoznawaj choroby na podstawie tej cechy. |
| POM3 | W trakcie wypłukiwania stwierdzono niestabilność objętości bez wzrostu znacznika. Pozostałe warunki spełniono. | Wynik może być użyteczny z ostrożnością, nie w pełni akceptowalny tylko dlatego, że znacznik nie wzrósł. |
| POM4 | Przesunięcie odnotowano, lecz brakuje kanału znacznika w tym odcinku. | Nie nazywaj wzrostu nieobecnym. Odnotuj brak danych potrzebnych do oceny tego kryterium. |
| POM5 | Zdanie w opisie brzmi: «poziom końca wydechu zmienny», bez informacji czy przed włączeniem, czy w trakcie wypłukiwania. | Poproś o oznaczenie fazy i odpowiedni przebieg. Kryteria różnią się zależnie od momentu. |

**Ćwiczenie:** [karta POM (CSV)](materialy/4_5_karta_przesuniecie_objetosci_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Ćwiczenie dotyczy odczytu fikcyjnego zapisu, nie samodzielnego prowadzenia badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Tabela 5](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=19) i [rycina uzupełniająca S4](https://publications.ersnet.org/content/erj/62/4/2201519/DC1/embed/inline-supplementary-material-1.pdf#page=17). Odczyt 9 XII 2026.

<a id="frc-mbw-maly-oddech-i-pauza"></a>

### 2.19. MBW: mały oddech nie oznacza zatrzymania oddychania

W tabeli 5 mały lub nieregularny oddech związany z połknięciem śliny rozróżnia się od wstrzymania oddechu i od wyraźnego westchnięcia. Izolowany mały oddech wśród ostatnich trzech w fazie wstępnej albo jako pierwszy oddech wypłukiwania może pozostawić zapis użyteczny z ostrożnością, jeśli inne warunki są spełnione. Potwierdzone wstrzymanie oddechu w tych samych miejscach przemawia za odrzuceniem. Nie utożsamiaj luki w rejestracji z rzeczywistą pauzą i nie przenoś automatycznie reguły dotyczącej późnego wypłukiwania na pierwszy oddech.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| MOP1 | Przed przełączeniem, w drugim z ostatnich trzech oddechów, zapisano pojedynczy mały oddech; poza nim kryteria spełniono. | Zapis może być użyteczny z ostrożnością. Nie klasyfikuj tego automatycznie jako pauzy oddechowej. |
| MOP2 | Pierwszy oddech wypłukiwania jest mały i opisano połknięcie śliny, bez innych nieprawidłowości. | Zapis może być użyteczny z ostrożnością; oddziel nieregularność od potwierdzonego wstrzymania oddechu. |
| MOP3 | Na pierwszym oddechu wypłukiwania potwierdzono wstrzymanie oddechu; znacznik później nie wzrósł. | Odrzuć manewr na podstawie fazy i zdarzenia. Brak późniejszego wzrostu nie zmienia tej reguły. |
| MOP4 | System zapisał krótki brak próbek przepływu tuż przy przełączeniu. Brak zapisu zastępczego. | Nie potwierdzaj ani małego oddechu, ani pauzy. Zapisz lukę i nie przyznawaj pełnej akceptowalności na jej podstawie. |
| MOP5 | Mały oddech wystąpił w części adaptacyjnej, przed ostatnimi trzema oddechami fazy wstępnej; dalszy zapis jest dostępny. | Sprawdź właściwe okno oceny. Nie przenoś klasyfikacji z wcześniejszej części zapisu na ostatnie trzy oddechy. |

**Ćwiczenie:** [karta MOP (CSV)](materialy/4_5_karta_maly_oddech_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). To ćwiczenie z odczytu fikcyjnego zapisu, nie instrukcja samodzielnego badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Tabela 5](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=19). Odczyt 9 XII 2026.

<a id="frc-mbw-szczelnosc-i-kryterium-konca"></a>

### 2.20. MBW: szczelność i prawidłowy koniec to odrębne warunki

Stwierdzona nieszczelność w trakcie wypłukiwania stanowi odrębny powód odrzucenia próby. Trzy kolejne oddechy poniżej stężenia docelowego nie unieważniają przecieku. Sam brak wzmianki o przecieku w skrócie raportu też nie potwierdza, że oceniono szczelność. Rozróżnij udokumentowaną obserwację, nieprzeprowadzoną kontrolę i nierozstrzygnięte pochodzenie artefaktu.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| SKM1 | Stwierdzono nieszczelność w trakcie wypłukiwania, a pod koniec wystąpiły trzy niskie oddechy. | Zapisz, że kryterium końca spełniono, ale próbę odrzucono z powodu niezależnej nieszczelności. |
| SKM2 | Z wydruku da się ustalić wyłącznie trzy oddechy pod progiem. Brakuje adnotacji lub przebiegu do oceny szczelności. | Potwierdź wyłącznie kryterium końca. Szczelność nieustalona, nie nazywaj próby w pełni akceptowalną. |
| SKM3 | Oceniono cały odcinek wypłukiwania, nie znaleziono oznak przecieku, lecz poniżej progu były tylko dwa oddechy. | Brak cech przecieku nie zastępuje kryterium końca. Zapisz przyczynę odrzucenia oddzielnie. |
| SKM4 | Dwie próby dały zbliżone FRC, ale w jednej z nich potwierdzono przeciek podczas wypłukiwania. | Wyklucz próbę z przeciekiem; podobny wynik liczbowy nie nadaje jej jakości. Nie oceniaj powtarzalności na takiej parze. |
| SKM5 | W tabeli operator zanotował „artefakt”, bez oznaczenia miejsca i wyjaśnienia. | Nie wpisuj w jego miejsce „nieszczelność”. Poproś o odpowiedni fragment i opis zdarzenia. |

**Ćwiczenie:** [karta SKM (CSV)](materialy/4_5_karta_szczelnosc_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). To ćwiczenie z odczytu fikcyjnego zapisu, nie instrukcja samodzielnego badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Tabela 5](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=19). Odczyt 9 XII 2026.

<a id="frc-mbw-znacznik-i-fazy"></a>

### 2.21. MBW: faza przygotowawcza zależy od pochodzenia znacznika

W opisie standardowej metody N₂ znacznik znajduje się już w płucach: przed fazą wypłukiwania badany oddycha powietrzem, a podczas wypłukiwania przechodzi na tlen. W opisanym wariancie z gazem egzogennym przed właściwą fazą wypłukiwania wprowadza się mieszaninę ze znacznikiem do osiągnięcia równowagi składu, następnie przechodzi na powietrze. Czytaj zapis w świetle zadeklarowanego protokołu, nie jako instrukcję podawania gazów.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| ZFM1 | Raport opisuje N₂ jako znacznik i przejście z powietrza na tlen. | Zapis jest zgodny z kolejnością faz metody N₂ opisanej w standardzie; osobno oceń dane o jakości. |
| ZFM2 | W raporcie oznaczono znacznik egzogenny, zapis fazy nasycania i następnie przejście na powietrze. | Oznacz rozdzielnie nasycanie i wypłukiwanie. Sprawdź, czy osiągnięcie równowagi rzeczywiście udokumentowano. |
| ZFM3 | Raport dla N₂ wymienia powietrze przed wypłukiwaniem, ale nie wspomina o wprowadzaniu znacznika. | Nie oczekuj fazy nasycania znacznikiem egzogennym dla tej metody. |
| ZFM4 | Protokół deklaruje egzogenny znacznik, lecz wydruk oznacza przejście wyłącznie jako „gaz B”. | Nie zgaduj, czym jest „gaz B”. Poproś o klucz oznaczeń i komplet faz. |
| ZFM5 | Na udostępnionym wykresie widać spadek procentu znacznika, lecz brakuje identyfikacji gazu i typu metody. | Sam kształt krzywej nie rozstrzyga protokołu. Opisz brakujące metadane. |

**Ćwiczenie:** [karta ZFM (CSV)](materialy/4_5_karta_znacznik_fazy_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady uczą odczytu dokumentacji, nie kwalifikacji do badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Measurement technique](https://publications.ersnet.org/content/erj/62/4/2201519?ctkey=shareline). Odczyt 9 XII 2026.

<a id="frc-mbw-rownowaga-a-stabilnosc"></a>

### 2.22. MBW: równowaga znacznika nie potwierdza stabilnej objętości

W wariancie egzogennym udokumentowanie równowagi mieszaniny na końcu nasycania i udokumentowanie stabilnej objętości przy przełączeniu to dwie kontrole odrębnych cech zapisu. Zaznacz, na jakiej podstawie odnotowano każdą z nich. Liczba sekund od rozpoczęcia rejestracji, sama etykieta fazy ani ukończenie wypłukiwania nie zastępują odpowiednich danych.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| RSM1 | Pracownia potwierdziła równowagę składu, ale oznaczyła wyraźne przesunięcie objętości przed przełączeniem. | Odnotuj osiągniętą równowagę i oddzielny błąd fazy wstępnej. Nie uznawaj równowagi za dowód stabilności. |
| RSM2 | Objętość w okolicy przełączenia jest stabilna, lecz nie pokazano końca nasycania znacznikiem egzogennym. | Zapisz stabilność objętości oraz brak potwierdzenia równowagi, nie jej stwierdzony brak. |
| RSM3 | W metryce odnotowano 60 sekund od podłączenia do interfejsu; brakuje obu przebiegów. | Sam czas nie potwierdza równowagi ani stabilności. |
| RSM4 | Pracownia potwierdziła oba warunki wstępne, ale nie przekazała końca wypłukiwania. | Można opisać dwie kontrole startu. Ocena zakończenia i całości pozostaje otwarta. |
| RSM5 | Napisano „nasycanie zakończone”, bez śladu lub opisu równowagi; później zapisano prawidłowy koniec. | Etykietę i wynik końca zapisz osobno. Poproś o podstawę oceny nasycania. |

**Ćwiczenie:** [karta RSM (CSV)](materialy/4_5_karta_rownowaga_stabilnosc_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady uczą odczytu dokumentacji, nie kwalifikacji do badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Measurement technique](https://publications.ersnet.org/content/erj/62/4/2201519?ctkey=shareline). Odczyt 9 XII 2026.

<a id="frc-mbw-kontrola-przeplywu-i-objetosci"></a>

### 2.23. MBW: sprawdzenie przepływu nie potwierdza pomiaru objętości

W wymaganiach aparaturowych ERS/ATS dla MBW ocenę dokładności chwilowego przepływu (do 5% w zakresie przepływów używanym w badaniu) opisano odrębnie od ogólnej dokładności pomiaru objętości (do 3%, sprawdzanej strzykawką wzorcową). Dla objętości oddechowej u małych dzieci standard podaje szczególną regułę, której nie używamy w zadaniach dla dorosłych. Zapis o kontroli jednego parametru nie potwierdza drugiego ani jakości pomiaru wykonanego u osoby.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| KPO1 | W raporcie stanowiska testowego dla dorosłych jest błąd przepływu 4% we właściwym zakresie, lecz brak wyniku kontroli objętości. | Przepływ w tym zapisie mieści się w granicy. Oceny objętości nie potwierdzono. |
| KPO2 | Błąd objętości wyniósł 2%, ale w części zakresu błąd pomiaru przepływu wyniósł 7%. | Objętość spełnia podany warunek, przepływ w tym zakresie nie. Nie uśredniaj obu kryteriów. |
| KPO3 | W dokumentacji urządzenia jest wpis „kalibracja”, bez wyniku ani wskazania sprawdzanego sygnału. | Nie przypisuj wyniku żadnemu parametrowi. Ustal faktyczny zakres i wynik kontroli. |
| KPO4 | Pomiar przepływu przy jednej prędkości wykazał błąd 3%; raport nie obejmuje reszty zakresu. | Zapisz wynik tylko dla sprawdzonego punktu. Nie opisuj całego zakresu jako potwierdzonego. |
| KPO5 | Oba parametry aparaturowe udokumentowano, natomiast próba z udziałem osoby miała potwierdzony przeciek. | Nie przenoś zgodności urządzenia na akceptację próby. To oddzielne zapisy. |

**Ćwiczenie:** [karta KPO (CSV)](materialy/4_5_karta_kontrola_przeplywu_objetosci_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady uczą odczytu dokumentacji, nie kwalifikacji do badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Equipment](https://publications.ersnet.org/content/erj/62/4/2201519.full). Odczyt 9 XII 2026.

<a id="frc-mbw-synchronizacja-przeplywu-i-gazu"></a>

### 2.24. MBW: synchronizacja sygnałów to osobna kontrola aparatury

MBW łączy informację o przepływie z informacją o stężeniu znacznika. Standard ERS/ATS przewiduje dokładność ich zgrania w czasie w granicach 10 ms w całym okresie wypłukiwania. Kontrola amplitudy albo pojedyncza obserwacja na początku nie potwierdza zgrania przez cały zapis. Ćwiczenie dotyczy czytania protokołu, nie modyfikowania aparatury.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| SPG1 | Zestawienie wykazało maksymalną różnicę 7 ms dla całego syntetycznego odcinka. | W tej próbie dochowano wymagania czasowego. Nie wnioskuj o dokładności stężeń. |
| SPG2 | Na początku różnica wynosi 5 ms, a pod koniec 16 ms. | Nie spełniono warunku dla całego odcinka. Udokumentuj, w którym miejscu ujawniła się rozbieżność. |
| SPG3 | Gaz i przepływ przeszły osobne kontrole wartości, ale nie badano ich zgrania. | Odnotuj wykonane kontrole i brak oceny synchronizacji. |
| SPG4 | Notatka mówi „przesunięcie 8”, bez jednostki. | Nie interpretuj liczby jako milisekund bez potwierdzenia jednostki. |
| SPG5 | Prawidłowy koniec próby zapisano, a wyniku kontroli synchronizacji nie przekazano. | Potwierdź wyłącznie warunek końca. Status kontroli aparatury pozostaje nieznany. |

**Ćwiczenie:** [karta SPG (CSV)](materialy/4_5_karta_synchronizacja_sygnalow_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady uczą odczytu dokumentacji, nie kwalifikacji do badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Equipment](https://publications.ersnet.org/content/erj/62/4/2201519.full). Odczyt 9 XII 2026.

<a id="frc-mbw-blad-stezenia-wzgledny"></a>

### 2.25. MBW: dokładność stężenia przy początku i przy końcu to dwie kontrole

W standardzie ERS/ATS dokładność stężenia końcowowydechowego znacznika odnosi się do wartości odniesienia: do 1% względnie dla stężenia początkowego i do 5% względnie dla stężenia przy warunku końca. Przy 80% N₂ pierwszy limit oznacza 0,8 punktu procentowego, a przy 2% N₂ drugi oznacza 0,1 punktu procentowego. To wymagania dla pomiaru sygnału, nie dowód, że manewr właściwie zakończono.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| BSM1 | Dla odniesienia 80% N₂ wskazanie w próbie aparaturowej wyniosło 79,3%. | Różnica 0,7 punktu procentowego mieści się w granicy 0,8 dla tej wartości odniesienia. |
| BSM2 | Dla odniesienia 2% N₂ wskazanie wyniosło 2,12%. | Różnica 0,12 punktu procentowego przekracza granicę 0,1. Nie stosuj limitu z wyższego stężenia. |
| BSM3 | Sprawdzono tylko punkt 80% N₂ i spełniono jego warunek. | Niska część zakresu nie została zweryfikowana; bez osobnej obserwacji nie podawaj wyniku tej kontroli. |
| BSM4 | Pośredni odczyt N₂ obliczono z sygnałów O₂ i CO₂, ale podano wyłącznie ich indywidualne dokładności. | Nie traktuj oddzielnych certyfikatów jako dowodu dokładności wyliczanego N₂. Potrzebny jest wynik dla tego sygnału. |

**Ćwiczenie:** [karta BSM (CSV)](materialy/4_5_karta_blad_stezenia_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady uczą odczytu dokumentacji aparaturowej, nie kwalifikacji do badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Equipment](https://publications.ersnet.org/content/erj/62/4/2201519). Odczyt 9 XII 2026.

<a id="frc-mbw-odpowiedz-a-probkowanie"></a>

### 2.26. MBW: czas odpowiedzi analizatora to nie liczba próbek na sekundę

ERS/ATS zaleca czas narastania analizatora poniżej 100 ms do 90% stężenia docelowego oraz próbkowanie co najmniej 100 Hz na kanał przepływu i stężenia. Pierwsza wartość opisuje odpowiedź na zmianę stężenia, druga częstotliwość rejestrowania sygnałów. Samo gęste próbkowanie nie skraca odpowiedzi czujnika i nie zastępuje odrębnej kontroli synchronizacji.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| OPK1 | Odpowiedź do 90% trwa 80 ms. Kanał gazowy próbkowany jest przy 120 Hz, a przepływ przy 80 Hz. | Odpowiedź spełnia opisany próg, ale nie każdy kanał spełnia minimum próbkowania. |
| OPK2 | Oba kanały mają 100 Hz, czas odpowiedzi do 90% wynosi 120 ms. | Spełniono minimum częstotliwości obu kanałów, nie zalecenie dotyczące odpowiedzi analizatora. |
| OPK3 | Raport podaje 100 ms do 90%, a w opisie zmieniono zapis „poniżej” na „nie więcej niż”. | Przytocz dokładnie zalecenie z granicą ostrą. Nie traktuj 100 ms jako wyniku poniżej 100 ms. |
| OPK4 | Znamy częstotliwość obu kanałów, ale czas odpowiedzi podano bez określenia, czy chodzi o osiągnięcie 90%. | Brakuje podstawy do porównania tego czasu z wartością odniesienia w zaleceniu. |

**Ćwiczenie:** [karta OPK (CSV)](materialy/4_5_karta_odpowiedz_probkowanie_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady uczą odczytu dokumentacji aparaturowej, nie kwalifikacji do badania.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Equipment](https://publications.ersnet.org/content/erj/62/4/2201519). Odczyt 9 XII 2026.

<a id="frc-mbw-przestrzen-aparaturowa-masa"></a>

### 2.27. MBW: oceniaj całkowitą przestrzeń martwą aparatury w odniesieniu do masy

W części „Equipment” standardu ERS/ATS 2023 zaleca się minimalizację całkowitej przestrzeni martwej aparatury do poniżej 2 mL/kg. Porównanie dotyczy kompletnego zestawu użytego do pomiaru i masy osoby, nie samego ustnika ani anatomicznej przestrzeni martwej. Objętość sprzętu i jego opór opisują różne właściwości. Wynik liczbowego sprawdzenia tego warunku nie jest całościową oceną ważności próby.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| PAM1 | Zestaw ma 30 mL przestrzeni martwej; masa w fikcyjnym protokole to 20 kg. | 30/20 = 1,5 mL/kg. Osiągnięto cel poniżej 2; pozostałe kontrole są niezależne. |
| PAM2 | Zestaw ma 40 mL, masa to 20 kg. | 40/20 = 2,0 mL/kg. Wartość graniczna nie spełnia warunku poniżej 2. |
| PAM3 | Podano 12 mL dla ustnika. Po jego dodaniu do układu nie podano wartości dla całej konfiguracji. | Nie uznawaj pomiaru pojedynczego elementu za ocenę całkowitej przestrzeni aparatury. |
| PAM4 | Ustalono 1,4 mL/kg, ale nie podano informacji o oporze aparatury. | Odnotuj wynik wyłącznie dla przestrzeni martwej. Opór pozostaje odrębną właściwością. |

**Ćwiczenie:** [karta PAM (CSV)](materialy/4_5_karta_przestrzen_aparaturowa_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady dydaktyczne nie służą do kwalifikacji osoby ani przeliczania jej wyniku.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Equipment i Calculations](https://doi.org/10.1183/13993003.01519-2022). Odczyt 9 XII 2026.

<a id="frc-mbw-korekta-odcinka-aparatu"></a>

### 2.28. MBW: korekta objętości między czujnikiem a osobą to nie kontrola całego zestawu

W obliczeniach ERS/ATS objętość pośrednia FRC* z bilansu gazu obejmuje także objętość odcinka aparatury między czujnikiem a osobą. Standard opisuje jej odjęcie, a następnie przeliczenie wyniku do BTPS (warunków temperatury ciała, ciśnienia otoczenia i nasycenia parą wodną). Próg całkowitej przestrzeni aparatury i udokumentowanie tej korekty odpowiadają na różne pytania. W fikcyjnych liczbach poniżej objętości przed przeliczeniem są w tych samych warunkach. Nie stosuj ćwiczenia do ręcznej korekty wyniku z urządzenia.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| KMA1 | W symulacji FRC* wynosi 1,200 L, a przestrzeń między osobą i czujnikiem 30 mL. | Po odjęciu, przed BTPS: 1,170 L. To nie jest jeszcze wynik BTPS. |
| KMA2 | Raport podaje tylko końcowe FRC w BTPS, bez szczegółów obliczeń. | Nie odejmuj niczego ponownie. Zapisz brak wglądu w korektę i zapytaj pracownię, jeśli ma znaczenie dla porównania. |
| KMA3 | Podano przestrzeń całego zestawu, ale nie wskazano objętości odcinka między osobą a czujnikiem. | Nie podstawiaj automatycznie całkowitej wartości jako odcinka do korekty. Najpierw potwierdź konfigurację. |
| KMA4 | Oprogramowanie udokumentowało odjęcie odcinka i BTPS, lecz nie ma dowodu kontroli przestrzeni kompletnego zestawu. | Zapisz potwierdzony sposób obliczenia; ocena sprzętu w przeliczeniu na kg pozostaje odrębna. |

**Ćwiczenie:** [karta KMA (CSV)](materialy/4_5_karta_korekta_martwej_aparatury_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady dydaktyczne nie służą do kwalifikacji osoby ani przeliczania jej wyniku.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Equipment i Calculations](https://doi.org/10.1183/13993003.01519-2022). Odczyt 9 XII 2026.

<a id="mbw-kalibracja-a-odczyt-przed-badaniem"></a>

### 2.29. MBW: kalibracja dzienna nie zastępuje kontroli przed badaniem

W części „Quality control” ERS/ATS rozróżnia kontrolę stężenia gazu znacznikowego względem oczekiwanej wartości przed badaniem każdej osoby, dwupunktową kalibrację analizatorów gazu przed każdym dniem badań oraz sprawdzenie urządzenia do pomiaru przepływu i objętości co najmniej raz dziennie przy użyciu strzykawki kalibracyjnej. W fikcyjnej karcie zapisuj rodzaj kontroli, czas oraz konfigurację. Spełnienie jednego warunku nie zastępuje pozostałych.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| KOD1 | Rano wykonano kalibrację analizatora gazu. Przed kolejnym badaniem nie zapisano kontroli wartości odniesienia. | Potwierdzono kalibrację, nie kontrolę przed tym badaniem. |
| KOD2 | Przed każdym badaniem zapisano stężenie odniesienia; brak dowodu kalibracji dwupunktowej w danym dniu. | Nie uznawaj odczytów w jednym punkcie za kalibrację dwupunktową. |
| KOD3 | Strzykawką potwierdzono pomiar przepływu i objętości; nie ma wpisu o analizatorze gazu. | Zapis potwierdza kontrolę jednego toru, nie obu. |
| KOD4 | Wpis „kontrola OK” nie wskazuje dnia, układu ani rodzaju sprawdzenia. | Nie przypisuj go automatycznie do wszystkich kontroli. Poproś o uzupełnienie zakresu. |

**Ćwiczenie:** [karta (CSV)](materialy/4_5_karta_kalibracja_i_poziom_odniesienia_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady uczą odczytu dokumentacji, nie podejmowania decyzji klinicznych.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Quality control](https://doi.org/10.1183/13993003.01519-2022). Odczyt 9 XII 2026.

<a id="mbw-kontrola-biologiczna-a-kalendarz"></a>

### 2.30. MBW: kontrola biologiczna okresowa i po podejrzeniu błędu

ERS/ATS zaleca kontrolę biologiczną raz w miesiącu oraz zawsze, gdy podejrzewa się błąd. To zapis odrębny od kalibracji i sprawdzeń aparatury. W ćwiczeniu sprawdź, czy dowód odnosi się do tego samego stanowiska i konfiguracji, oraz czy podejrzenie powstało przed czy po ostatniej kontroli. Z samych wpisów jakości nie wyciągaj wniosków o stanie osoby badanej.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| KBR1 | Kontrolę biologiczną wykonano na początku miesiąca. Tydzień później pojawiło się udokumentowane podejrzenie błędu. | Nie uznawaj wpisu okresowego za kontrolę adekwatną do późniejszego podejrzenia. |
| KBR2 | W protokole jest kontrola biologiczna z innego stanowiska. | Zachowaj źródło wpisu; nie przenoś wyniku na sprawdzany zestaw. |
| KBR3 | Dwa dni z rzędu sprawdzono przepływ i objętość. Brakuje wpisu miesięcznej kontroli biologicznej. | Nie utożsamiaj dwóch rodzajów dowodu. Pozostaw brak potwierdzenia kontroli biologicznej. |
| KBR4 | Odczyt kontrolny uznano za nietypowy, ale rejestr nie pokazuje rozstrzygnięcia ani dalszego sprawdzenia. | Zapisz niezamkniętą ocenę jakości, nie diagnozę ani potwierdzenie prawidłowości przyszłych pomiarów. |

**Ćwiczenie:** [karta (CSV)](materialy/4_5_karta_kontrola_biologiczna_mbw.csv) i [pytania GIFT](question-bank/4_5.gift). Przykłady uczą odczytu dokumentacji, nie podejmowania decyzji klinicznych.

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Measurement of FRC using MBW: Quality control](https://doi.org/10.1183/13993003.01519-2022). Odczyt 9 XII 2026.

<a id="mbw-bilans-gazu-a-zapis-frc"></a>

### 2.31. MBW: bilans gazu daje wynik pośredni, a nie gotową FRC

W zapisie dydaktycznym równania (6) ERS/ATS 2023 podziel objętość netto wydychanego znacznika przez różnicę jego frakcji końcowowydechowych na początku i na końcu. Odejmowanie przestrzeni aparatury pomiędzy osobą i czujnikiem oraz przeliczenie do BTPS następują później (por. §2.28). Standard nie zaleca dodatkowej korekty na dyfuzję azotu z tkanek. Nie myl oznaczenia wyniku z potwierdzeniem jakości próby. To fikcyjne ćwiczenie rachunkowe i dokumentacyjne, nie instrukcja obsługi aparatury ani przeliczania raportu pacjenta.

| ID | Fikcyjna sytuacja | Klucz do ćwiczenia |
| --- | --- | --- |
| BGM1 | Netto wydychano 0,304 L znacznika. Frakcje końcowowydechowe na początku i końcu to 0,78 i 0,02. | FRC* = 0,304 / (0,78 − 0,02) = 0,400 L. Wynik przed korektami, nie FRC raportowana. |
| BGM2 | Te same stężenia zapisano w procentach: 78% i 2%. | Różnica to 76 punktów procentowych, czyli ułamek 0,76. Dzielenie przez 76 zamiast 0,76 daje wynik sto razy za mały. |
| BGM3 | W zestawieniu jest tylko objętość całego wydychanego gazu, brak objętości netto znacznika. | Nie podstawiaj objętości całej mieszaniny. Do bilansu potrzeba objętości netto znacznika wydychanego podczas wypłukiwania. |
| BGM4 | Starszy raport N₂ opisuje korektę dyfuzji azotu z tkanek, nowszy nie. | Odnotuj różnicę w algorytmie i wersji. ERS/ATS 2023 nie zaleca tej korekty. Nie przeliczaj ręcznie raportu ani nie przypisuj różnicy wyłącznie temu etapowi. |

**Ćwiczenie:** [karta BGM (CSV)](materialy/4_5_karta_bilansu_gazu_mbw.csv). Najpierw podpisz licznik, mianownik i jednostkę końcową, dopiero potem porównaj z kluczem.

Źródło: Bhakta NR, McGowan A, Ramsey KA i wsp. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Rozdział MBW, równanie (6)](https://publications.ersnet.org/content/erj/62/4/2201519.full.pdf#page=12). Odczyt 9 XII 2026.

<a id="frc-metoda-a-trend"></a>

### 2.32. Zmiana metody FRC nie jest sama dowodem zmiany stanu

W standardzie ERS/ATS pomiar pletyzmograficzny odnosi się do gazu podatnego na sprężanie, a FRC z MBW do objętości końcowowydechowej w obszarach komunikujących się z otwarciem dróg oddechowych. Metody mogą zatem dawać odmienne liczby. Każda ma też własne warunki i ograniczenia jakości. W ćwiczeniu nie utożsamiaj różnicy metod z objętością określonej przestrzeni płucnej ani ze zmianą stanu w czasie. Obok obu wartości zapisz metodę, okoliczności i ocenę jakości, jeśli jest dostępna.

| ID | Fikcyjna sytuacja | Klucz do dokumentacji |
| --- | --- | --- |
| ZMF1 | FRC w pletyzmografii wynosi 3,1 L, a w MBW podczas tej samej fikcyjnej wizyty 2,7 L. | Różnica 0,4 L dotyczy dwóch metod. Nie zapisuj jej jako dokładnej objętości uwięzionego gazu. |
| ZMF2 | W raporcie kontrolnym FRC jest niższa, ale zmieniono pletyzmografię na wypłukiwanie gazu. | Ustal metody i jakość obu pomiarów. Samo obniżenie po zmianie metody nie potwierdza poprawy. |
| ZMF3 | Raport opisuje zwiększoną FRC z pletyzmografii i wzmiankę o problemie jakości próby. | Zachowaj zastrzeżenie jakości. Sama etykieta metody nie usuwa ryzyka błędu pomiaru. |
| ZMF4 | Dwa zestawienia mają jednostkę L i ten sam skrót FRC, ale jedno nie podaje metody. | Nie uzupełniaj jej domysłem. Oznacz raport jako niewystarczający do prostego porównania metod. |

**Ćwiczenie:** [karta ZMF (CSV)](materialy/4_5_karta_zmiany_metody_frc.csv). Rozdziel porównanie metod od porównania wizyt. Ćwiczenie nie służy do rozpoznania ani do wyboru badania dla konkretnej osoby.

1. Bhakta NR, McGowan A, Ramsey KA i wsp. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Tabela 1 i opisy metod](https://doi.org/10.1183/13993003.01519-2022). Odczyt 10 XII 2026.

#### 2.32.1. 📊 Pracownia: dwa terminy, dwie metody i różnica porównań

**Czas:** 105 minut. **Materiały:** wyłącznie papierowe tablice liczb A–D, kartka z diagramem i kalkulator. Wszystkie obiekty i wyniki są abstrakcyjne, wyrażone w wymyślonych jednostkach j. Nie są objętościami płuc ani wartościami referencyjnymi. Nie przeprowadzamy manewrów, nie obsługujemy aparatury, nie wprowadzamy gazów, nie weryfikujemy urządzenia, nie zalecamy konkretnych badań ani nie stawiamy rozpoznań. Pracownia rozszerza §2.32 w zakresie rozdzielania zmiany terminu i metody przy odczycie zastanego raportu.

##### Cele kształcenia

Uczestnik potrafi:
- rozróżnić porównanie dwóch metod w jednym terminie od porównania jednej metody w różnych terminach;
- obliczyć cztery różnice kierunkowe i jedną różnicę różnic w abstrakcyjnym modelu;
- wyjaśnić, dlaczego identyczna rozbieżność między metodami w dwóch terminach nie dowodzi identyczności wyników;
- nazwać przyczynę, dla której brak jednej komórki uniemożliwia obliczenie pełnego porównania;
- rozdzielić poprawność arytmetyczną od metryki porównywalności, jakości i interpretacji klinicznej;
- przygotować spójny komunikat do właściwej pracowni, zachowując znaki, jednostki, źródła oraz nierozstrzygnięte ograniczenia.

##### Teoria: metoda jest częścią opisu wielkości

W badaniach czynnościowych układu oddechowego podobna nazwa parametru nie przesądza, że dwie metody odnoszą się do dokładnie tego samego zakresu fizycznego w każdej sytuacji. Standard ERS/ATS dotyczący pomiaru objętości płuc (2023) opisuje różnicę pomiędzy FRC wyznaczaną pletyzmograficznie, która obejmuje również przedziały niewentylowane, a FRC z metod wykorzystujących rozcieńczanie lub wypłukiwanie gazu, których wynik dotyczy przestrzeni komunikującej się z drogami oddechowymi w określonych warunkach badania [M1–M2]. Niejednorodność wentylacji, jakość pomiaru i warunki jego uzyskania mogą mieć znaczenie dla relacji wyników. Nie wolno odejmować dwóch klinicznych wartości i nazywać różnicy bezpośrednim pomiarem określonej przestrzeni płucnej.

Standard ATS dotyczący raportowania wyników oraz standard ERS/ATS dotyczący interpretacji podkreślają potrzebę rozpoznania metody, źródła wartości odniesienia i ograniczeń pomiaru [M3–M4]. Odczytanie metryki jest jednak dopiero warunkiem rozmowy o porównywalności. Nie przesądza, że dwa raporty dotyczą tego samego obiektu albo że jakości ich poszczególnych składowych są równoważne. Przedstawione niżej przekształcenia to rachunek na umownych tablicach liczb, a nie uproszczona procedura realnego wyznaczania FRC, korekty różnic metod czy kwalifikacji pacjenta do badania.

Zdefiniujmy dwie hipotetyczne metody A i B i dwa terminy t0 oraz t1. Przypisujemy każdej komórce symbol, np. A0 oznacza wartość metody A w terminie t0. W modelu, jeśli stosowne warunki porównania są zadane, możemy obliczyć różnice metod: B0 − A0 i B1 − A1. Możemy też wyznaczyć różnice terminów osobno w obu metodach: A1 − A0 i B1 − B0. Są to odrębne wyniki. Dopiero po zadaniu tych pytań można rozważyć, czy różnice metod zmieniają się w czasie.

Nie jest to plan badania na osobie. W szczególności nie wybieramy kolejności badań, nie przeprowadzamy obu badań dla uzyskania kompletu danych i nie dopasowujemy liczbowego „współczynnika korekcyjnego” do klinicznych wyników. Jeżeli w rzeczywistym raporcie brakuje istotnej wartości, odpowiedzialny zespół rozstrzyga, czy i jakie dalsze dane są potrzebne. Uczestnik kursu jedynie wskazuje, czego nie można wywnioskować z dostępnej dokumentacji.

##### Przykład rozwiązany 1: stała różnica metod, zmiana w czasie

W przykładzie K obie metody i terminy opisują umowny obiekt o potwierdzonej identyfikacji. Autor modelu zapewnił porównywalność tylko w tym matematycznym zadaniu. 

| Metoda | t0 (j) | t1 (j) | Różnica t1 − t0 (j) |
|---|---:|---:|---:|
| A | 30 | 34 | 4 |
| B | 25 | 29 | 4 |
| Różnica B − A | −5 | −5 | 0 |

Różnica metod w obu terminach wynosi −5. Wyniki obydwu metod wzrosły o cztery jednostki. Różnica różnic: (B1 − A1) − (B0 − A0) = −5 − (−5) = 0. To oznacza wyłącznie brak zmiany rozbieżności metod w tej tablicy, a nie brak zmiany wszystkich wartości. Równoważnie możemy obliczyć (B1 − B0) − (A1 − A0) = 4 − 4 = 0. Algebraiczna zgodność obu sposobów daje kontrolę znaku i kompletności rachunku.

Błędem byłoby przekształcenie zerowej różnicy różnic w dowód, że umowny obiekt jest dokładnie taki sam w obu terminach. Nie wiadomo też, czy którakolwiek metoda w tym przykładzie jest dokładniejsza. Liczby pokazują rozbieżność między zapisami, ale nie zawierają niezależnej informacji o prawdziwej wartości wielkości. Powtarzalna różnica nie jest automatycznie świadectwem dokładności bądź niedokładności.

##### Przykład rozwiązany 2: taka sama zmiana mieszana, różne relacje w pełnych danych

Osoba sporządzająca skrót widziała jedynie A0 = 30 i B1 = 29. Obliczyła mieszaną różnicę B1 − A0 = −1. W modelu K z przykładu 1 każda metoda w czasie wzrosła o cztery jednostki, a różnica pomiędzy metodami wyniosła stale −5. Rozważmy teraz dwa inne abstrakcyjne światy:

| Model | A0 | A1 | B0 | B1 | B1 − A0 | A1 − A0 | B1 − B0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| K | 30 | 34 | 25 | 29 | −1 | +4 | +4 |
| L | 30 | 27 | 33 | 29 | −1 | −3 | −4 |
| M | 30 | 30 | 29 | 29 | −1 | 0 | 0 |

W trzech modelach mieszana różnica wynosi −1. W modelu K obie wartości wzrosły, w L spadły, a w M obie pozostały stałe. Różnica B1 − A0 może być zapisana w modelu K jako (B1 − A1) + (A1 − A0) = −5 + 4. W modelu L zachodzi +2 + (−3) = −1. W modelu M wynosi −1 + 0. To algebraiczny rozkład różnicy, nie rozkład przyczyn biologicznych lub pomiarowych.

Jeżeli mamy tylko raport A0 oraz B1, nie możemy wybrać między tymi światami bez odpowiednich dodatkowych informacji. Nie wolno także zakładać, że wartość B1−A1 na pewno jest identyczna jak B0−A0. Takie założenie nieraz wydaje się wygodne matematycznie, lecz wymagałoby niezależnego uzasadnienia, którego w modelu mieszanym nie dostarczono. W odczycie klinicznego raportu nie zastępujemy brakującej metody arbitralnie wybranym offsetem.

##### Przykład rozwiązany 3: brak komórki i zmiana metryki

W karcie N mamy A0 = 20, A1 = 22, B0 = 17, B1 = U. U oznacza, że w kopii raportu nie widnieje potwierdzona wartość, a nie wynik zero. Możemy obliczyć różnicę A w czasie +2, rozbieżność B−A w t0 −3. Nie możemy obliczyć pozostałych różnic zależnych od B1, w tym pełnej różnicy różnic. Pokrycie tablicy liczb wynosi 3/4 = 75%. Informacja o kompletności jest oddzielna od jakości każdej podanej wartości.

W kopercie v2 pojawia się potwierdzona archiwalna komórka B1 = 18. Zdefiniowano metodę, obiekt i termin zgodnie z tabelą, a w modelu uznano podstawę porównania. Różnica B w czasie wynosi +1, różnica B−A w t1 −4, różnica różnic −1. Pokrycie zmienia się na 4/4. Nie powstało jednak nowe badanie ani nowe zdarzenie obiektu: uzupełniono wcześniejszą informację z archiwum. Należy zachować tabelę v1 z datą pierwszej lektury oraz v2 z datą uzupełnienia. W rzeczywistej dokumentacji status autoryzacji i metadane uznaje odpowiedzialny zespół, nie uczestnik na podstawie własnej intuicji.

```mermaid
flowchart TD
 A["Zidentyfikuj obiekt, termin i metodę"] --> B["Wprowadź cztery pola A0 A1 B0 B1"]
 B --> C{"Czy wartości mają potwierdzoną podstawę porównania?"}
 C -->|Nie| D["Oznacz brakujące lub nieporównywalne pola"]
 C -->|Tak| E["Policz różnice metod w tym samym terminie"]
 E --> F["Policz różnice terminów w tej samej metodzie"]
 F --> G["Sprawdź znak i różnicę różnic"]
 D --> H["Raportuj zakres porównania i ograniczenia"]
 G --> H
 H --> I["Nie utożsamiaj arytmetyki z przyczyną kliniczną"]
```

**Alternatywa tekstowa:** po ustaleniu obiektu, terminu i metody zestaw cztery komórki. Oznacz pola nieznane lub nieporównywalne. Dla par z potwierdzoną podstawą oblicz osobno różnice metod i czasu; przy pełnych danych kontroluj różnicę różnic. Podaj zakres i ograniczenia oraz nie przypisuj wynikom przyczyny klinicznej.

##### ✍️ Praktyka samodzielna — 40 minut

1. Karta P: A0=40, A1=42, B0=36, B1=38. Oblicz dwie różnice terminów, dwie różnice metod i różnicę różnic. Wyjaśnij, dlaczego wynik zero w ostatnim rachunku nie dowodzi stałości pojedynczej wartości.
2. Karta Q: A0=40, A1=37, B0=42, B1=38. Porównaj B1−A0 z kartą P. Oblicz pełne różnice i uzasadnij, dlaczego identyczne mieszane porównanie nie rozstrzyga kierunku w tej samej metodzie.
3. Karta R: A0=20, A1=22, B0=18, B1=U. Podaj możliwe do obliczenia różnice oraz pokrycie. Następnie uzyskano archiwalną wartość B1=19. Oblicz pozostałe różnice i zapisz, co jest nowe: informacja czy pomiar.
4. Karta S zawiera cztery liczby, jednak dokument nie wskazuje, czy B1 dotyczy tego samego obiektu co A1. Czy pokrycie liczbowych pól 100% dowodzi kompletnego porównania? Napisz pytanie do odpowiedzialnej pracowni, które dotyczy identyfikacji źródła, oraz określ, które różnice mają potwierdzoną podstawę, jeżeli pozostałe trzy komórki są zgodne.
5. Przygotuj raport 100–150 słów o przykładach K/L/M oraz N. Podaj znak zmiany w obu metodach, rolę mianownika pokrycia, wyraźnie zaznacz brak możliwości ustalenia przyczyny i nie traktuj różnicy metod jako objętości konkretnej przestrzeni płucnej. Nie sugeruj procedury medycznej ani ustawień technicznych.

##### 🔑 Klucz i rubryka 12 pkt

1. ΔA=+2, ΔB=+2, B0−A0=−4, B1−A1=−4, różnica różnic=0. Wynik dotyczy stałości rozbieżności, nie pojedynczych liczb.
2. Q: ΔA=−3, ΔB=−4, B0−A0=+2, B1−A1=+1, różnica różnic=−1. B1−A0=−2 w P i Q, lecz kierunki w obu metodach są odmienne. Nie rozstrzygamy stanu rzeczy na podstawie mieszanego kontrastu.
3. R: ΔA=+2, B0−A0=−2, brak pełnego obliczenia B i drugiego terminu, pokrycie3/4. Po korekcie B1=19: ΔB=+1, B1−A1=−3, różnica różnic=−1, pokrycie4/4. Nowa informacja o archiwalnym polu, nie nowe badanie.
4. Wypełnienie czterech komórek nie dowodzi zgodności obiektu. Pytanie przykładowe: „Czy identyfikator obiektu i termin B1 odpowiadają obiektowi i terminowi w A1?”. Przy potwierdzonych pozostałych trzech komórkach porównywalne są A1−A0 oraz B0−A0. Nie liczymy B1 z pozostałymi bez ustalenia jego pochodzenia.
5. Oczekuje się mieszanego −1 we wszystkich K/L/M, K +4/+4, L −3/−4, M 0/0, wraz z odrębnością pokrycia3/4 i4/4 w N. Rozbieżność nie stanowi dowodu mechanizmu ani podstawy rozpoznania.

Punktacja: zadanie 1 — 2; 2 — 3; 3 — 3; 4 — 2; 5 — 2. Proponowane zaliczenie formatywne 9/12, po korekcie błędów krytycznych związanych z myleniem modelu z rzeczywistym badaniem, próbą samodzielnego prowadzenia manewru, rozpoznania lub opóźnianiem właściwej pomocy. Nie jest to próg kliniczny.

##### 🌍 Źródła i materiały międzynarodowe

- [M1] Bhakta NR i wsp. [ERS/ATS standardisation of the measurement of lung volumes, 2023](https://publications.ersnet.org/content/erj/62/4/2201519), EN, 2023; odrębne zakresy metod i raportowanie.
- [M2] Robinson PD i wsp., [Consensus statement for inert gas washout measurement](https://publications.ersnet.org/content/erj/41/3/507), EN, 2013; pojęcie komunikującej się przestrzeni.
- [M3] ATS, [Recommendations for a Standardized Pulmonary Function Report](https://academic.oup.com/ajrccm/article/196/11/1463/8499934), EN, 2017; format i kontekst raportu.
- [M4] Stanojevic S i wsp., [ERS/ATS technical standard on interpretive strategies for routine lung function tests](https://publications.ersnet.org/lookup/doi/10.1183/13993003.01499-2021), EN, 2022; granice interpretacji.
- Polska, Państwowy Instytut Medyczny MSWiA, [Klinika Pulmonologii](https://www.gov.pl/web/pimmswia/klinika-pulmonologii-chorob-wewnetrznych-pulmonologii-onkologicznej-i-transplantologicznej), PL; kontekst organizacyjny odrębnych badań i dokumentacji.
- Czechy, NZIP, [bodypletysmografie](https://www.nzip.cz/rejstrikovy-pojem/2380), CS; ogólne pojęcie metody, bez wykonywania badania.
- Cystic Fibrosis Foundation, [Multiple-Breath Washout as a Lung Function Test in Cystic Fibrosis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5466249/), EN, 2015; kontekst określonej populacji, nie uogólniać jej wyników na wszystkich pacjentów.
- American Thoracic Society, [Virtual Boot Camp: Pulmonary Function Testing (PFTs) Lecture](https://www.youtube.com/watch?v=oXwjLuUiANQ), YouTube, EN, 2020; sprawdzony opis i nadawca, nie odtwarzano materiału, nie potwierdzono praw kopiowania ani użycia nagrania. Link wyłącznie do dyskusji, nie instrukcja wykonania badania.

Dostęp 25.12.2026. Nie zweryfikowano odpowiednich materiałów SK/RU/ZH w tym przebiegu, nie zastępujemy ich anonimowymi źródłami. Materiał do recenzji pulmonologicznej i dydaktycznej; import Moodle nie był testowany.

## 3. Pułapka powietrzna, rozdęcie i pytanie do pracowni

Podwyższony RV lub RV/TLC może wskazywać, że po maksymalnym wydechu pozostaje względnie więcej gazu. Nie jest to to samo co podwyższona TLC. Zwiększona TLC opisuje większą całkowitą pojemność w odniesieniu do normy, ale sama nie przypisuje przyczyny. Wzorzec restrykcyjny wymaga potwierdzenia obniżonej TLC w ocenialnym badaniu; obniżona FVC może jedynie nasunąć takie pytanie [2]. Nie podajemy wartości progowych i nie wnioskujemy o jednostce chorobowej.

Przykładowe pytanie do pracowni: „Czy możemy uzyskać ocenialną TLC i odczytać ją razem z RV oraz spirometrią?”. Decyzję o zasadności badania i metodzie podejmuje właściwy zespół kliniczny. W tym szkicu nie omawiamy kwalifikacji pacjenta do kabiny ani techniki wykonywania manewrów.

| Przykład fikcyjny | Wniosek ćwiczeniowy |
| --- | --- |
| OP1: obniżona FVC, brak TLC | Odnotuj brak potrzebnej objętości; nie pisz „restrykcja potwierdzona”. |
| OP2: TLC w zakresie odniesienia, odnotowany podwyższony RV/TLC | Wyróżnij zwiększony udział objętości zalegającej bez twierdzenia, że TLC jest podwyższona. |
| OP3: różne FRC z dwóch metod, jedna bez komentarza o jakości | Zgłoś rozbieżność i brak oceny jakości; nie obliczaj z nich średniej. |
| OP4: raport podaje RV 1,8 l i objętość zapasową wydechową 0,7 l z tej samej fikcyjnej próby | FRC w ćwiczeniu wynosi 2,5 l; bez danych odniesienia nie oceniaj jej klinicznie. |

W [karcie objętości płuc (CSV)](materialy/4_5_karta_objetosci_pluc.csv) najpierw zasłoń odpowiedzi. Każdy wiersz opisz w dwóch zdaniach: „co potwierdza raport” i „czego nie potwierdza”. [Piętnaście pytań GIFT](question-bank/4_5.gift) to źródłowym plikiem z kluczem dla prowadzącego, nie gotowym quizem uczestnika.

### 3.1. Ten sam RV/TLC może wynikać z różnych objętości

**Cel:** nie mylić zwiększonego udziału procentowego objętości zalegającej ze zwiększeniem samej objętości zalegającej. RV to licznik, TLC to mianownik. Przy niezmienionym RV mniejsza TLC zwiększa iloraz. [Schemat ERS/ATS, ryc. 10](https://doi.org/10.1183/13993003.01499-2021) zaleca czytać ten wskaźnik po sprawdzeniu TLC i zestawiać go z innymi danymi, w tym z FEV₁/FVC. Podwyższone RV/TLC może wystąpić również przy niektórych wzorcach restrykcyjnych lub w próbie ograniczonej jakością. Sam wskaźnik nie rozstrzyga przyczyny.

| Karta | Fikcyjna informacja | Wniosek do zapisania |
| --- | --- | --- |
| IL1 | W dwóch ćwiczeniowych raportach RV wynosi 2,0 l, a TLC odpowiednio 5,0 i 4,0 l. | Udział RV wynosi 40% i 50%; RV w litrach się nie zmieniła. To rachunek, nie rozpoznanie ani próg. |
| IL2 | Raport A podaje RV 2,0 l i TLC 4,0 l, raport B RV 3,0 l i TLC 6,0 l. | Oba ilorazy dają 50%, choć objętości w litrach są różne. Nie przypisuj obu raportom identycznego wzorca. |
| IL3 | Pracownia opisuje TLC poniżej zakresu odniesienia i podwyższone RV/TLC w ocenialnej próbie. W skrócie nie ma wyniku FEV₁/FVC. | Zachowaj oba wyniki. Nie zastępuj nieznanego FEV₁/FVC założeniem o obturacji ani nie pomijaj obniżonej TLC. |
| IL4 | Wartość RV jest w bieżącym raporcie, a TLC tylko w opisie ze starszego badania. | Nie łącz wartości w nowy iloraz. Zapisz daty i poproś o odczyt z tej samej sesji. |

**Ćwiczenie:** [karta RV/TLC i mianownika (CSV)](materialy/4_5_karta_rv_tlc_i_mianownika.csv). W IL1 rozdziel zmianę ilorazu od zmiany RV. W IL2 powiedz, czego jeszcze brakuje, by opisać wzorzec względem odniesienia. Fikcyjne liczby służą wyłącznie lekturze raportu, nie wyznaczaniu progów, rozpoznaniu ani instruktażowi pomiaru.

<a id="tlc-i-wzorzec-mieszany"></a>

### 3.2. Niska FVC przy niskim FEV₁/FVC: czego nie rozstrzyga spirometria

[Standard interpretacyjny ERS/ATS, ryc. 10 i część o wzorcu mieszanym](https://publications.ersnet.org/content/erj/60/1/2101499) [2] opiera to rozróżnienie na dwóch ocenialnych wynikach poniżej dolnych granic ich własnych zakresów odniesienia: FEV₁/FVC i TLC. Przy niskich FEV₁/FVC oraz FVC bez wiarygodnego pomiaru TLC nie można rozstrzygnąć, czy współistnieje restrykcja. Obniżona FVC może wiązać się m.in. ze zwiększoną objętością zalegającą. W ćwiczeniu najpierw sprawdź jakość i źródło pomiaru TLC, następnie odczytaj wartości względem ich granic osobno. Klasyfikacja fizjologiczna nie jest rozpoznaniem przyczyny choroby.

| Karta | Fikcyjna informacja | Wniosek do zapisania |
|---|---|---|
| WMT1 | FEV₁/FVC oraz FVC poniżej dolnej granicy normy. Brak ocenialnej TLC. | Raport nie pozwala potwierdzić ani wykluczyć towarzyszącej restrykcji. Nie rozpoznawaj wzorca mieszanego z samej FVC. |
| WMT2 | FEV₁/FVC poniżej granicy, TLC w zakresie odniesienia, RV podwyższona w ocenialnej sesji. | Kryterium wzorca mieszanego nie jest spełnione. Podwyższona RV może pomóc wyjaśnić obniżoną FVC, jeżeli ją opisano. |
| WMT3 | FEV₁/FVC i TLC poniżej dolnych granic odniesienia; obie wartości ocenialne i z tej samej oceny. | W ćwiczeniu spełniono fizjologiczne kryterium wzorca mieszanego. Nie przypisuj przyczyny klinicznej. |
| WMT4 | TLC poniżej dolnej granicy przy FEV₁/FVC w zakresie odniesienia; obie wartości ocenialne. | Obniżona TLC wspiera klasyfikację restrykcyjną, ale bez obniżonego FEV₁/FVC kryterium wzorca mieszanego nie jest spełnione. |

**Ćwiczenie:** [karta TLC i wzorca mieszanego (CSV)](materialy/4_5_karta_tlc_i_wzorca_mieszanego.csv). Porównaj WMT1 z WMT2: brak wyniku nie jest równoważny wynikowi w zakresie odniesienia. Źródło odczytano 9 XII 2026. To ćwiczenie z odczytu raportu, nie instrukcja pomiaru ani samodzielnej diagnozy.

<a id="tlc-restrykcja-prosta-i-zlozona"></a>

### 3.3. Prosta i złożona restrykcja: odczyt ilorazów po ocenie TLC

[ERS/ATS 2022, ryc. 10](https://publications.ersnet.org/ers-lookup/tab-link/F10/590225) [2] rozpoczyna interpretację objętości od TLC. Gdy wiarygodna TLC jest niska, prawidłowe FRC/TLC i RV/TLC odpowiadają w schemacie prostej restrykcji. Jeśli co najmniej jeden z tych ilorazów przekracza górną granicę odniesienia, sprawdza się FEV₁/FVC: wartość nieobniżona odpowiada gałęzi złożonej restrykcji, a obniżona, w połączeniu z niską TLC, wzorcowi mieszanemu. Nie zastępuj brakujących lub nieocenialnych danych wartościami prawidłowymi. To opis wzorca czynnościowego, a nie ustalenie choroby ani samodzielna interpretacja wyniku pacjenta.

| Karta | Fikcyjna informacja | Wniosek do zapisania |
|---|---|---|
| RPZ1 | TLC poniżej dolnej granicy odniesienia; FRC/TLC i RV/TLC w zakresie odniesienia, odczyty ocenialne. | W schemacie objętościowym odpowiada to prostej restrykcji. Nie przypisuj przyczyny. |
| RPZ2 | TLC poniżej dolnej granicy, RV/TLC powyżej górnej, a FEV₁/FVC w zakresie odniesienia. | To przykład złożonej restrykcji w schemacie. Sam podwyższony RV/TLC nie oznacza wzorca mieszanego. |
| RPZ3 | TLC poniżej dolnej granicy, FRC/TLC powyżej górnej; FEV₁/FVC poniżej dolnej granicy. | Dane odpowiadają wzorcowi mieszanemu. Nie zastępuj obniżonego FEV₁/FVC interpretacją samej FRC. |
| RPZ4 | TLC poniżej dolnej granicy; RV/TLC podwyższony, ale FEV₁/FVC nieocenialny. | Brakuje informacji do rozróżnienia gałęzi złożonej i mieszanej. Nie uznawaj braku za wynik prawidłowy. |
| RPZ5 | W podsumowaniu jest niska TLC, ale brak raportu obu ilorazów objętości. Wartość FEV₁/FVC podano w zakresie odniesienia. | Można odnotować niską TLC przy potwierdzonej jakości, lecz brak podstaw do rozróżnienia prostej i złożonej restrykcji. |

**Ćwiczenie:** [karta RPZ (CSV)](materialy/4_5_karta_restrykcji_prostej_i_zlozonej.csv). Porównaj RPZ2 z RPZ4: ta sama informacja o objętościach pozostawia różny zakres wniosku, zależnie od jakości FEV₁/FVC. Źródło odczytano 9 XII 2026.

## 4. Materiały i źródła

1. Bhakta NR, McGowan A, Ramsey KA, et al. European Respiratory Society/American Thoracic Society technical statement: standardisation of the measurement of lung volumes, 2023 update. Eur Respir J. 2023;62(4):2201519. [Publikacja ERS](https://publications.ersnet.org/content/erj/62/4/2201519). EN; odczyt 6 XII 2026. Części o definicjach i porównaniu metod FRC; polska alternatywa w §§1–2.
2. Stanojevic S, Kaminsky DA, Miller MR, et al. ERS/ATS technical standard on interpretive strategies for routine lung function tests. Eur Respir J. 2022;60(1):2101499. [Publikacja ERS, ryc. 10](https://publications.ersnet.org/content/erj/60/1/2101499/). EN; odczyt 6 XII 2026. Materiał międzynarodowy; nie zastępuje lokalnej procedury ani opisu pracowni.
3. Bhakta NR, McGowan A, Ramsey KA, et al. Sprostowanie tabeli 3 do standardu ERS/ATS pomiaru objętości płuc. Eur Respir J. 2023;62(5):2251519. [doi:10.1183/13993003.51519-2022](https://doi.org/10.1183/13993003.51519-2022). EN; odczyt 8 XII 2026.

Nie kopiowano rycin wydawcy ani nagrań. Schemat jest autorskim streszczeniem toku ćwiczenia. Do dalszej pracy: kontrola jakości raportu pracowni, osobna recenzja kliniczna i test Moodle.
