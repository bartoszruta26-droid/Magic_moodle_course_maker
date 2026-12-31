# 12.2 — Pracownia porównywania opisów rezonansu serca

> Uzupełnienie [rozdziału teoretycznego w main](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/eb0be0e842e16cb3c7a2bec7d840b6727bb0a6b3/courses/08-badanie-kardiologiczne/modul-12/12-02/rozdzial.md). Materiał do niezależnego przeglądu kardiologicznego i radiologicznego. Wszystkie przypadki, liczby i obrazy są fikcyjne. Nie kwalifikujemy do rezonansu, nie wykonujemy badań ani nie programujemy urządzeń.

## 1. Zakres badania i porównywalność

Dokument SCMR dotyczący standaryzacji interpretacji i analizy obrazów CMR [1] przedstawia zasady umożliwiające powtarzalność ocen jakościowych i ilościowych. Odrębny dokument [2] omawia standaryzację protokołów. Analiza obrazu i wykonanie badania są odrębnymi etapami. W opisie należy rozróżnić pytanie kierujące badaniem, zakres dostępnych serii, sposób analizy i rzeczywisty wynik. Liczba pozbawiona metryki może być nieporównywalna z analogiczną liczbą z innego raportu. Przy bezpieczeństwie implantów nie wyciągamy wniosków z samej nazwy produktu; właściwy zespół ocenia konkretny wyrób oraz warunki.

## 2. Stacja A — cztery pola opisu

| Pole | Modelowy wpis | Co trzeba zachować |
|---|---|---|
| Cel | Ocena określonej właściwości | Rozróżnienie pytań o budowę, funkcję i tkankę |
| Zakres | Niektóre serie nie zostały wykonane | Nie dopisywać wyniku |
| Jakość | W raporcie podano ograniczenie | Ustalenie metody i wersji opisu |
| Status | Wynik, nieocenialność lub brak | Nie zamieniać braku na prawidłowy wynik |

```mermaid
flowchart TD
 A[Cel] --> B[Zakres]
 B --> C[Jakosc i metryka]
 C --> D[Wynik lub brak]
 D --> E[Przekaz do zespolu]
```

Alternatywa tekstowa: ustal cel, zakres, jakość i status zapisu. Nie jest to algorytm diagnostyczny.

## 3. Stacja B — sześć kart korekty

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR1 | Brak opisu serii uznano za jej wynik ujemny. | Oznacz brak. |
| MR2 | Dwie wartości procentowe nazwano jednakowymi objętościami. | Rozdziel licznik i mianownik. |
| MR3 | Metrykę oprogramowania pominięto. | Zapisz ograniczenie porównania. |
| MR4 | Dane z odmiennych dat uznano za jednoczesne. | Zachowaj chronologię. |
| MR5 | Nazwę implantu uznano za dopuszczenie do badania. | Nie kwalifikuj; właściwy zespół. |
| MR6 | W rzeczywistym zagrożeniu oczekuje się na interpretację raportu. | Natychmiast wezwać 112/999. |

## 4. Pracownia rachunkowa i przekazanie

W dwóch abstrakcyjnych zestawach A=(60,120) i B=(40,80) ilorazy pierwszej do drugiej liczby wynoszą 0,5. Równość ilorazów nie oznacza identyczności składników. Nie są to dane obrazowania ani wartości referencyjne. W fikcyjnym rejestrze 12 dokumentów dziewięć ma oznaczenie zakresu, siedem opis jakości, sześć oba. Oba: 50%; tylko zakres: trzy; tylko jakość: jedna; żadne: dwie. Oceniana jest kompletność zapisów, nie stan zdrowia.

Przygotuj trzyzdaniową notę wskazującą cel, brak danych oraz źródło wymagające wyjaśnienia. Prowadzący ocenia poprawność rozróżnień bez ustalania rozpoznania. Cel rozbudowy 2500–3500 słów.

[H5P — cztery pola opisu rezonansu](rezonans.h5p): klikalna mapa, wybór etapów infografiki, autorski GIF 4 klatki/3,2 s bez zapętlenia, trzy zadania z wyjaśnieniami. Alternatywa tekstowa: karty MR1–MR6. Pakiet content-only wymaga bibliotek z manifestu; próba importu, renderowania oraz dostępności w Moodle otwarta.

## 5. Stacja C — zakres referencyjny a metoda opracowania obrazu

W międzynarodowym badaniu Healthy Hearts Consortium [3] wykorzystano 9088 badań CMR osób uznanych za zdrowe. Analizowano odrębne metody segmentacji obrazu oraz wpływ cech aparatury i populacji na wartości referencyjne. Dane obejmowały dorosłych w wieku 18–83 lat; przeważały obrazy uzyskane przy natężeniu pola 1,5 T. Zakresy podano jako 95-procentowe przedziały predykcji, a nie przedziały ufności średniej. Nie można zatem wnioskować, że dwie liczby opatrzone taką samą jednostką zawsze odnoszą się do dokładnie tej samej definicji, ani że pojedyncza wartość poza zakresem automatycznie rozstrzyga o rozpoznaniu. W pracowni nie stosuje się rzeczywistych zakresów klinicznych.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR7 | Trzy metody segmentacji nazwano trzema niezależnymi grupami osób. | Rozdziel metody i jednostki obserwacji. |
| MR8 | Zakres predykcji nazwano przedziałem ufności średniej. | Zachowaj różne cele statystyczne. |
| MR9 | Zakres dla dorosłych przeniesiono na dzieci. | Oznacz granicę populacji. |
| MR10 | Wyniki z kilku metod połączono bez metryki. | Zachowaj sposób analizy. |
| MR11 | Liczba poza umownym przedziałem stała się rozpoznaniem. | To nie jest kryterium kliniczne. |
| MR12 | W rzeczywistym zagrożeniu oczekuje się na obliczenia. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** 8779/9088 ≈ 96,6%, czyli udział obrazów z jednej kategorii aparatury w publikacji, nie odsetek zdrowych osób w populacji. W syntetycznym rejestrze oznacz osobno metodę, populację odniesienia, rodzaj przedziału i zakres porównania. H5P pozostaje powiązany.

## 6. Stacja D — ustrukturyzowany raport i oddzielna kontrola jakości

W projekcie opisanym w materiałach AMIA [4] wdrożono ustrukturyzowane raportowanie CMR z przekazywaniem danych z oprogramowania wspomagającego segmentację. Lekarz oceniający obrazy nadal weryfikował i w razie potrzeby korygował segmentację. Autorzy ocenili m.in. kompletność parametrów, ujednolicenie raportów i deklarowaną efektywność pracy. W ankiecie odpowiedziało 18 spośród 25 zaproszonych lekarzy i osób szkolących się; 14 z 18 respondentów zgłaszało zwiększoną efektywność raportowania. Nie jest to odsetek poprawnych diagnoz ani bezpośrednio zmierzona korzyść kliniczna dla pacjentów. Automatyczne przeniesienie danych nie zastępuje odpowiedzialnego sprawdzenia ich źródła i poprawności.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR13 | 18 respondentów nazwano 18 pacjentami. | Rozdziel jednostki. |
| MR14 | 14/18 uznano za odsetek prawidłowych rozpoznań. | To deklaracja efektywności pracy. |
| MR15 | Automatyczne wypełnienie pola uznano za wynik zweryfikowany. | Rozdziel transfer i ocenę. |
| MR16 | Brak źródła metryki zastąpiono przypuszczeniem. | Oznacz niewiadomą. |
| MR17 | Poprawę kompletności utożsamiono z wynikiem zdrowotnym. | Oddziel miary. |
| MR18 | W faktycznym zagrożeniu oczekuje się na formalne zakończenie raportu. | Natychmiast wezwać właściwą pomoc. |

**Ćwiczenie:** 18/25=72%, czyli udział respondentów, a 14/18≈77,8% deklaracji zwiększonej efektywności wśród odpowiadających. Nie przypisuj odpowiedzi pozostałym siedmiu osobom. Przygotuj fikcyjną metrykę źródła, statusu i zakresu; nie analizuj obrazów klinicznych. H5P pozostaje powiązany.

## 7. Stacja E — trzy warstwy raportu i odpowiedź na pytanie

Huang i wsp. [5] zaproponowali w 2020 r. ustrukturyzowany szablon CMR dostosowany do warunków chińskich, łącząc zalecenia SCMR z doświadczeniem zawodowym zdobytym w Chinach i Niemczech. Jego części dotyczą metody i aparatury, ustaleń odnoszących się do budowy, funkcji oraz charakterystyki tkanki, a następnie podsumowania i wniosków. Opracowanie szablonu nie jest tożsame z empirycznym wykazaniem jego skuteczności w każdej placówce. Dla kursanta ważne jest rozróżnienie opisu źródłowego od podsumowania i ustalenie, czy podsumowanie odpowiada na postawione pytanie. Nie kopiujemy formularza ani nie analizujemy rzeczywistych obrazów.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR19 | Wnioski zawierają liczbę nieobecną w źródłowym opisie. | Wyjaśnij pochodzenie. |
| MR20 | Metodę zapisano jako nieprawidłowość budowy. | Rozdziel warstwy raportu. |
| MR21 | Pole charakterystyki tkanki jest puste. | Oznacz brak, nie wpisuj wyniku ujemnego. |
| MR22 | Przyjęto, że lokalny szablon obowiązuje w każdej placówce. | Sprawdź kontekst i właściwy standard. |
| MR23 | Zastosowanie formularza uznano za dowód skuteczności diagnostycznej. | Oddziel wdrożenie i walidację. |
| MR24 | W realnym zagrożeniu oczekuje się na dopisanie podsumowania. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** w dwunastu modelowych raportach dziesięć zawiera opis metody, osiem podsumowanie, siedem oba. Oba: 58,3%; tylko metoda: trzy; tylko podsumowanie: jeden; żadne: jeden. Wskaźnik nie wskazuje liczby prawidłowych rozpoznań. Przygotuj krótką notę o brakach i zakresie wniosków, bez podejmowania decyzji medycznej. H5P pozostaje powiązany.

## 8. Stacja F — powtarzalność globalna i regionalna

Böttcher i wsp. [6] ocenili powtarzalność mapowania T1 i T2 w badaniu 50 zdrowych ochotników, u których uzyskano po dwa badania CMR. Analizowano zarówno wartości ogólne, jak i regionalne. Współczynniki ICC dla miar globalnych wynosiły 0,88 i 0,91, a dla niektórych obszarów były odmienne. Autorzy wykazali, że powtarzalność zależała od rozpatrywanej lokalizacji i właściwości pomiarowej. Nie można zatem wnioskować o każdym segmencie na podstawie rzetelności miary globalnej. Współczynnik ICC nie oznacza również błędu bezwzględnego ani odsetka prawidłowych rozpoznań. Badanie zdrowych ochotników nie zastępuje walidacji w określonych grupach klinicznych.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR25 | Dwa badania każdej osoby nazwano dwiema niezależnymi grupami. | Zachowaj pary i identyfikatory. |
| MR26 | Miary T1 i T2 opisano jako jedną właściwość. | Rozdziel nazwy. |
| MR27 | Współczynnik 0,91 nazwano 91% trafnych diagnoz. | To miara rzetelności. |
| MR28 | Powtarzalność globalną przypisano każdemu segmentowi. | Zachowaj zakres przestrzenny. |
| MR29 | Wyniki zdrowych uczestników zastosowano bezpośrednio u wszystkich chorych. | Oznacz granicę populacji. |
| MR30 | W realnym zagrożeniu oczekuje się na obliczenie. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** w fikcyjnych czterech regionach wartości to 2, 4, 6 i 8; średnia wynosi 5. Z samej średniej nie można odtworzyć pojedynczego regionu. Przygotuj opis metody, obszaru, czasu i statusu wyniku, bez analizowania klinicznych obrazów ani wyznaczania progów. H5P pozostaje powiązany.

## 9. Stacja G — od cechy radiomicznej do zakresu dowodu

Jang i wsp. [7] oceniali powtarzalność cech radiomicznych mięśnia sercowego w różnych sekwencjach CMR, uwzględniając eksperyment fantomowy, 10 zdrowych uczestników i 51 pacjentów z powtórnym obrazowaniem w tej samej sesji. Trzech oceniających niezależnie wyznaczało obszar mięśnia sercowego. W analizie uwzględniono 1023 cechy; w zależności od sekwencji odsetek cech spełniających przyjęte kryterium powtarzalności między oceniającymi wynosił 32–47%, a wewnątrzoceniającego 61–73%. To odsetki cech, nie osób, u których uzyskano prawidłowe rozpoznanie. Wysoka powtarzalność pojedynczej cechy nie dowodzi jej klinicznej przydatności. Nie analizujemy obrazów pacjentów i nie tworzymy klinicznego klasyfikatora.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR31 | 1023 cechy nazwano uczestnikami. | Rozdziel liczebności. |
| MR32 | 47% uznano za czułość diagnostyczną. | To udział cech spełniających kryterium powtarzalności. |
| MR33 | Powtarzalność u tego samego oceniającego przypisano różnym osobom. | Rozróżnij rodzaje zgodności. |
| MR34 | Cechę z jednej sekwencji uogólniono na wszystkie. | Sprawdź sposób uzyskania danych. |
| MR35 | Brak opisu granic obszaru zastąpiono domysłem. | Zachowaj niewiadomą. |
| MR36 | W realnym zagrożeniu oczekuje się na obliczenie. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** w fikcyjnej tabeli 20 cech osiem spełnia warunek A, 12 warunek B i sześć oba. Oba: 30%; co najmniej jeden: 14/20 = 70%. Dane abstrakcyjne opisują kryteria techniczne, nie stan serca. W metryce wskaż rodzaj sekwencji, obszar, oceniającego, kryterium i ograniczenie. H5P pozostaje powiązany.

## 10. Stacja H — zgodność między aparatami a powtórzenie analizy

Yamlome i Jordan [8] analizowali retrospektywnie 45 par map T1 uzyskanych u 15 zdrowych ochotników przy użyciu aparatów o różnej indukcji pola magnetycznego. Wyodrębniono 1023 cechy radiomiczne. W badaniu odróżniono powtórne wyznaczanie obszaru przy tym samym polu od porównania między aparatami. Wśród cech analizowanych pomiędzy aparatami tylko 7% wykazywało dobrą odtwarzalność według przyjętej klasyfikacji. Nie jest to odsetek poprawnych obrazów ani prawidłowych rozpoznań. Wynik dotyczy określonej analizy i zdrowych uczestników. Nie pozwala orzekać o stanie serca na podstawie samego współczynnika zgodności.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR37 | 45 par map uznano za 45 unikatowych osób. | Rozdziel jednostki projektu. |
| MR38 | Powtarzalność segmentacji przeniesiono na każdy aparat. | Zachowaj odrębne warunki porównania. |
| MR39 | 7% nazwano czułością diagnostyczną. | To udział cech w kategorii odtwarzalności. |
| MR40 | Zmianę aparatu pominięto w metryce. | Oznacz źródło i warunki. |
| MR41 | Zgodność cech uznano za dowód skutecznej terapii. | Oddziel miary techniczne od klinicznych. |
| MR42 | W realnym zagrożeniu oczekuje się na obliczenie. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** modelowych 15 par opisano czterema polami: urządzenie, wersja analizy, zakres obszaru i status porównania. Ustal, których brak, nie wykonując segmentacji. Nie przenoś niepotwierdzonych danych do raportu. H5P pozostaje powiązany.

## 11. Stacja I — zmienność metody i niezależne odniesienie

Heiberg i wsp. [9] analizowali dane 214 pacjentów z dwóch wieloośrodkowych prób, oceniając zmienność oszacowania obszaru zawału w obrazowaniu CMR. Badanie wykazało znaczną zależność wyników konkretnej metody analizy od położenia i rozmiaru obszaru odniesienia oraz przyjętych ustawień analitycznych. Zgodność z niezależnym wyznaczeniem obszaru przez laboratorium centralne była ograniczona. Nie jest to dowód, że każde obrazowanie CMR jest niewiarygodne. W dokumentacji dydaktycznej odróżniamy akwizycję obrazu, zastosowany sposób analizy, źródło odniesienia i interpretację kliniczną. Nie podajemy instrukcji segmentacji ani progów medycznych.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR43 | Dane dwóch prób nazwano dwiema osobami. | Rozdziel jednostki projektu. |
| MR44 | Zmienność jednego algorytmu przypisano wszystkim obrazowaniom CMR. | Ogranicz wniosek do metody. |
| MR45 | Brak nazwy metody zastąpiono domysłem. | Oznacz niewiadomą. |
| MR46 | Wynik analizy uznano za niezależną walidację tej samej analizy. | Sprawdź źródło odniesienia. |
| MR47 | Wynik techniczny utożsamiono z oceną stanu zdrowia. | Oddziel miary. |
| MR48 | W realnym zagrożeniu oczekuje się na obliczenia. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** porównaj dwa fikcyjne raporty opisowe, z których jeden nie podaje wersji algorytmu. Oznacz zakres porównania, brakujące metadane i pytanie do właściwego specjalisty. Nie analizuj rzeczywistych obrazów. H5P pozostaje powiązany.

## 12. Stacja J — powtarzalność poszczególnych cech i granice agregacji

Raisi-Estabragh i wsp. [10] analizowali 54 pary badań CMR test–retest z wieloośrodkowego zbioru obejmującego różne systemy. Z każdego badania wyprowadzano 280 cech radiomicznych, a ich powtarzalność różniła się nawet wewnątrz tej samej kategorii. Dobre właściwości części cech nie oznaczają równoważności całej kategorii ani potwierdzonej trafności rozpoznania. Autorzy wskazali konieczność dalszej oceny użyteczności klinicznej w większych zbiorach. W ćwiczeniu nie wykonuje się segmentacji ani analizy obrazów medycznych. Porównujemy wyłącznie fikcyjne tabele metadanych i jakości pomiaru.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR49 | 54 pary nazwano 108 niezależnymi uczestnikami. | Rozdziel pary i osoby. |
| MR50 | 280 cech uznano za liczbę rozpoznań. | Rozpoznaj jednostkę. |
| MR51 | Powtarzalność jednej cechy przypisano całej kategorii. | Zachowaj poziom agregacji. |
| MR52 | Wysoki ICC uznano za dowód skutecznego leczenia. | Oddziel miarę techniczną i kliniczną. |
| MR53 | Rodzaj analizy zaginął przy eksporcie. | Oznacz ograniczenie i wyjaśnij. |
| MR54 | W realnym zagrożeniu oczekuje się na obliczenie. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** w dwóch fikcyjnych kategoriach po 10 cech w pierwszej osiem, a w drugiej trzy spełniają umowny warunek jakości. Łącznie 11/20 = 55%. Nie jest to trafność diagnostyczna. Zachowaj osobne kategorie i statusy. H5P pozostaje powiązany.

## 13. Stacja K — precyzja powtórnego pomiaru a czas analizy

Bhuva i wsp. [11] porównali precyzję obliczeń z powtórnych badań CMR u 110 osób z pięciu kategorii chorób, pięciu instytucji i systemów dwóch producentów. Model uczono na 599 niezależnych przypadkach. Autorzy odnotowali zbliżoną precyzję określonych miar u człowieka i w analizie automatycznej oraz różnicę w czasie tej analizy (0,07 wobec 13 minut). Czas tej czynności nie jest czasem całego badania, wizyty ani uzyskania rozpoznania. Brak znamiennej różnicy nie dowodzi równoważności wszystkich metod w każdym zastosowaniu.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR55 | 599 przypadków nazwano kohortą powtórnego pomiaru. | Rozdziel dane rozwoju i oceny. |
| MR56 | Czas analizy nazwano czasem całej procedury. | Zachowaj rzeczywisty zakres pomiaru. |
| MR57 | Współczynnik zmienności nazwano trafnością diagnostyczną. | Rozdziel właściwości pomiarowe. |
| MR58 | Pięć instytucji utożsamiono z wszystkimi możliwymi ośrodkami. | Zapisz granice uogólnienia. |
| MR59 | Brak znamiennej różnicy nazwano gwarancją równoważności. | Uwzględnij projekt i niepewność. |
| MR60 | Nagłe realne zagrożenie ma czekać na model. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** w abstrakcyjnym zadaniu czynność A trwa dwie minuty zamiast dziesięciu, lecz czas innych etapów nie jest znany. Skrócenie wynosi 80% dla czynności A, niekoniecznie dla całości. Wskaż nazwę mierzonego etapu, zakres, wersję metody i ograniczenie. H5P pozostaje powiązany.

## 14. Stacja L — zgodność ekspertów i odniesienie konsensusowe

Suinesiaputra i wsp. [12] zlecili siedmiu niezależnym ekspertom z siedmiu laboratoriów analizę tych samych piętnastu zestawów CMR. Utworzono odniesienie konsensusowe. Zgodność ekspertów z konsensusem była większa niż zgodność pomiędzy ekspertami. Wynik pokazuje, że powtarzalność wewnątrz jednego ośrodka nie przesądza o zgodności między ośrodkami. Konsensus jest zbudowany z ocen ekspertów, nie stanowi niezależnego pomiaru rzeczywistej wartości anatomicznej. Badanie nie dowodzi też, że zgodność uzyskana w określonym projekcie występuje w każdej populacji.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR61 | 105 odczytów uznano za 105 niezależnych osób. | To wielokrotne oceny piętnastu zestawów. |
| MR62 | Wynik jednego laboratorium nazwano wynikiem wszystkich. | Zachowaj źródło oceny. |
| MR63 | Konsensus nazwano niezależną prawdą anatomiczną. | Określ, jak powstało odniesienie. |
| MR64 | Zgodność wewnętrzną utożsamiono z międzyośrodkową. | Rozdziel zakres porównania. |
| MR65 | Nie podano wersji raportu. | Zapisz brak i poproś o wyjaśnienie. |
| MR66 | Opis realnego zagrożenia ma czekać na konsensus. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** trzy fikcyjne zespoły otrzymują cztery abstrakcyjne rekordy każdy. Łącznie powstaje 12 opinii, lecz tylko cztery rekordy źródłowe. Zatrzymaj identyfikatory rekordów i zespołów; rozdziel niezgodność, brak danych oraz ustaloną wspólną wersję. Nie analizuj realnych obrazów. H5P pozostaje powiązany.

## 15. Stacja M — szkolenie wstępne a potwierdzona kompetencja

Hedström i wsp. [13] porównali oceny danych CMR pochodzących od 15 pacjentów, wykonane przez pięć osób o różnym doświadczeniu: dwóch całkowicie początkujących, jedną osobę z pewnym doświadczeniem i dwóch ekspertów. Po wstępnym szkoleniu poprawiła się dokładność części pomiarów początkujących, lecz pozostały problemy z obciążeniem wyniku i precyzją. Jest to argument na rzecz rozróżnienia szkolenia, obiektywnych dowodów umiejętności i dalszego nadzoru. Nie oznacza, że sam udział w kursie nadaje uprawnienia do interpretacji obrazowania serca. W tym warsztacie nie wykonujemy analizy realnych danych CMR.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| MR67 | Pięciu oceniających uznano za pięciu badanych pacjentów. | Rozdziel role i jednostki. |
| MR68 | Poprawę średniej dokładności uznano za brak błędów każdego odczytu. | Zachowaj rozkład i ograniczenia. |
| MR69 | Listę obecności uznano za potwierdzenie kompetencji. | Rozdziel uczestnictwo i ocenę. |
| MR70 | Wynik początkujących przypisano wszystkim grupom doświadczenia. | Zachowaj zakres porównania. |
| MR71 | Nie uwzględniono informacji o sprostowaniu publikacji. | Sprawdź aktualną wersję źródła. |
| MR72 | Realne zagrożenie ma czekać na ćwiczenie. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** w dwunastu modelowych ocenach dziewięć ma potwierdzone wykonanie zadania, siedem opis informacji zwrotnej, sześć oba. Oba: 50%; co najmniej jedno: 83,3%. To kompletność dokumentacji szkolenia, nie skuteczność kliniczna. H5P pozostaje powiązany.

## Źródła

1. Schulz-Menger J i wsp. Standardized image interpretation and post-processing in cardiovascular magnetic resonance — 2020 update. J Cardiovasc Magn Reson. 2020;22:19. [PMID 32160925](https://pubmed.ncbi.nlm.nih.gov/32160925/), DOI 10.1186/s12968-020-00610-6.
2. SCMR. Standardized cardiovascular magnetic resonance imaging (CMR) protocols: 2020 update. [PMID 32089132](https://pubmed.ncbi.nlm.nih.gov/32089132/).

3. Raisi-Estabragh Z, Szabo L, McCracken C i wsp. [Cardiovascular Magnetic Resonance Reference Ranges From the Healthy Hearts Consortium](https://pubmed.ncbi.nlm.nih.gov/38613554/). JACC Cardiovasc Imaging. 2024;17(7):746–762. DOI: 10.1016/j.jcmg.2024.01.009.

4. [Impact of Automated Transfer of Semi-Automated Segmentation and Structured Report Rule Requirements on Cardiac MRI Report Quality, Standardization, and Efficiency](https://pmc.ncbi.nlm.nih.gov/articles/PMC12099410/). AMIA Annu Symp Proc. 2024:950–959. PMID 40417532. EN, odczyt abstraktu i części Results 30.12.2026. Odsyłacz do otwartego artykułu, parafraza autorska.

EN, abstrakty odczytano 30.12.2026. Parafrazy, diagram, animacja i scenariusze autorskie; recenzja kliniczna otwarta.

5. Huang Y, Zhou H, Feng Y i wsp. Structured reporting of cardiovascular magnetic resonance based on expert consensuses and guidelines. Aging Med (Milton). 2020;3(1):40–47. [PMID 32232191](https://pubmed.ncbi.nlm.nih.gov/32232191/), DOI 10.1002/agm2.12100. EN/Chiny, abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny.

6. Böttcher B, Lorbeer R, Stöcklein S i wsp. Global and Regional Test-Retest Reproducibility of Native T1 and T2 Mapping in Cardiac Magnetic Resonance Imaging. J Magn Reson Imaging. 2021;54(6):1763–1772. [PMID 34075646](https://pubmed.ncbi.nlm.nih.gov/34075646/), DOI 10.1002/jmri.27755. EN/Niemcy, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

7. Jang J, Ngo LH, Mancio J i wsp. Reproducibility of Segmentation-based Myocardial Radiomic Features with Cardiac MRI. Radiol Cardiothorac Imaging. 2020;2(3):e190216. [PMID 32734275](https://pubmed.ncbi.nlm.nih.gov/32734275/), DOI 10.1148/ryct.2020190216. EN, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

8. Yamlome P, Jordan JH. Effect of magnetic field strength and segmentation variability on the reproducibility and repeatability of radiomic texture features in cardiovascular magnetic resonance parametric mapping. Int J Cardiovasc Imaging. 2025;41(2):325–337. [PMID 39776324](https://pubmed.ncbi.nlm.nih.gov/39776324/), DOI 10.1007/s10554-024-03312-7. EN, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

9. Heiberg E, Engblom H, Carlsson M i wsp. Infarct quantification with cardiovascular magnetic resonance using "standard deviation from remote" is unreliable: validation in multi-centre multi-vendor data. J Cardiovasc Magn Reson. 2022;24(1):53. [PMID 36336693](https://pubmed.ncbi.nlm.nih.gov/36336693/), [pełny tekst PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9639305/), DOI 10.1186/s12968-022-00888-8. EN, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

10. Raisi-Estabragh Z, Gkontra P, Jaggi A i wsp. Repeatability of Cardiac Magnetic Resonance Radiomics: A Multi-Centre Multi-Vendor Test-Retest Study. Front Cardiovasc Med. 2020;7:586236. [PMID 33344517](https://pubmed.ncbi.nlm.nih.gov/33344517/), [pełny tekst PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7738466/), DOI 10.3389/fcvm.2020.586236. EN, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

11. Bhuva A, Bai W, Lau C i wsp. A Multicenter, Scan-Rescan, Human and Machine Learning CMR Study to Test Generalizability and Precision in Imaging Biomarker Analysis. Circ Cardiovasc Imaging. 2019;12(10):e009214. [PMID 31547689](https://pubmed.ncbi.nlm.nih.gov/31547689/), DOI 10.1161/CIRCIMAGING.119.009214. EN, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

12. Suinesiaputra A, Bluemke DA, Cowan BR i wsp. Quantification of LV function and mass by cardiovascular magnetic resonance: multi-center variability and consensus contours. J Cardiovasc Magn Reson. 2015;17:63. [PMID 26215273](https://pubmed.ncbi.nlm.nih.gov/26215273/), [pełny tekst](https://link.springer.com/article/10.1186/s12968-015-0170-9), CC BY według [repozytorium KCL](https://kclpure.kcl.ac.uk/portal/en/publications/quantification-of-lv-function-and-mass-by-cardiovascular-magnetic/), odczyt 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

13. Hedström E, Ishida M, Sepúlveda-Martínez A i wsp. The effect of initial teaching on evaluation of left ventricular volumes by cardiovascular magnetic resonance imaging: comparison between complete and intermediate beginners and experienced observers. BMC Med Imaging. 2017;17:33. [PMID 28514940](https://pubmed.ncbi.nlm.nih.gov/28514940/), DOI 10.1186/s12880-017-0197-5; [sprostowanie PMID 35272612](https://pubmed.ncbi.nlm.nih.gov/35272612/). EN, abstrakt i informacja o sprostowaniu odczytane 31.12.2026. Parafraza autorska; scenariusz syntetyczny.
