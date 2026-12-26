# 8.2. Farmakoterapia w endokrynologii

> Szkic dydaktyczny: odczyt dokumentacji produktu, przekazanie planu i opis podejrzenia działania niepożądanego. Bez doboru preparatu, schematu, dawkowania ani decyzji o zmianie leczenia. Decyzje kliniczne należą do uprawnionego zespołu. Kolejne części powinny omówić grupy leków ze źródłami właściwymi dla każdej z nich.

## 1. Cele

Po ćwiczeniu uczestnik potrafi zidentyfikować właściwą charakterystykę produktu leczniczego (ChPL), wskazać sekcję odpowiadającą na postawione pytanie i zapisać czego wciąż nie wiadomo. Rozróżnia zatwierdzoną informację o jednym produkcie od rekomendacji odnoszącej się do określonej populacji. Przed przekazaniem notatki odróżnia relację osoby od sprawdzonego dokumentu.

## 2. Najpierw tożsamość produktu, potem interpretacja

W polskim kontekście punktem wyjścia jest Rejestr Produktów Leczniczych wskazany przez URPL [1]. Zapisz nazwę, moc, postać, źródło dokumentu i datę jego sprawdzenia. Jeżeli nazwy lub postaci nie można rozstrzygnąć, zanotuj informację jako niepotwierdzoną; nie dobieraj charakterystyki „najbardziej podobnego” produktu. Data otwarcia dokumentu nie jest datą jego ostatniej aktualizacji: zapisuj je oddzielnie, a brak widocznej daty oznacz jawnie.

| Pytanie do ćwiczenia | Sekcja ChPL według wzoru EMA [2] | Czego odczyt nie rozstrzyga |
|---|---|---|
| Jaki produkt opisuje dokument? | 1–3: nazwa, skład i postać | Czy tę właśnie postać dana osoba faktycznie stosuje |
| Jakie wskazania ujęto w tym dokumencie? | 4.1: wskazania | Czy odnalezione wskazanie dotyczy konkretnego przypadku |
| Gdzie osobno opisano przeciwwskazania i środki ostrożności? | 4.3: przeciwwskazania; 4.4: ostrzeżenia i środki ostrożności | Jak zespół oceni sytuację, której opis w notatce jest niepełny |
| Gdzie sprawdzić informację o interakcjach i działaniach niepożądanych? | 4.5: interakcje; 4.8: działania niepożądane | Czy zgłoszony objaw wywołał dany produkt |

## 3. Jedno pytanie, trzy różne dokumenty

| Dokument | Do czego służy w ćwiczeniu | Co zapisać przy przekazaniu |
|---|---|---|
| ChPL | Sprawdzenie informacji dotyczącej dokładnie zidentyfikowanego produktu | Nazwa, moc, postać, odsyłacz, punkt dokumentu i data sprawdzenia |
| Wytyczne kliniczne | Ustalenie, czego dotyczy rekomendacja i jaką populację obejmuje | Organizacja, rok, populacja i ograniczenie zastosowania |
| Plan zespołu opieki | Sprawdzenie tego, co uzgodniono w danym przypadku | Autor i data uzgodnienia, osoba odpowiedzialna, stan potwierdzenia |

Rozbieżność między dokumentami zapisz jako pytanie do rozstrzygnięcia i wskaż, z czego pochodzi każde stwierdzenie. Nie doklejaj punktu ChPL do planu jako nowego zalecenia. Analogicznie, brak udokumentowanego planu nie potwierdza, że planu nigdy nie było. O uzgodnieniu listy leków i odpowiedzialności za przegląd była mowa w [8.1](8_1_wprowadzenie_do_zintegrowanego_leczenia.md).

```mermaid
flowchart TD
    A["Ustal pytanie i tożsamość produktu"] --> B{"Czy potwierdzono nazwę i postać?"}
    B -->|Nie| C["Zapisz brak i poproś o weryfikację"]
    B -->|Tak| D["Odszukaj właściwy punkt ChPL"]
    D --> E["Oddziel zapis dokumentu od rekomendacji i planu"]
    E --> F["Przekaż źródło oraz pytanie otwarte"]
```

Alternatywa tekstowa: gdy produktu nie można rozpoznać, przekaż informację o braku zamiast zgadywać. Gdy tożsamość jest potwierdzona, odczytaj odpowiadającą pytaniu sekcję ChPL. W notatce oddziel odczyt dokumentu, rekomendację i aktualny plan.

## 4. Warsztat: informacja a wniosek

Pracuj na [karcie przypadków CSV](materialy/8_2_karta_zrodel_chpl.csv). Wszystkie nazwy zastępcze i dane są fikcyjne. W każdej odpowiedzi podaj ustalony fakt, brakującą informację, dokument potrzebny do weryfikacji i pytanie do osoby odpowiedzialnej. Nie proponuj dawkowania, zamiany ani odstawienia.

- **A. Dwie postacie pod podobną nazwą.** Potwierdzono nazwę z relacji, ale nie postać. Wpisz „postać niepotwierdzona”; poproś o źródło identyfikacji. Nie cytuj dokumentu pierwszego wyniku wyszukiwania.
- **B. Ostrzeżenie zapisano w rubryce „przeciwwskazanie”.** Wskaż 4.3 i 4.4 jako osobne sekcje. Skoryguj opis źródła, nie podejmując samodzielnie decyzji o zastosowaniu leku.
- **C. Ogólna rekomendacja i inna populacja.** Określ, kogo dotyczy zalecenie. Zacytowanie go nie potwierdza zgodności z aktualnym planem.
- **D. Wydruk bez oznaczenia wersji.** Zapisz wersję jako nieustaloną. Odszukaj aktualny dokument z rejestru dla potwierdzonego produktu, odnotuj źródło i datę sprawdzenia.

**Kryterium oceny:** poprawna odpowiedź wskazuje źródło lub jego brak, odróżnia fakt od hipotezy i wskazuje, co może rozstrzygnąć rozbieżność. Wpis „sprawdzono w internecie” bez dokumentu i sekcji nie spełnia kryterium.

## 5. Karta przekazania: kto zamyka pętlę monitorowania?

W tym ćwiczeniu nie ustalamy badań, terminów ani progów klinicznych. Spisujemy istniejący plan i pokazujemy jego luki. Brytyjskie wytyczne NICE NG5 uwzględniają potrzebę monitorowania w przeglądzie lekowym [3]. Używamy ich jako źródła zasad rozmowy i dokumentowania, nie jako polskich wymogów ani zaleceń dla pacjenta.

| Pole | Co wpisujesz | Czego nie dopowiadasz |
|---|---|---|
| Źródło i wersja | Nazwa dokumentu lub notatki zespołu oraz data | Nie utożsamiasz ostrzeżenia w ChPL z indywidualnym zleceniem |
| Uzgodniona czynność | Treść potwierdzonego planu lub „nie potwierdzono” | Nie ustalasz badania lub terminu na podstawie domysłu |
| Odpowiedzialność | Osobno kto organizuje kontrolę, kto ma odebrać wynik i kto potwierdza przekazanie | Nie zakładasz, że są to te same osoby |
| Stan wykonania | Odróżniasz zlecono, wykonano, wynik dostępny i odebrano | Nie nazywasz wyniku prawidłowym tylko dlatego, że jest dostępny |

**Przykład zapisu zamknięcia pętli:** „Plan zawiera uzgodnioną kontrolę. W notatce brak osoby, która odbierze wynik. Zespół ma potwierdzić właściciela zadania; nie odnotowano dotąd odebrania wyniku.” To opis obiegu informacji, nie plan leczenia.

| Przykład fikcyjny | Spodziewana reakcja uczestnika |
|---|---|
| E. Wypis potwierdza uzgodnienie kontroli, ale nie wskazuje osoby odbierającej wynik. | Wskaż lukę odpowiedzialności i poproś właściwy zespół o potwierdzenie. Nie wpisuj nazwiska z założenia. |
| F. Wynik jest widoczny, ale brak śladu jego odbioru. | Rozdziel dostępność dokumentu i potwierdzoną czynność. Nie wpisuj „sprawa zamknięta”. |
| G. Dwie notatki z różnych dni przypisują zadanie różnym członkom zespołu. | Zapisz daty i rozbieżność; poproś o ustalenie aktualnego właściciela. Nie ogłaszaj, że najnowsza notatka uchyla inną bez sprawdzenia. |
| H. Uczestnik czyta ostrzeżenie w ChPL, ale nie widzi indywidualnego planu. | Wskaż punkt źródła i zapytaj, jakie czynności uzgodniono. Nie zmieniaj planu. |

[Karta śladu przekazania (CSV)](materialy/8_2_karta_monitorowania.csv) zawiera fikcyjne wiersze E–H. W każdym ćwiczeniu oceniaj identyfikowalność źródła, jasność odpowiedzialności i wskazanie następnego kroku komunikacji, nie wybór terapii.

## 6. Podejrzenie działania niepożądanego: relacja, zgłoszenie i ocena

„Po zmianie produktu zauważono dolegliwość” opisuje następstwo w czasie. „Osoba podejrzewa związek z produktem” wiernie oddaje jej interpretację. Żadne z tych zdań samo nie dowodzi związku przyczynowego. URPL nie oczekuje od osoby zgłaszającej oceny przyczynowości i rozróżnia informacje potrzebne do przyjęcia zgłoszenia od informacji przydatnych do oceny przypadku [4,5].

| Co sprawdzasz | Co zanotować w ćwiczeniu | Co pozostaje nierozstrzygnięte |
| --- | --- | --- |
| Minimalne dane zgłoszenia | Czy można wskazać pacjenta i zgłaszającego oraz podać podejrzewany produkt i opisać reakcję. Używaj wyłącznie fikcyjnych identyfikatorów; zgłoszenie rzeczywiste ma osobny oficjalny formularz. | Kompletność minimum nie potwierdza mechanizmu ani rozpoznania. |
| Oś czasu | Co osoby relacjonują, co sprawdzono w dokumentacji, czy czas jest dokładny czy przybliżony. | Sam porządek zdarzeń nie rozstrzyga przyczyny. |
| Dane dodatkowe | Przydatne szczegóły potwierdzone w źródle, np. postać produktu i czas stosowania. Brak zapisz jawnie. | Nie zastępuj danych domysłem i nie utożsamiaj pełniejszego opisu z już przeprowadzoną oceną. |
| Dwa tory komunikacji | Oddziel zgłoszenie do nadzoru nad bezpieczeństwem leków od kontaktu z zespołem opieki w sprawie bieżącego stanu. | Złożenie zgłoszenia nie jest poradą medyczną, oceną pilności ani decyzją o zmianie leczenia. |

**Warsztat:** przygotuj jedno zdanie obserwacyjne i jedno zdanie o braku informacji. Oznacz, czy każdy element pochodzi z relacji osoby, z dokumentu, czy z własnej interpretacji. Ćwiczenie nie polega na wysłaniu zgłoszenia, zalogowaniu się do formularza lub dopisywaniu prawdziwych danych.

| Kod | Fikcyjna sytuacja | Oczekiwany wniosek |
| --- | --- | --- |
| I | Osoba wiąże nową dolegliwość z produktem A; kolejność zdarzeń jest orientacyjna. | relacja i podejrzenie; czas przybliżony. Nie potwierdzaj przyczyny na podstawie kolejności. |
| J | W opisie jest dolegliwość i grupa leków; brak nazwy podejrzewanego produktu. | brakuje identyfikacji produktu. Nie wybieraj produktu na podstawie podobnej nazwy. |
| K | Uczestnik podaje nazwę produktu i dolegliwość; brak kontaktu zgłaszającego. | brakuje pola identyfikacji zgłaszającego w ćwiczeniu. Nie wpisuj prawdziwego kontaktu do publicznego ćwiczenia. |
| L | Ktoś odnalazł dolegliwość w sekcji działań niepożądanych ChPL. | odczyt dokumentu nie potwierdza przyczyny u osoby. Nie zastępuj rozmowy z zespołem odsyłaczem do ChPL. |

[Karta ćwiczeń z podejrzeniem działania niepożądanego (CSV)](materialy/8_2_karta_podejrzenia.csv) jest kopią dydaktyczną tabeli, a nie formularzem URPL ani rejestrem pacjentów.

## 7. Przykład dwóch grup: uzupełnianie hormonu a hamowanie jego syntezy

Nazwa potoczna „lek na tarczycę” nie wystarcza do rozpoznania grupy. W ćwiczeniu najpierw sprawdź nazwę substancji i właściwą charakterystykę produktu, potem ustal, czy pytanie dotyczy **działania leku** (sekcja 5.1 ChPL), **dopuszczonych wskazań konkretnego produktu** (sekcja 4.1), czy **indywidualnego planu**. Te informacje nie są zamienne.

| Pytanie do źródła | Lewotyroksyna – przykład hormonu tarczycy [6] | Tiamazol – przykład leku przeciwtarczycowego [7] |
| --- | --- | --- |
| Co pokazuje sekcja 5.1? | Syntetyczny odpowiednik T4; w tkankach obwodowych może być przekształcany do T3. | Hamuje syntezę nowych hormonów tarczycy. Odczyt nie oznacza zablokowania uwalniania hormonów wytworzonych wcześniej. |
| Jaki jest cel porównania? | Rozpoznać ideę uzupełniania niedoboru w opisie tego zastosowania. | Rozpoznać ograniczanie wytwarzania, a nie dostarczanie hormonu. |
| Czego nie rozstrzyga? | Czy dany produkt, jego moc lub plan monitorowania odpowiada konkretnej sytuacji. | Czy w konkretnym przypadku przyczyną jest zwiększona synteza, ani jak powinien postąpić zespół. |

![Dwa mechanizmy. Lewotyroksyna to syntetyczny T4. Tiamazol hamuje syntezę nowych hormonów tarczycy. Porównanie nie jest wskazówką doboru leku.](materialy/8_2_mechanizmy_tarczycowe.svg)

Polskie ChPL [6,7] służą tu wyłącznie do odczytu mechanizmu i identyfikacji przykładu. Brytyjskie wytyczne NICE NG145 omawiają leczenie pierwotnej niedoczynności w innej sekcji niż postępowanie w nadczynności [8]. Taki podział pomaga dobrać pytanie do źródła, ale nie jest polską procedurą ani instrukcją wyboru produktu. Nie ustalaj typu choroby na podstawie samej nazwy leku, jednego wyniku ani listy leków bez kontekstu.

| Kod | Fikcyjna sytuacja | Co można stwierdzić | Następny krok w ćwiczeniu |
| --- | --- | --- | --- |
| M | Opis mówi tylko lek na tarczycę | Nie ustalono grupy produktu | Poproś o nazwę i postać przed wyborem ChPL |
| N | W opisie lewotyroksynę nazwano inhibitorem syntezy w tarczycy | Mylnie przypisano inny mechanizm | Odczytaj 5.1 przy potwierdzonym produkcie i skoryguj opis |
| O | Opis tiamazolu utożsamia zahamowanie syntezy z natychmiastowym usunięciem wcześniej wytworzonego hormonu | Pomylenie wytwarzania i uwalniania | Nazwij obie czynności oddzielnie; nie przewiduj przebiegu u osoby |
| P | Przy wspólnym rozdziale NICE ktoś dopisał polski obowiązkowy schemat | Pomylenie źródła i jurysdykcji | Zapisz zakres wytycznej i właściwy plan zespołu jako osobne źródła |

[Karta porównawcza (CSV)](materialy/8_2_karta_lekow_tarczycowych.csv) służy powtórzeniu trzech pól: **źródło i sekcja**, **co mówi tekst**, **czego ten tekst nie ustala**. Uczestnik nie dobiera, nie przelicza i nie zmienia terapii. Do sprawdzenia nieznanego zapisu wróć do §5, czyli do uzgodnionego sposobu przekazania pytania zespołowi.


## 8. Pracownia A: insulina i agonista receptora GLP-1 — identyfikacja mechanizmu

Celem pracowni jest odróżnienie grup leków, które wpływają na stężenie glukozy różnymi drogami. Uczestnicy nie wybierają preparatu dla osoby, nie uczą się przeliczania dawek i nie wykonują podania żadnego produktu. Pracują z publicznymi informacjami regulatora. Dwa produkty wybrano wyłącznie jako przykłady odczytu dokumentacji. Nie jest to porównanie skuteczności klinicznej w konkretnym przypadku ani rekomendacja zakupowa.

| Zagadnienie | Insulina glargine (przykład Lantus) [9] | Semaglutyd (przykład Ozempic) [10] |
|---|---|---|
| Rodzaj substancji | Analog insuliny | Agonista receptora GLP-1 |
| Cel odczytu mechanizmu | Rozpoznać działanie insuliny, nie ustalać schematu | Rozpoznać aktywację receptora GLP-1 i jej zależności |
| Pytanie do 5.1 ChPL | Jak opisano właściwości farmakodynamiczne analogu? | Jak opisano zależny od glukozy wpływ na wydzielanie insuliny i glukagonu? |
| Pytanie do 4.1 ChPL | Jak sformułowano wskazania konkretnego produktu? | Jak sformułowano wskazania konkretnego produktu? |
| Czego nie wnioskujemy | Nie znamy zasad stosowania przez konkretną osobę | Nie znamy wskazania, bezpieczeństwa ani możliwości zastąpienia innej terapii w konkretnym przypadku |

```mermaid
flowchart TD
 A[Potwierdzona substancja] --> B[Insulina glargine]
 A --> C[Semaglutyd]
 B --> D[Analog insuliny]
 C --> E[Agonista receptora GLP-1]
 D --> F[Odczytaj farmakodynamikę i ograniczenia ze źródła]
 E --> F
 F --> G[Indywidualny plan pozostaje odrębnym dokumentem]
```

**Opis alternatywny:** schemat oddziela analog insuliny od agonisty receptora GLP-1. Odczyt mechanizmu działania każdej substancji prowadzi do sprawdzenia źródła, nie do automatycznego wyboru terapii.

Przeczytaj karty [EMA – Lantus](https://www.ema.europa.eu/en/medicines/human/EPAR/lantus) i [EMA – Ozempic](https://www.ema.europa.eu/en/medicines/human/EPAR/ozempic). Do każdej przypisz trzy informacje: nazwę substancji, miejsce publikacji charakterystyki oraz różnicę mechanizmu działania. Zapoznaj się również z [EMA – GLP-1 medicines](https://www.ema.europa.eu/en/human-regulatory-overview/glp-1-medicines), aby rozpoznać, że informacje o klasie leków nie są identyczne z informacją o pojedynczym produkcie. Źródła anglojęzyczne, publicznie dostępne u regulatora. Nie pobierano kopii dokumentów ani nagrań. Wolnej licencji na redystrybucję konkretnych grafik nie potwierdzono.

W fikcyjnej karcie zapisano, że obydwa leki wpływają na glikemię i dlatego można stosować jeden zamiast drugiego. Celem zadania jest wskazanie błędu rozumowania: wspólny obszar działania nie zapewnia zamienności. Działanie na określony parametr może wynikać z różnych mechanizmów, a wskazania, miejsce w postępowaniu i ryzyko są zależne od konkretnej sytuacji. Nie jest zadaniem uczestnika kursu odstawienie lub zastąpienie leku.

## 9. Pracownia B: informacja o leczeniu zastępczym w chorobie nadnerczy

[EMA – Plenadren](https://www.ema.europa.eu/en/medicines/human/EPAR/plenadren) opisuje hydrokortyzon jako substancję stosowaną w leczeniu zastępczym niewydolności nadnerczy w ramach wskazań tego produktu. W odczycie źródła rozróżnij substancję czynną od określonej postaci produktu. Nie przypisuj wszystkim preparatom hydrokortyzonu automatycznie tych samych właściwości uwalniania lub zasad stosowania. Informacja o leczeniu zastępczym nie oznacza, że każdy przypadek osłabienia jest spowodowany niedoborem kortyzolu.

W przygotowanej historii osoba z rozpoznaną niewydolnością nadnerczy przedstawia dokumentację, która zawiera nazwę preparatu, ale nie zawiera aktualnego potwierdzonego planu postępowania w razie pogorszenia. Kursant zapisuje, co wiadomo i co wymaga wyjaśnienia. Nie tworzy własnego planu awaryjnego ani nie proponuje dawki. Jeżeli w fikcyjnym scenariuszu pojawia się nagłe istotne pogorszenie stanu, pierwszeństwo ma przekazanie informacji według pilności i uruchomienie lokalnej pomocy, nie czytanie charakterystyki w celu samodzielnego doboru leczenia. W Polsce w sytuacji bezpośredniego zagrożenia życia lub zdrowia należy wezwać pomoc 112 lub 999; zob. rozdział [7.11](7_11_bezpieczenstwo_dokumentacja_i_przekazanie_pacjenta.md).

| Pole fikcyjnej notatki | Przykład bezpiecznego zapisu |
|---|---|
| Potwierdzony fakt | W dokumentacji wymieniono rozpoznaną niewydolność nadnerczy |
| Relacja | Osoba podaje, że stosuje preparat hydrokortyzonu |
| Niewiadoma | Nie potwierdzono tożsamości postaci ani aktualnego planu |
| Następny krok | Zgłoszenie właściwemu zespołowi i potwierdzenie obowiązującego planu |
| Zagrożenie | Jeżeli stan jest nagły, pomoc ma pierwszeństwo przed uzupełnianiem kart |

## 10. Sześć przypadków praktycznych i obliczenia kontrolne

1. **Dwa leki wpływające na glikemię opisano jako zamienne.** Wskaż różnicę między grupą, substancją i aktualnym planem. Nie proponuj zamiany.
2. **Nazwę substancji zapisano prawidłowo, ale nie ustalono postaci.** Oznacz niewiadomą; sprawdź tożsamość z właściwego źródła, zanim przytoczysz informacje o produkcie.
3. **W wypisie jest dawny plan z innej daty.** Nie uznawaj go za aktualny wyłącznie dlatego, że znajduje się w najnowszym pliku. Zapisz datę samego uzgodnienia.
4. **Osoba zgłasza niepokojący nowy objaw po zmianie leczenia.** Zabezpiecz dostęp do właściwej oceny zgodnie z pilnością; zgłoszenie podejrzewanej reakcji nie rozstrzyga związku przyczynowego.
5. **W opisie edukacyjnym zamieszczono rozpoznaną nazwę grupy bez wskazania produktu.** Dopisz granicę wniosku, nie przenoś szczegółowej charakterystyki jednego produktu na całą grupę.
6. **Pacjent nie rozumie, komu zgłosić rozbieżność.** Sprawdź zrozumienie uzgodnionego sposobu kontaktu, nie zastępując odpowiedzialnego zespołu.

W fikcyjnym audycie przygotowano osiem kart. W sześciu potwierdzono nazwę i postać produktu, w pięciu źródło dokumentu, a w trzech aktualny plan. Wartości wynoszą odpowiednio 75%, 62,5% i 37,5% wszystkich kart. Z podanych liczebności nie można ustalić, ile kart spełnia wszystkie trzy warunki jednocześnie. Wymaga to porównania identyfikatorów wierszy. Uczestnik, który raportuje 37,5% pełnych kart, powinien doprecyzować, że zna tylko liczbę kart z potwierdzonym planem, a nie wspólny przekrój warunków. Żaden wynik nie jest progiem klinicznym.

### Stacja dokumentacji: ślad wersji i różnica między wskazaniem a celem opieki

Prowadzący przygotowuje trzy fikcyjne wycinki dokumentów oznaczone datami. W pierwszym widnieje nazwa handlowa produktu, w drugim nazwa substancji czynnej i informacja o postaci, a w trzecim zapisana jest ogólna intencja leczenia. Trzeci dokument nie zawiera potwierdzonego zlecenia stosowania konkretnego preparatu. Zadaniem kursanta jest połączenie wyłącznie tych pól, których zgodność można ustalić ze źródeł. Jeżeli nazwy pozostają niejednoznaczne, przed przyporządkowaniem produktu potrzebne jest wyjaśnienie. W ćwiczeniu nie wystawia się recept, nie podejmuje decyzji o podaniu ani nie zamienia leków na podstawie przybliżonej nazwy.

Porównaj także dwie fikcyjne daty: dokument udostępniono w systemie drugiego grudnia, a osoba odczytała go dziesiątego grudnia. Między datami jest osiem dni. Nie wiadomo jednak, kiedy treść opracowano lub zatwierdzono, jeśli nie ma osobnej informacji. Data dostępu nie dowodzi aktualizacji produktu ani aktualności indywidualnego planu. W karcie zapisz każde pole oddzielnie. W drugim kroku oznacz miejsce, z którego można uzyskać potwierdzenie, oraz pytanie skierowane do właściwego członka zespołu.

Uczestnik otrzymuje następnie informację, że jedno z wcześniejszych pól zostało poprawione przez odpowiedzialną osobę. Powinien zachować zapis poprzedniej wartości z oznaczeniem wersji i przekazać korektę właściwym odbiorcom zgodnie z procedurą. Nie dopisuje potwierdzenia odbioru z góry. Obserwator ocenia poprawność rozróżnienia wersji, treści i odpowiedzialności. Nie ocenia umiejętności ordynowania leków. Jeżeli stwierdza rozbieżność mającą możliwe znaczenie dla bezpieczeństwa, właściwym wynikiem stacji jest prawidłowe zgłoszenie problemu, nie samodzielna decyzja terapeutyczna. Ćwiczenie można zrealizować także w formie tekstowej, bez dostępu do serwisu z charakterystykami: prowadzący udostępnia wcześniej sprawdzone fikcyjne karty, wyraźnie oznaczone jako niebędące dokumentacją produktu.

[Bank pytań GIFT](question-bank/8_2.gift) zawiera nowe scenariusze odczytu mechanizmu i identyfikacji luki. Proponowany H5P to zestaw pojedynczego wyboru z fikcyjnymi wycinkami kart. Rzeczywisty pakiet pozostaje do przygotowania i sprawdzenia; import Moodle nie został wykonany. Materiał wymaga niezależnej recenzji klinicznej.

## Piśmiennictwo (Vancouver)

1. Urząd Rejestracji Produktów Leczniczych, Wyrobów Medycznych i Produktów Biobójczych. Rejestr produktów leczniczych [Internet; cyt. 4 gru 2026]. [Informacja URPL i dostęp do rejestru](https://www.gov.pl/web/urpl/rejestr-produktow-leczniczych3).
2. European Medicines Agency. QRD product-information annotated template, version 10.4 [Internet; cyt. 4 gru 2026]. [Wzorzec ChPL dla produktów leczniczych stosowanych u ludzi, sekcje 1–4](https://www.ema.europa.eu/en/documents/template-form/qrd-product-information-annotated-template-english-version-104_en.pdf). Źródło struktury dokumentu, nie rekomendacja terapeutyczna.
3. National Institute for Health and Care Excellence. Medicines optimisation. NG5. Zalecenie 1.4.3 [Internet; cyt. 4 gru 2026]. [Tekst wytycznych](https://www.nice.org.uk/guidance/ng5/resources/medicines-optimisation-the-safe-and-effective-use-of-medicines-to-enable-the-best-possible-outcomes-51041805253). Źródło brytyjskie; zakres przeglądu lekowego, bez przenoszenia procedur organizacyjnych.
4. Urząd Rejestracji Produktów Leczniczych, Wyrobów Medycznych i Produktów Biobójczych. [Jak zgłosić działanie niepożądane](https://www.gov.pl/web/urpl/jak-zglosic-dzialanie-niepozadane2) [Internet; cyt. 4 gru 2026]. Polska instrukcja zgłaszania; materiał nie jest poradą kliniczną.
5. Urząd Rejestracji Produktów Leczniczych, Wyrobów Medycznych i Produktów Biobójczych. [Minimum informacji](https://www.gov.pl/web/urpl/minimum-informacji3) [Internet; cyt. 4 gru 2026]. Rozróżnienie danych minimalnych i dodatkowych oraz roli zgłaszającego.
6. Podmiot odpowiedzialny produktu Euthyrox N. [Charakterystyka produktu leczniczego: sekcja 5.1](https://rejestry.ezdrowie.gov.pl/api/rpl/medicinal-products/12233/characteristic#page=8). Rejestr Produktów Leczniczych w Polsce [Internet; cyt. 4 gru 2026].
7. Podmiot odpowiedzialny produktu Thyrozol. [Charakterystyka produktu leczniczego: sekcja 5.1](https://rejestry.ezdrowie.gov.pl/api/rpl/medicinal-products/21423/characteristic#page=9). Rejestr Produktów Leczniczych w Polsce [Internet; cyt. 4 gru 2026].
8. National Institute for Health and Care Excellence. [Thyroid disease: assessment and management. NG145, zalecenia 1.3 i 1.6](https://www.nice.org.uk/guidance/ng145/chapter/Recommendations) [Internet; cyt. 4 gru 2026]. Wielka Brytania; źródło układu porównania, nie polskiego postępowania.
9. EMA. [Lantus, EPAR](https://www.ema.europa.eu/en/medicines/human/EPAR/lantus). Dostęp 26.12.2026.
10. EMA. [Ozempic, EPAR](https://www.ema.europa.eu/en/medicines/human/EPAR/ozempic); [GLP-1 medicines](https://www.ema.europa.eu/en/human-regulatory-overview/glp-1-medicines). Dostęp 26.12.2026.
11. EMA. [Plenadren, EPAR](https://www.ema.europa.eu/en/medicines/human/EPAR/plenadren). Dostęp 26.12.2026.
