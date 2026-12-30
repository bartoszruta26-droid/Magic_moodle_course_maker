# 12.1. Tomografia komputerowa — pracownia zakresu opisu

> Uzupełnienie praktyczne [rozdziału teoretycznego w wersji odniesienia](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/8922d760cb102ec0a898b3bdb3927dc86c7b8d16/courses/08-badanie-kardiologiczne/modul-12/12-01/rozdzial.md). Nie zastępuje opracowania głównego. Materiał do recenzji radiologicznej i kardiologicznej; przykłady fikcyjne. Nie wykonujemy badań TK, nie kwalifikujemy do kontrastu i nie dobieramy leczenia.

## 1. Cztery pola bezpiecznego odczytu dokumentu

Konsensus CAD-RADS 2.0 [1] opisuje system raportowania angiografii wieńcowej TK, uwzględniający między innymi cechy zwężeń, obciążenie blaszką oraz dodatkowe oznaczenia. Kategoria ma służyć komunikacji wyników, w powiązaniu z pełnym wnioskiem raportu. Z kolei CAC-DRS [2] dotyczy raportowania zwapnień w TK bez kontrastu. Nie należy traktować obu systemów jako wymiennych. Wykorzystanie jednej liczby bez identyfikacji zastosowanej metody grozi nieporozumieniem. W kursie nie wyznaczamy kategorii, nie stosujemy progów i nie interpretujemy obrazów pacjentów.

| Pole | Co zaznaczyć w modelowej metryce | Czego nie dopisywać |
|---|---|---|
| Metoda | Nazwa badania podana przez autora opisu | Nieznany protokół |
| Zakres | Ocenione struktury i ograniczenia | Wynik fragmentu nieocenionego |
| Miara | Nazwa i jednostka przedstawionej właściwości | Automatyczny przelicznik pomiędzy różnymi miarami |
| Status | Potwierdzony zapis, brak danych lub nieustalony zakres | Samodzielna kwalifikacja medyczna |

```mermaid
flowchart TD
 A[Źródło opisu] --> B[Metoda i zakres]
 B --> C[Miara i jednostka]
 C --> D[Status informacji]
 D --> E[Metryka ograniczeń]
```

## 2. Stacja A. Porównywanie sformułowań

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| TK1 | Punktację zwapnień zapisano ze znakiem procenta jako zwężenie. | Zachowaj pierwotną nazwę i jednostkę. |
| TK2 | Fragment nieocenialny nazwano prawidłowym. | Zapisz brak wiarygodnego wyniku w tym zakresie. |
| TK3 | Ustrukturyzowany raport potraktowano jako kompletną kwalifikację do leczenia. | Nie zastępuje decyzji właściwego zespołu. |
| TK4 | Stary raport przedstawiono jako nową obserwację. | Oznacz datę badania i źródło dokumentu. |
| TK5 | Z samej nazwy badania wyprowadzono pewność o jego pełnym zakresie. | Sprawdź opis rzeczywiście ocenionych obszarów. |
| TK6 | W sytuacji nagłego zagrożenia oczekuje się na wyjaśnienie dokumentacji. | Natychmiast wezwać 112/999. |

## 3. Stacja B. Mianowniki i brakujące dane

W rejestrze 18 fikcyjnych opisów 14 zawiera nazwę metody, 12 pełną nazwę miary, dziewięć oba elementy. Oba: 50%; tylko metoda: pięć; tylko miara: trzy; żadne: jedna. Wskaźniki odnoszą się do obecności pól, nie do jakości obrazowania lub stanu tętnic. W parach opracuj metrykę brakujących informacji i wyjaśnienie w prostym języku. Nie pytamy uczestników o ich wyniki medyczne.

## 4. Stacja C. Interaktywna infografika i samoocena

[H5P: cztery pola opisu tomografii](tomografia.h5p) — cztery aktywne punkty, suwak etapów, autorski GIF 4 klatki/3,2 s bez zapętlenia, trzy pytania decyzyjne z objaśnieniami. Alternatywa tekstowa: metoda, zakres, miara, status oraz karty TK1–TK6. Po dwa punkty za poprawną identyfikację metody, zakresu, miary, statusu i prywatności. Pakiet content-only wymaga sprawdzenia bibliotek, importu, renderowania oraz dostępności w Moodle. 

## 5. Stacja D. Opis anatomii nie jest opisem każdej właściwości

Konsensus SCCT i NASCI [3] dotyczący obrazowania blaszek miażdżycowych w tomografii wieńcowej wskazuje na potrzebę odrębnego komunikowania informacji o zwężeniach, obecności i rozległości blaszek oraz innych cechach obrazowania. W opracowaniu aktualizacji CAD-RADS [4] podkreślono również wartość ujednolicenia słownika oraz informacji dodatkowych dotyczących m.in. stentów, pomostów, obciążenia blaszką i oceny niedokrwienia, jeśli przeprowadzono odpowiednią część badania. Nie wynika z tego, że wszystkie te informacje znajdują się w każdym raporcie. Wartość pojedynczej właściwości nie zastępuje wartości pozostałych.

| Pole opisu | Pytanie do tekstu raportu | Niedopuszczalny skrót |
|---|---|---|
| Anatomia | Co opisano i w jakim zakresie? | Rozpoznanie na podstawie tytułu badania |
| Blaszka | Jaką właściwość nazwał autor opisu? | Utożsamianie wszystkich cech blaszki ze zwężeniem |
| Ocena funkcjonalna | Czy dokument zawiera informację, że ją wykonano? | Domyślanie się jej wyniku |
| Informacja dodatkowa | Czy opis wspomina stent lub pomost? | Uznanie braku wzmianki za potwierdzenie ich braku |

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| TK7 | Opis zwężenia uznano za kompletną miarę obciążenia blaszką. | Zachowaj odrębne właściwości. |
| TK8 | Raport bez wzmianki o ocenie niedokrwienia zapisano jako wykluczający niedokrwienie. | Nieprzedstawiony wynik nie jest wynikiem ujemnym. |
| TK9 | Stary wpis o stencie automatycznie przypisano bieżącemu opisowi. | Zachowaj źródło i datę informacji. |
| TK10 | Wspólny słownik obu dokumentów uznano za dowód identyczności protokołów. | Sprawdź metodę, zakres i czas. |
| TK11 | Przegląd terminologii przedstawiono jako nową obserwację pacjenta. | Rozdziel opracowanie źródłowe od danych osoby. |
| TK12 | Uczestnika poproszono o wybór leczenia na podstawie jednej kategorii. | Zadanie ogranicza się do kontroli zakresu opisu. |

**Warsztat:** przygotuj cztery fikcyjne wiersze z różnymi nazwami właściwości. Dla każdej zapisz źródło, informację dostępną oraz niewiadomą. Przećwicz krótkie przekazanie tej informacji właściwemu specjaliście bez własnego wniosku diagnostycznego. Nie odtwarzaj tabel kategorii, nie stosuj progów, nie kwalifikuj do badań ani leczenia. H5P pozostaje powiązany.


## 6. Stacja E. Zgodność oceniających a poprawność rozpoznania

W badaniu dotyczącym wcześniejszej wersji systemu CAD-RADS [5] ośmiu oceniających (czterech na początku kariery i czterech doświadczonych) niezależnie analizowało 50 badań angiografii wieńcowej TK. Dla kategorii oceny odnotowano ICC 0,958 (95% CI 0,938–0,974). Dla części oznaczeń dodatkowych zastosowano współczynnik kappa, a wyniki nie były jednakowe. Jakość obrazu wiązała się z różnicami w zgodności oceniających. Wyniki odnoszą się do konkretnego projektu i wersji leksykonu poprzedzającej CAD-RADS 2.0; nie potwierdzają identycznej rzetelności każdego rodzaju raportu. W badaniu analizowano powtarzalność, nie zdolność słuchacza do rozpoznania choroby.

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| TK13 | 50 badań i ośmiu oceniających opisano jako 400 pacjentów. | Rozróżnij badania, oceniających i odczyty. |
| TK14 | ICC 0,958 przedstawiono jako 95,8% trafnych rozpoznań. | Rozdziel miarę rzetelności i trafność. |
| TK15 | Każdy element raportu ma mieć identyczną zgodność. | Wskaźniki odnoszą się do określonych elementów. |
| TK16 | Dane sprzed aktualizacji uznano za bezpośrednią walidację wersji 2.0. | Zachowaj wersję narzędzia. |
| TK17 | Brak danych o jakości obrazu nazwano dowodem jej wysokiej wartości. | Zachowaj status niewiadomy. |
| TK18 | Przedział ufności zastosowano do rozpoznania konkretnej osoby. | Dotyczy oszacowania statystycznego. |

**Ćwiczenie:** w modelowych 20 parach opisów 16 zawiera tę samą kategorię słowną. Zgodność surowa wynosi 80%, lecz bez danych o rozkładach i przyjętej metodzie nie jest to współczynnik kappa ani dokładność kliniczna. Opisz różne źródła i ograniczenia bez interpretowania obrazów czy kwalifikowania do terapii. H5P pozostaje powiązany.


## 7. Stacja F. Zgodność między oceniającymi i powtarzalność tej samej osoby

Rovetto i wsp. [6] przeanalizowali retrospektywnie badania TK wieńcowej 61 osób z wybranymi kategoriami CAD-RADS 2.0. Pięciu radiologów niezależnie porównywało trzy sposoby określania zwężenia. Współczynniki alfa Krippendorffa w ocenie między osobami wynosiły odpowiednio 0,42 dla oceny wizualnej, 0,46 dla średnicy i 0,41 dla pola powierzchni. W powtórnej ocenie jednego specjalisty raportowano odpowiednio 0,67, 0,57 i 0,53. Różnice pomiędzy metodami w ocenie między osobami nie były istotne statystycznie. Wynik nie dowodzi równoważności metod i nie jest bezpośrednio porównywalny z wcześniejszymi wynikami ICC dla kategorii raportu [5].

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| TK19 | Pięciu radiologów opisano jako pięć niezależnych kohort. | Zachowaj rozróżnienie osób ocenianych i oceniających. |
| TK20 | Wszystkim radiologom przypisano powtórne odczyty. | Ocena wewnątrz jednego oceniającego dotyczyła jednego specjalisty. |
| TK21 | Alfa 0,42 zapisana jako 42% poprawnych rozpoznań. | Rozdziel miarę zgodności i trafność. |
| TK22 | Brak istotnej różnicy uznano za dowód tożsamości metod. | Nie wykazano tym samym równoważności. |
| TK23 | Pole i średnicę uznano za tę samą właściwość. | Zachowaj definicję i metodę. |
| TK24 | Wynik wybranej kohorty przypisano wszystkim badaniom TK. | Zachowaj kryteria doboru. |

**Ćwiczenie:** różnica 0,67−0,42 wynosi 0,25 jednostki współczynnika, nie jest to poprawa rozpoznawania o 25 punktów procentowych. Porównaj znaczenie obu oszacowań, opisując ich źródło i zakres. Nie wyznaczamy zwężeń i nie oceniamy rzeczywistych badań. H5P pozostaje powiązany.

## 8. Stacja G. Odczyt wykresu zgodności bez wniosku o trafności

![Zgodność między i wewnątrz oceniających dla trzech metod](zgodnosc_ocen.svg)

*Diagram autorski, dane liczbowe z abstraktu [6]; nie reprodukuje ryciny publikacji.* Alternatywa tekstowa: ocena wizualna 0,42 między oceniającymi i 0,67 w powtórnej ocenie jednego specjalisty; średnica 0,46 i 0,57; pole 0,41 i 0,53. Porównania odnoszą się do różnych projektów oceny. Nie są to odsetki prawidłowych rozpoznań. Oś wykresu przedstawia dodatnie wartości w zakresie 0–1, choć współczynnik alfa może przyjmować również wartości ujemne.

| Karta | Pytanie do diagramu | Rozwiązanie |
|---|---|---|
| TK25 | Jaka jest różnica liczb dla metody średnicy? | 0,57 − 0,46 = 0,11 jednostki współczynnika. |
| TK26 | Czy powtórna ocena obejmuje pięciu specjalistów? | Nie, w projekcie obejmowała jednego. |
| TK27 | Czy wyższy słupek oznacza trafniejszą diagnozę? | Nie, to miara zgodności. |
| TK28 | Czy sama wysokość słupków rozstrzyga istotność? | Nie, wymagana właściwa analiza niepewności. |
| TK29 | Czy różnica dla średnicy oznacza zmianę zwężenia? | Nie, dotyczy wskaźnika zgodności. |
| TK30 | Czy wykres pokazuje dane indywidualnego pacjenta? | Nie, to zbiorcze oszacowania badawcze. |

**Warsztat:** przygotuj tekstowy opis diagramu, tak aby osoba bez dostępu do grafiki mogła odtworzyć wszystkie sześć wartości i ich zakres. Nie przeliczaj współczynnika na odsetek diagnoz, nie interpretuj obrazów klinicznych. H5P pozostaje powiązany.

## 9. Stacja H. Zgodność kategorii głównej i oznaczeń dodatkowych

W badaniu prospektywnym opublikowanym w *Polish Journal of Radiology* [7] porównano opisy dwóch oceniających u 96 osób z chorobą wieńcową. Dla wcześniejszej wersji CAD-RADS uzyskano zgodność surową 88,5% i kappa 0,862. Poszczególne oznaczenia dodatkowe cechowała różna zgodność: dla N (niediagnostyczne) kappa wyniosła 0,79, a dla ówczesnego V 0,59. Oznaczenia i oszacowania dotyczą wersji z okresu badania, nie należy przenosić ich znaczenia na aktualny leksykon bez weryfikacji. Wysoka łączna zgodność nie gwarantuje zgodności każdego pola i nie oznacza poprawności rozpoznania.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| TK31 | Kappa 0,862 jest identyczna ze zgodnością 88,5%. | To odrębne miary. |
| TK32 | Każdy element opisu ma kappa 0,862. | Poszczególne elementy oceniano osobno. |
| TK33 | Starsze oznaczenie V wpisano do nowej wersji bez sprawdzenia. | Zachowaj wersję słownika. |
| TK34 | N uznano za nieobecność zmian. | Niediagnostyczność nie oznacza ujemnego wyniku. |
| TK35 | Dwie oceny nazwano dwoma niezależnymi badaniami obrazowymi. | Rozróżnij badanie i odczyt. |
| TK36 | 96 osób ze specjalnie dobranej grupy reprezentuje wszystkich. | Ogranicz uogólnienie zgodnie z doborem. |

**Ćwiczenie:** w 20 fikcyjnych parach dokumentów 17 ma zgodną etykietę główną, 14 zgodną etykietę dodatkową, 12 obie. Oba: 60%; tylko główna: pięć; tylko dodatkowa: dwie; żadne: jedna. Są to miary dokumentacyjne, nie rozpoznania. Nie interpretujemy obrazów ani nie wyznaczamy zwężeń. H5P pozostaje powiązany.

## 10. Stacja I. Powtarzalność automatycznego tekstu a kompletność raportu

Lorusso i wsp. [8] retrospektywnie analizowali 196 zanonimizowanych raportów CCTA i porównali tekstowe wyniki czterech modeli językowych z oceną specjalisty. W podbadaniu powtarzalności wielokrotnie przetwarzano sześć wybranych raportów; autorzy stwierdzili zgodność wewnątrz modelu równą kappa 1. Jednocześnie modele nie przypisywały poprawnie oznaczeń dodatkowych, a zgodność z oceną specjalisty nie była doskonała. Powtarzalność tego samego wyniku nie dowodzi jego kompletności ani poprawności. Jest to badanie generowania wniosków z istniejących opisów, nie potwierdzenie samodzielnej interpretacji obrazu przez model. Nie automatyzujemy rozpoznań, nie przesyłamy danych medycznych i nie generujemy zaleceń klinicznych.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| TK37 | Kappa 1 w powtarzanych tekstach oznacza pełną trafność rozpoznania. | Dotyczy zgodności wewnątrz modelu. |
| TK38 | Sześć raportów powtarzanych wielokrotnie nazwano nowymi osobami. | Rozdziel raporty i wykonania. |
| TK39 | Zgodna etykieta główna gwarantuje prawidłowe oznaczenia dodatkowe. | Sprawdź odrębne pola. |
| TK40 | Krótszy czas generowania uznano za dowód bezpieczeństwa. | Wydajność nie zastępuje walidacji. |
| TK41 | Tekst modelu ma zastąpić ocenę specjalisty. | Nie jest uprawnionym rozpoznaniem. |
| TK42 | Dane nieznane zastąpiono domysłem modelu. | Zachowaj status niewiadomy. |

**Ćwiczenie:** w fikcyjnych 12 dokumentach 10 ma zgodną etykietę organizacyjną, osiem wszystkie wymagane metadane, siedem oba. Oba: 58,3%; tylko etykieta: trzy; tylko metadane: jedna; żadne: jedna. Oceniana jest kompletność abstrakcyjnych kart, nie trafność medyczna. H5P pozostaje powiązany.

## Pracownia rekonstrukcji obrazu i porównania ocen

W badaniu włoskim [9] obejmującym 160 pacjentów zestawiono obrazy CCTA rekonstruowane dwiema metodami i oceny dwóch czytelników przy użyciu terminologii CAD-RADS. Raportowano bardzo wysoką zgodność kategorii oraz różnice wskaźników jakości obrazu na korzyść jednej z metod rekonstrukcji. Badanie porównawcze w określonym środowisku nie dowodzi jednak zamienności wszystkich urządzeń i oprogramowania ani samodzielnej trafności klinicznej każdej etykiety. Odróżniamy jakość obrazu, zgodność oceniających i niezależną walidację rozpoznania. Nie interpretujemy obrazów pacjentów ani nie dobieramy parametrów badań.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| TK43 | Dwie rekonstrukcje nazwano dwiema odrębnymi grupami. | Sprawdź sposób parowania danych. |
| TK44 | Wysoki stosunek sygnału do szumu uznano za potwierdzenie rozpoznania. | Oddziel jakość techniczną od trafności. |
| TK45 | Zgodność kategorii utożsamiono z zgodnością wszystkich szczegółów. | Zachowaj zakres analizy. |
| TK46 | Wersję algorytmu pominięto przy porównaniu. | Ustal metrykę metody. |
| TK47 | Grupowy wynik z jednego ośrodka przypisano każdemu urządzeniu. | Ogranicz uogólnienie. |
| TK48 | Brak obrazu uznano za prawidłowy obraz. | Oznacz brak danych. |

**Ćwiczenie:** w 12 fikcyjnych parach dokumentów osiem ma zgodną etykietę organizacyjną, a 10 porównywalną metrykę, siedem oba. Oba: 58,3%; tylko etykieta: jedna; tylko metryka: trzy; żadne: jedna. Dane uczą rozróżniania kompletności i zgodności. H5P pozostaje powiązany.

## Pracownia wyłączeń z analizy i zakresu wyniku

Badanie porównania CCTA i inwazyjnej koronarografii [10] obejmowało 214 osób. Autorzy odnotowali wyłączenie 32 pacjentów oraz 128 naczyń ze względu na artefakty obrazowania, pozostawiając 586 ocenianych naczyń. Wyłączenie materiału z analizy jest ważnym elementem interpretacji wyniku. Nie wolno przenosić miar diagnostycznych dotyczących ocenianego zbioru bezpośrednio na obrazy nieocenialne ani zastępować braków wynikiem ujemnym. Dane dotyczące naczyń i osób mają odmienne mianowniki; zachowujemy je w metryce.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| TK49 | 586 naczyń nazwano 586 osobami. | Zachowaj jednostkę analizy. |
| TK50 | Materiał nieocenialny przepisano jako prawidłowy. | Zapisz odrębny status. |
| TK51 | Wynik w ocenianym zbiorze przypisano wyłączonym przypadkom. | Uwzględnij zakres i dobór. |
| TK52 | W dwóch raportach brak metryki metody. | Nie orzekaj o zamienności. |
| TK53 | Rozbieżność nazwana błędem bez weryfikacji. | Zachowaj oba źródła i ograniczenie. |
| TK54 | Fikcyjna karta ma rozstrzygać o procedurze leczniczej. | Nie; analizujemy dokumentację. |

**Ćwiczenie:** w modelowych 30 obiektach 24 są ocenialne według umownego kryterium, sześć nie. Wśród 24 wynik porównania jest zgodny dla 21. Zgodność ocenialnych wynosi 87,5%, kompletność oceny 80%. Nie wyciągaj wniosków klinicznych. H5P pozostaje powiązany.

## Pracownia jakości obrazu na poziomie segmentu i osoby

Tetteroo i wsp. [11] retrospektywnie porównali dwie rekonstrukcje CCTA u 150 osób, obejmując analizą 1970 segmentów. Obserwatorzy oceniali subiektywną jakość i interpretowalność na różnych poziomach agregacji. Zgodność oceniających dla rekonstrukcji standardowej i kompensującej ruch wynosiła odpowiednio 0,80 i 0,77 (ważona kappa). Poprawa jakości była zależna od poziomu analizy i grupy. Ocena interpretowalności nie jest niezależnym potwierdzeniem rozpoznania ani bezpośrednią miarą klinicznego wyniku leczenia.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| TK55 | 1970 segmentów przedstawiono jako 1970 pacjentów. | Zachowaj poziom agregacji. |
| TK56 | Kappa 0,80 została opisana jako trafność 80%. | To miara zgodności. |
| TK57 | Zwiększoną interpretowalność utożsamiono z niezależnym potwierdzeniem diagnozy. | Rozdziel właściwości wyników. |
| TK58 | Ocenę segmentów przeniesiono na każdego pacjenta. | Uwzględnij powiązanie obserwacji w obrębie osoby. |
| TK59 | Brak oceny jednego segmentu zastąpił wynik ujemny. | Oznacz brak. |
| TK60 | Modelowy opis ma rozstrzygać o zmianie leczenia. | Nie; ćwiczenie dokumentacyjne. |

**Ćwiczenie:** dwa fikcyjne obiekty mają po trzy elementy. W pierwszym oceniono trzy, w drugim dwa. Kompletność na poziomie elementów to 5/6, a udział obiektów ocenionych w całości to 1/2. Nie są to dane medyczne. H5P pozostaje powiązany.

## Pracownia porównań rozdzielczości i podzbiorów odniesienia

Badanie porównawcze dwóch typów detektorów TK [12] zawierało odrębną analizę odniesienia opartą na ilościowej angiografii. W tym podzbiorze było 12 osób i 56 zmian. Autorzy podali różnicę średnią i granice zgodności dla procentowego zwężenia: odpowiednio 7,3 punktu procentowego oraz od −10,7 do 25,2 dla obrazowania o bardzo wysokiej rozdzielczości i 17,4 oraz od −6,9 do 41,7 dla drugiej metody. Różnica średnia nie opisuje rozrzutu wszystkich obserwacji, a granice zgodności nie są przedziałem ufności średniej. Nie przenosimy danych podzbioru na wszystkie badania ani na decyzję dotyczącą indywidualnej osoby.

| Karta | Materiał wyłącznie modelowy | Odpowiedź wzorcowa |
|---|---|---|
| TK61 | 56 zmian opisano jako 56 osób. | Skoryguj mianownik, zachowaj oba poziomy. |
| TK62 | Porównanie całej grupy utożsamiono z analizą podzbioru. | Wskaż kryteria i źródło odniesienia. |
| TK63 | Różnica średnia została nazwana maksymalnym odchyleniem. | Rozdziel średnią od zmienności. |
| TK64 | Granice zgodności przedstawiono jako przedział ufności. | Przywróć nazwę miary. |
| TK65 | Zmianę kategorii raportu utożsamiono z poprawą zdrowia. | Rozróżnij klasyfikację i wynik kliniczny. |
| TK66 | W opisie brakuje wersji rekonstrukcji. | Nie zakładaj identyczności metod; poproś o uzupełnienie metryki. |

**Warsztat rachunkowy:** w fikcyjnej ocenie pięciu par zapisów odchylenia w umownych jednostkach wynoszą −4, −2, 0, 2 i 4. Średnia różnica wynosi zero, lecz cztery pary nie są identyczne. Student podaje oddzielnie średnią, zakres od −4 do 4, liczebność oraz nazwę jednostki. Jest to demonstracja statystyczna, bez interpretacji medycznej.

**Zadanie końcowe:** przygotuj krótką notę do recenzenta, która rozdziela populację badaną, podzbiór odniesienia, rodzaj obrazu i miarę niepewności. Kryterium zaliczenia stanowi zachowanie czterech rozróżnień bez zgadywania brakujących danych. Drugi student weryfikuje zapis z abstraktem; rozbieżności pozostają jawne. H5P pozostaje powiązany.

## Źródła

1. SCCT, ACC, ACR, NASCI. CAD-RADS 2.0, konsensus 2022. [PMID 36436841](https://pubmed.ncbi.nlm.nih.gov/36436841/), EN, odczyt 30.12.2026.
2. SCCT. CAC-DRS: Coronary Artery Calcium Data and Reporting System. [PMID 29793848](https://pubmed.ncbi.nlm.nih.gov/29793848/), EN, odczyt 30.12.2026.

3. SCCT/NASCI. Expert Consensus Document on Coronary CT Imaging of Atherosclerotic Plaque. [PMID 33303383](https://pubmed.ncbi.nlm.nih.gov/33303383/), EN, abstrakt odczytano 30.12.2026.
4. Canan A, Kay FU. Coronary Artery Disease Reporting and Data System Update. Radiol Clin North Am. 2025;63(4):669–680. [PMID 40409942](https://pubmed.ncbi.nlm.nih.gov/40409942/), doi:10.1016/j.rcl.2024.12.005. EN, abstrakt odczytano 30.12.2026.

5. Coronary artery disease reporting and data system (CAD-RADS): Inter-observer agreement for assessment categories and modifiers. [PMID 29217341](https://pubmed.ncbi.nlm.nih.gov/29217341/), EN, abstrakt odczytano 30.12.2026. Odsyłacz do badania wcześniejszej wersji systemu.

6. Rovetto C, Niemann T, Almeida G i wsp. Assessment of inter- and intrareader agreement among different stenosis quantification methods in coronary CT angiography. Eur J Radiol. 2025;186:112059. [PMID 40127592](https://pubmed.ncbi.nlm.nih.gov/40127592/), DOI 10.1016/j.ejrad.2025.112059. EN, abstrakt odczytano 30.12.2026.

7. Abdel Razek AAK, Elrakhawy MM, Yossof MM, Nageb HM. Inter-observer agreement of the Coronary Artery Disease Reporting and Data System (CAD-RADS) in patients with stable chest pain. Pol J Radiol. 2018;83:e151–e159. [PMID 30038693](https://pubmed.ncbi.nlm.nih.gov/30038693/), DOI 10.5114/pjr.2018.75641. EN, abstrakt odczytano 30.12.2026; badanie wcześniejszej wersji systemu.

8. Lorusso G, Ruscino G, Spitaleri A i wsp. Comparative evaluation of large language models for generating CAD-RADS 2.0-compliant diagnostic conclusions in cardiac CT reports. Insights Imaging. 2026;17:112. [PMID 42018072](https://pubmed.ncbi.nlm.nih.gov/42018072/), [pełny tekst](https://link.springer.com/article/10.1186/s13244-026-02285-6), DOI 10.1186/s13244-026-02285-6. EN, abstrakt i opis powtarzalności odczytano 30.12.2026. CC BY 4.0; odsyłacz, nie reprodukcja rycin.

9. Inter-observer agreement and image quality of model-based algorithm applied to the Coronary Artery Disease-Reporting and Data System score. [PMID 36399289](https://pubmed.ncbi.nlm.nih.gov/36399289/). EN, abstrakt odczytano 30.12.2026. Parafraza autorska; ćwiczenie syntetyczne. Recenzja kliniczna otwarta.

10. Comparison of coronary CT angiography and invasive coronary angiography results. [PMID 38965116](https://pubmed.ncbi.nlm.nih.gov/38965116/), EN, abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny.

11. Tetteroo PM, van der Werf NR, Bax I i wsp. Motion compensated reconstruction improves image quality and interpretability of dual-layer coronary CT angiography. Eur Radiol. 2026;36(3):1977–1988. [PMID 40900266](https://pubmed.ncbi.nlm.nih.gov/40900266/), DOI 10.1007/s00330-025-11946-x. EN, abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny.

12. Intraindividual Comparison of Ultrahigh-Spatial-Resolution Photon-Counting Detector CT and Energy-Integrating Detector CT for Coronary Stenosis Measurement. [PMID 39328060](https://pubmed.ncbi.nlm.nih.gov/39328060/), EN, abstrakt odczytano 30.12.2026. Parafraza autorska; scenariusz syntetyczny.

Cel 2500–3500 słów praktyki; niezależna recenzja kliniczna i Moodle otwarte. Odsyłacze bez reprodukcji tabel konsensusu.
