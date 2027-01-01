# 3.2. Pracownia porównania opisów parametrów życiowych

> Materiał dodatkowy do [rozdziału 3.2](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/9df83696d705abc45dd79ecb74039d5a1215207c/courses/10-badanie-alergologiczne/3_2_parametry_zyciowe.md). Wersja robocza, wyłącznie analiza fikcyjnych zapisów. Nie zastępuje procedur ratunkowych ani oceny klinicznej; nie obejmuje prób na uczestnikach.

## Cel praktyczny

W często spotykanej sytuacji dwa zapisy dotyczą jednego wskaźnika, ale powstały w różnych warunkach. Zadaniem kursanta jest odtworzenie warunków powstania danych, a nie mechaniczne uznanie jednego wyniku za lepszy. W przypadku saturacji wyświetlana liczba jest oszacowaniem, a nie bezpośrednim pomiarem laboratoryjnym. FDA zwraca uwagę na ograniczenia pulsoksymetrów, między innymi związane z cechami skóry, ukrwieniem i temperaturą, oraz przestrzega przed poleganiem wyłącznie na wskazaniu urządzenia [1]. Odczyt i relacja o samopoczuciu to różne źródła wiadomości. W ćwiczeniu nie wolno ignorować jednego na rzecz drugiego.

![Cztery pola opisu danych](media/03_02_cztery_pola_parametrow_zyciowych.svg)

## Porządek zapisu

| Pole | Pytanie do dokumentacji | Przykład fikcyjny |
|---|---|---|
| Wynik | Co zapisano oraz w jakiej jednostce? | SpO₂ 97% |
| Czas | Kiedy dane powstały, a kiedy je przepisano? | Czas odczytu nieznany; wpis 10:20 |
| Kontekst | Jakie wiadomości o urządzeniu i sytuacji są dostępne? | Model niepodany, sygnał nieopisany |
| Granica | Czego z zapisu nie można ustalić? | Nie wiadomo, czy liczba jest porównywalna z poprzednią |

Brak danych nie jest ani zerem, ani potwierdzeniem prawidłowości. Gdy źródło opisuje tylko wyświetlacz, nie należy zamieniać tego w potwierdzony stan zdrowia. W ćwiczeniu zawierającym niepokojące objawy priorytetem jest przekazanie ich uprawnionemu personelowi bez czekania na uzupełnienie karty. Nie podejmujemy samodzielnych decyzji terapeutycznych.

```mermaid
flowchart TD
 A[Odczytaj fikcyjny zapis] --> B[Oddziel źródła informacji]
 B --> C[Oznacz jednostkę i czas]
 C --> D[Wypisz kontekst i brakujące dane]
 D --> E[Wyjaśnij granice porównania]
 E --> F[Przekaż pełny zapis do dyskusji]
```

## Stanowisko A. Dwa zegary

Prowadzący przekazuje papierowe karty: A — „10:00, SpO₂ 96%, wydruk”; B — „10:15, SpO₂ 96%, przepisane z rozmowy telefonicznej”. W drugim przypadku nie podano godziny odczytu. Kursant narysuje dwie osie: czas zdarzenia i czas wpisu. Umieści pierwszy pomiar na osi zdarzeń, a drugi wpis na osi dokumentacji. Nie umieści drugiego pomiaru na osi zdarzeń bez dodatkowej informacji.

**Rozwiązanie:** równość wartości nie oznacza potwierdzonej stabilności przez piętnaście minut. O czasie drugiego odczytu nic nie wiemy. Oceniamy wyłącznie logiczną poprawność opisu, nie stan osoby.

## Stanowisko B. Sygnał i obserwacja

Na dwóch sztucznych kartach odczyt jest identyczny. Na jednej opisano warunki i wydruk wskaźnika jakości; na drugiej tego nie zrobiono. Uczestnik przygotuje krótką notę: „Wartości numeryczne są takie same, lecz kompletność danych różna. Porównywalność nie została potwierdzona”. Nie należy określać pierwszej karty jako bezbłędnej tylko dlatego, że zawiera więcej pól.

## Sześć kart do pracy zespołowej

1. **Brak jednostki.** Wpis „96” bez nazwy pola. Odpowiedź: nie przypisywać samodzielnie saturacji ani tętna; zaznaczyć nieoznaczony parametr.
2. **Dwa różne źródła.** Dokumentacja zawiera wartość z urządzenia i oddzielną relację o duszności. Odpowiedź: zachować obie informacje, nie zamieniać relacji w liczbę ani nie usuwać jej z powodu wskazania urządzenia.
3. **Nieznany model.** Dwa wyniki pochodzą z urządzeń o nieopisanym przeznaczeniu. Odpowiedź: nie deklarować równoważności sprzętu.
4. **Nieznana jakość.** Pole jakości sygnału jest puste. Odpowiedź: oznaczyć brak; pusty formularz nie stanowi dowodu dobrej jakości.
5. **Różny kontekst.** W jednej karcie odnotowano dodatkowy kontekst, w drugiej nie. Odpowiedź: nie ujednolicać wpisów na siłę; porównywać tylko ustalone informacje.
6. **Korekta transkrypcji.** Pierwotny zapis „96%” zmieniono na „98%” po odczytaniu wydruku. Odpowiedź: zachować przejrzysty ślad korekty, źródło i czas zmiany.

## Stanowisko C. Pary odczytów a liczba uczestników

W przeglądzie systematycznym dotyczącym wpływu koloru skóry na dokładność pulsoksymetrii [2] uwzględniono 44 badania i co najmniej 222 644 uczestników. Raportowano znacznie większą liczbę par wyników: 733 722. Autorzy dostrzegli zróżnicowanie projektów i miar, a wysokie ryzyko błędu systematycznego stwierdzili w 64% badań. Tylko 11 prac zawierało bezpośrednią ocenę koloru skóry. Nie wolno utożsamiać deklarowanego pochodzenia etnicznego z pomiarem pigmentacji ani przenosić wyniku średniego na pojedynczą osobę. W ćwiczeniu nie wykonujemy pomiarów, nie oceniamy wyglądu skóry uczestników i nie stosujemy indywidualnych korekt wskazań.

| Karta | Materiał do oceny | Odpowiedź wzorcowa |
|---|---|---|
| PZ7 | 733 722 pary nazwano liczbą osób. | Rozdziel jednostki. |
| PZ8 | Dwa pomiary od jednej osoby uznano za niezależnych uczestników. | Zachowaj strukturę danych. |
| PZ9 | Kategorię demograficzną utożsamiono z pomiarem pigmentacji. | Rozdziel rodzaje informacji. |
| PZ10 | Wysokie ryzyko błędu w badaniach nazwano odsetkiem błędnych pomiarów. | Ustal przedmiot oceny. |
| PZ11 | Wynik przeglądu zastosowano jako stałą poprawkę indywidualną. | Nie modyfikuj wyniku na tej podstawie. |
| PZ12 | Niepokojące objawy pominięto z powodu wskazania urządzenia. | W sytuacji faktycznej nie opóźniaj właściwej pomocy. |

**Warsztat:** 11/44 × 100 = 25% badań bezpośrednio oceniało kolor skóry. Nie jest to odsetek osób z błędnym pomiarem. Dla każdej modelowej karty określ jednostkę, metodę, populację oraz zakres niepewności. Nie zbieraj danych uczestników, nie odtwarzaj eksperymentów i nie podejmuj decyzji klinicznych.

## Stanowisko D. Średnia różnica i rozrzut

Shi i wsp. [3] w metaanalizie obejmującej 32 badania (6505 uczestników) omawiali różnice między SpO₂ szacowaną przez pulsoksymetr a SaO₂ oznaczaną metodą odniesienia. Odróżniali błąd średni od zmienności różnic i podkreślili, że przeciętnie niewielka rozbieżność nie gwarantuje dokładności pojedynczego odczytu. Nie ustalamy korekt indywidualnych na podstawie średnich grupowych ani nie oceniamy uczestników według pigmentacji skóry. Przegląd [3] może obejmować część prac z przeglądu [2]; nie sumujemy danych bez oceny ich pochodzenia.

| Karta | Materiał do oceny | Odpowiedź wzorcowa |
|---|---|---|
| PZ13 | Średnią różnicę uznano za identyczny błąd każdego odczytu. | Rozróżnij średnią i rozrzut. |
| PZ14 | Wartości SpO₂ i SaO₂ zapisano jako ten sam rodzaj pomiaru. | Rozróżnij metody. |
| PZ15 | Dwa przeglądy zsumowano bez kontroli publikacji wspólnych. | Sprawdź pokrywanie danych. |
| PZ16 | Wynik ze szpitala rozszerzono na każde urządzenie domowe. | Zachowaj zakres warunków. |
| PZ17 | Średnią różnicę wykorzystano jako poprawkę indywidualną. | Nie dokonuj korekty na tej podstawie. |
| PZ18 | Zły stan rzeczywisty zignorowano ze względu na średni wynik. | Nie opóźniaj właściwej pomocy. |

**Warsztat:** dwa autorskie zestawy abstrakcyjnych różnic w jednostkach umownych to A = −1, 0, 1 i B = −5, 0, 5. Obie średnie wynoszą zero, lecz drugi zestaw ma większy rozrzut. Nie są to wyniki saturacji ani propozycja oceny dokładności urządzenia. Wyjaśnij różnicę pojęć na papierze, bez wykonywania pomiarów i decyzji klinicznych.

## Stanowisko E. Wskaźnik saturacji i częstość tętna jako odrębne pomiary

Singh i wsp. [4] w metaanalizie z 2024 r. uwzględnili 23 badania pulsoksymetryczne oraz cztery badania urządzeń noszonych dotyczące częstości tętna. W tych dwóch obszarach stosowano odmienne metody odniesienia i miary oceny. Choć obie wielkości mogą być szacowane na podstawie sygnału fotopletyzmograficznego, ich jednostki, znaczenie i źródła błędu nie są zamienne. Nie przenosimy oszacowania dokładności jednej wielkości na drugą. W ocenie indywidualnej nie wykorzystujemy średnich grupowych jako stałej poprawki. Badania [2–4] mogą zawierać wspólne publikacje.

| Karta | Materiał do oceny | Odpowiedź wzorcowa |
|---|---|---|
| PZ19 | Wyniki dwóch różnych parametrów dodano jako jedną serię. | Rozdziel zmienne i jednostki. |
| PZ20 | Miary dokładności saturacji przeniesiono na częstość tętna. | Sprawdź punkt końcowy i odniesienie. |
| PZ21 | Liczbę par pomiarów uznano za liczbę osób. | Zachowaj strukturę danych. |
| PZ22 | Łączny wynik z różnych urządzeń przypisano dowolnemu modelowi. | Wskaż ograniczenia uogólnienia. |
| PZ23 | Średni błąd wykorzystano jako korektę pojedynczej wartości. | Nie dokonuj korekty na tej podstawie. |
| PZ24 | Objawy nagłego zagrożenia pominięto z powodu wskazania urządzenia. | Nie opóźniaj właściwej pomocy. |

**Warsztat:** przygotuj cztery fikcyjne metryki: oznacz parametr, jednostkę, metodę odniesienia i model urządzenia. Wyjaśnij, dlaczego 23 i cztery to liczby badań dotyczących różnych pytań. Nie wykonuj rzeczywistych pomiarów, nie oceniaj pigmentacji i nie testuj dokładności urządzeń na osobach.

## Stanowisko F. Model urządzenia i zakres badania

Leeb i współautorzy [5] porównali 11 pulsoksymetrów napalcowych w badaniu 34 zdrowych ochotników z różnorodną pigmentacją skóry. W publikacji oceniano działanie konkretnych urządzeń wobec pomiaru odniesienia. Już sama konstrukcja badania wskazuje, że określenie „pulsoksymetr napalcowy” nie opisuje jednoznacznie właściwości pomiarowych każdego modelu. Wynik uzyskany dla grupy zdrowych uczestników w warunkach badawczych nie stanowi gwarancji zgodności dla każdej osoby w dowolnych okolicznościach. Nie odtwarzamy eksperymentu, nie zmieniamy odczytów i nie testujemy urządzeń na ludziach.

| Karta | Fikcyjna interpretacja do skorygowania | Odpowiedź wzorcowa |
|---|---|---|
| PZ25 | Badanie 11 modeli nazwano badaniem 11 osób. | Rozdziel liczbę modeli i uczestników. |
| PZ26 | Wynik jednego modelu przypisano wszystkim urządzeniom napalcowym. | Zachowaj identyfikację modelu. |
| PZ27 | Uczestników zdrowych utożsamiono z pacjentami w nagłym zagrożeniu. | Wskaż ograniczenie populacji. |
| PZ28 | Nowszą wersję urządzenia uznano za identyczną z badaną. | Sprawdź zgodność wersji, nie zgaduj. |
| PZ29 | Opis metody odniesienia pominięto. | Uzupełnij metrykę publikacji. |
| PZ30 | Brak danych o modelu nazwano dowodem braku błędu. | Zaznacz niewiadomą. |

**Warsztat:** zestaw trzy fikcyjne metryki artykułów: A – model X, 34 uczestników; B – model X, 34 uczestników, ta sama publikacja; C – model Y, liczba uczestników niepodana. Zlicz unikatowe opisane modele (dwa) i nie sumuj liczebności A oraz B. Nie można wyznaczyć łącznej liczby osób z tych danych. Wprowadzaj identyfikator publikacji i modelu jako oddzielne kolumny. Ocena dotyczy jakości interpretacji literatury, a nie doboru sprzętu ani oszacowania stanu zdrowia.

## Stanowisko G. Wynik oceny technicznej a wersja kryteriów

Badanie porównawcze 34 pulsoksymetrów [6] analizowało, jak ta sama grupa urządzeń wypada przy zastosowaniu różnych ram oceny opartych na istniejących oraz przewidywanych kryteriach regulacyjnych. W przytoczonej analizie 28 modeli spełniało kryterium przyjęte z normy ISO z 2017 r., a 22 wymaganie wskazane w wytycznej FDA z 2013 r. Autorzy rozważali również projektowane wymagania. Wniosek o spełnieniu określonej reguły badawczej nie jest tym samym co potwierdzenie dopuszczenia konkretnego urządzenia do obrotu ani jego bezbłędności w rzeczywistych warunkach klinicznych. Daty dokumentów i status projektowanych zmian trzeba zachować jawnie. Nie testujemy urządzeń, nie wywołujemy zmian saturacji i nie wykorzystujemy wyników jako poprawek indywidualnych.

| Karta | Materiał do oceny | Odpowiedź wzorcowa |
|---|---|---|
| PZ31 | Projektowane kryterium nazwano obowiązującą normą. | Sprawdź status i datę dokumentu. |
| PZ32 | Wynik porównania norm nazwano decyzją dopuszczającą do obrotu. | Rozdziel analizę badawczą i decyzję regulacyjną. |
| PZ33 | Liczbę modeli uznano za liczbę osób. | Zachowaj jednostkę. |
| PZ34 | Spełnienie kryterium przypisano każdej wersji produktu. | Wskaż granice analizy. |
| PZ35 | Wynik techniczny wykorzystano do korekty indywidualnego odczytu. | Nie dokonuj takiej korekty. |
| PZ36 | Rzeczywiste nagłe objawy mają czekać na sprawdzenie norm. | Nie opóźniaj właściwej pomocy. |

**Warsztat:** 28/34 ≈ 82,4%, 22/34 ≈ 64,7%. Są to proporcje modeli według dwóch określonych kryteriów w badaniu, nie odsetki prawidłowych wskazań pojedynczego urządzenia. Przygotuj tabelę wersji wymagań, jednostek i ograniczeń wniosku. Nie oceniaj zdrowia uczestników ani ich pigmentacji.

## Stanowisko H. Powtarzane odczyty i jednostka analizy

W retrospektywnym badaniu Khanna i wsp. [7] analizowano 10 800 punktów danych pochodzących od 131 uczestników dziewięciu badań. Znacznie większa liczba punktów niż osób oznacza, że nie wolno utożsamiać obserwacji z niezależnymi uczestnikami. Odsetek punktów przypisanych do danej grupy nie jest automatycznie odsetkiem osób w tej grupie. Wnioski badania dotyczą konkretnych sensorów, populacji i warunków pomiaru; nie pozwalają wyliczyć indywidualnej korekty ani przenieść wyników na inne urządzenia. Nie odtwarzamy procedury.

| Karta | Materiał do oceny | Odpowiedź wzorcowa |
|---|---|---|
| PZ37 | 10 800 punktów nazwano 10 800 osobami. | Rozdziel jednostki. |
| PZ38 | Jedną osobę z wieloma odczytami policzono wielokrotnie. | Ustal identyfikator i powiązania obserwacji. |
| PZ39 | Odsetek punktów nazwano odsetkiem uczestników. | Wskaż właściwy mianownik. |
| PZ40 | Wynik jednego sensora uogólniono na wszystkie urządzenia. | Zachowaj zakres badania. |
| PZ41 | Znak średniej różnicy uznano za znak każdego błędu. | Rozróżnij średnią i poszczególne wartości. |
| PZ42 | Porównanie literatury wykorzystano do zmiany odczytu konkretnej osoby. | Nie dokonuj korekty ani oceny klinicznej w ćwiczeniu. |

**Warsztat:** anonimowe, niekliniczne zestawy A i B: A obejmuje trzy fikcyjne obiekty i po cztery zapisy, B dwa obiekty i po trzy zapisy. Łącznie 18 zapisów pochodzi z pięciu obiektów. Udział A wynosi 12/18 = 66,7% zapisów, lecz 3/5 = 60% obiektów. Zapisz oba wyniki wraz z jednostką i ograniczeniem; nie są to pomiary saturacji ani dane pacjentów. Nie wykonuj pomiarów, nie oceniaj pigmentacji i nie testuj sprzętu.

## Stanowisko I. Temperatura: miejsce pomiaru i miara zgodności

W badaniu prospektywnym w japońskim oddziale intensywnej terapii [8] porównano zapisy temperatury z różnych miejsc pomiaru u 73 ciężko chorych osób. Autorzy ocenili średnie różnice i rozrzut, stosując analizę zgodności Bland–Altmana. Wyniki zależały od metody i przyjętego odniesienia. Nawet jeśli raportowany średni błąd jest niewielki, poszczególne pomiary mogą istotnie się różnić. Nie można tworzyć automatycznej poprawki na podstawie średniej grupowej. Wyniki badania oddziałowego nie stanowią instrukcji pomiarowej dla innych populacji ani dla rozpoznawania przyczyny reakcji alergicznej.

| Karta | Materiał do oceny | Odpowiedź wzorcowa |
|---|---|---|
| PZ43 | Temperaturę podano bez miejsca pomiaru. | Oznacz brak metryki. |
| PZ44 | Odczyty różnych metod opisano jako jeden trend. | Najpierw ustal porównywalność. |
| PZ45 | Średni błąd nazwano błędem każdej osoby. | Rozróżnij średnią i rozrzut. |
| PZ46 | Badanie na OIT przedstawiono jako ocenę dowolnej populacji. | Zachowaj zakres. |
| PZ47 | Zmianę metody pomiaru uznano za potwierdzenie zmiany stanu zdrowia. | Rozdziel czynnik metodyczny i wniosek kliniczny. |
| PZ48 | Pilne zagrożenie ma czekać na uzupełnienie metryki. | Nie opóźniaj właściwej pomocy. |

**Warsztat:** dwa sztuczne zestawy różnic w jednostkach umownych: A −2, 0, 2; B −4, 0, 4. Średnie są równe zero, ale zakres A wynosi 4 jednostki, B 8. Wyjaśnij różnicę między odchyleniem średnim a zmiennością. Nie są to dane temperatury; nie wykonuj badań, nie koryguj odczytów i nie dobieraj postępowania.

## Stanowisko J. Zgodność metod a kryterium zdarzenia

Bijur i wsp. [9] opisali badanie porównawcze pomiarów temperatury u 987 dorosłych osób w szpitalnym oddziale ratunkowym. Oceniali zgodność odczytów z przyjętym pomiarem odniesienia oraz charakterystykę wykrywania zdarzenia określonego w projekcie. Są to dwa odrębne pytania badawcze: jak bliskie są wyniki liczbowe i jak działa klasyfikacja oparta na określonej definicji. Wysoka zgodność kategorii nie gwarantuje identyczności wartości pomiarowych; odwrotnie, mała przeciętna różnica nie przesądza o poprawności każdego przypisania. Nie przenosimy wyników na inne urządzenia ani na ocenę reakcji alergicznej. Nie wykonujemy żadnej procedury pomiarowej.

| Karta | Materiał do oceny | Odpowiedź wzorcowa |
|---|---|---|
| PZ49 | Zgodność kategorii utożsamiono z identycznością liczb. | Rozdziel pytania badawcze. |
| PZ50 | Próg przyjęty w badaniu nazwano uniwersalnym. | Zachowaj kontekst definicji. |
| PZ51 | Grupę dorosłych z SOR utożsamiono z dziećmi. | Wskaż ograniczenie populacji. |
| PZ52 | Pomiar odniesienia uznano za nieomylny. | Opisz przyjętą metodę i jej ograniczenia. |
| PZ53 | Brak odczytu zamieniono na kategorię ujemną. | Zapisz brak danych. |
| PZ54 | Średnie różnice wykorzystano do automatycznej zmiany indywidualnego wyniku. | Nie dokonuj takiej korekty. |

**Warsztat:** dwa sztuczne zbiory po 20 kart opisują odrębne, abstrakcyjne metody oceny cechy X. W pierwszym zgodne kategorie ma 18 par, w drugim 16; odpowiednio 90% i 80%. Nie znamy różnic liczbowych, dlatego nie wyznaczamy z tych proporcji błędu pomiaru. Zapisz odniesienie, jednostkę, kompletność i ograniczenie. Przykład nie dotyczy temperatury ciała, nie służy do ustalania progów ani do rzeczywistych badań. W nagłym zagrożeniu zdrowia nie opóźniaj właściwej pomocy.

## Stanowisko K. Niejednorodność badań i pomiar błędu

Cutuli i wsp. [10] przeprowadzili przegląd systematyczny i metaanalizę dotyczącą metod szacowania temperatury ciała w warunkach intensywnej terapii. Uwzględnili 13 badań kohortowych, 632 osoby oraz 105 375 pomiarów. Badacze wskazali znaczną niejednorodność wyników i niewystarczającą liczbę badań pozwalających ocenić precyzję poszczególnych technik. Duża liczba zapisów pochodzących od powtarzanych pomiarów nie musi oznaczać równie dużej liczby niezależnych uczestników ani jednakowej jakości materiału. Zbiorcze oszacowanie efektu nie gwarantuje identycznego działania metody w każdym ośrodku. Uczestnik kursu odróżnia liczebność badań, osób i odczytów, rodzaj metryki oraz zakres jej stosowalności. W szczególności nie oblicza indywidualnych korekt temperatury ani nie wnioskuje o etiologii reakcji alergicznej.

| Karta | Materiał do oceny | Odpowiedź wzorcowa |
|---|---|---|
| PZ55 | 105 375 pomiarów opisano jako liczbę niezależnych uczestników. | Rozdziel jednostki. |
| PZ56 | Wynik metaanalizy nazwano identycznym wynikiem trzynastu badań. | Sprawdź niejednorodność. |
| PZ57 | Brak danych do oceny precyzji nazwano doskonałą precyzją. | Zapisz lukę dowodową. |
| PZ58 | Dane OIT przypisano osobom w dowolnym środowisku. | Zachowaj granice populacji. |
| PZ59 | Uśrednioną różnicę wykorzystano do zmiany mierzonego wyniku. | Nie dokonuj takiej korekty. |
| PZ60 | Karta ma służyć do wyboru urządzenia dla chorego. | Poprzestań na dydaktycznej analizie źródła. |

**Warsztat:** zestaw trzy fikcyjne publikacje o abstrakcyjnej wielkości X, każda obejmująca inną liczbę obiektów i zapisów. A: 10 obiektów i 40 zapisów, B: 20 obiektów i 40 zapisów, C: 10 obiektów i 80 zapisów. Łącznie to 40 obiektów i 160 zapisów pod założeniem braku wspólnych obiektów. Proporcja zapisów C wynosi 50%, proporcja obiektów C 25%. Nie zmieniaj jednej w drugą. Wskaż, jak należałoby ustalić ewentualne powtarzanie obiektów między publikacjami, zanim zsumuje się liczebności. Dane są niekliniczne. Ćwiczenie nie dotyczy wykonywania pomiarów, kalibracji termometrów, rozpoznawania przyczyn choroby ani ustalania leczenia.

## Interaktywna powtórka

[Pobierz pakiet H5P](h5p/03_02_cztery_pola_opisu_parametrow_zyciowych.h5p): trzy pytania decyzyjne z informacją zwrotną oraz animacja porządku czterech pól. Alternatywą tekstową są tabele i karty powyżej. Weryfikacja importu w Moodle pozostaje do wykonania.

## Źródła

1. US Food and Drug Administration. Pulse Oximeters [Internet]. [cyt. 2026-12-31]. Dostęp: https://www.fda.gov/medical-devices/products-and-medical-procedures/pulse-oximeters. Odsyłacz do informacji FDA, bez kopiowania ilustracji. Wspomniane tam zalecenia ze stycznia 2025 r. są opisane jako projekt, nie jako ostateczna norma.

2. Effect of skin tone on the accuracy of the estimation of arterial oxygen saturation by pulse oximetry: a systematic review. [PMID 38368234](https://pubmed.ncbi.nlm.nih.gov/38368234/). Odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne. Recenzja kliniczna otwarta.

3. Shi C, Goodall M, Dumville J i wsp. The accuracy of pulse oximetry in measuring oxygen saturation by levels of skin pigmentation: a systematic review and meta-analysis. BMC Med. 2022;20:267. [PMID 35971142](https://pubmed.ncbi.nlm.nih.gov/35971142/), DOI 10.1186/s12916-022-02452-8. Odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne. Recenzja kliniczna otwarta.

4. Singh S, Bennett MR, Chen C i wsp. Impact of Skin Pigmentation on Pulse Oximetry Blood Oxygenation and Wearable Pulse Rate Accuracy: Systematic Review and Meta-Analysis. J Med Internet Res. 2024;26:e62769. [PMID 39388258](https://pubmed.ncbi.nlm.nih.gov/39388258/), DOI 10.2196/62769. Odczyt 31.12.2026; parafraza autorska, scenariusze syntetyczne. Recenzja kliniczna otwarta.

5. Leeb G, Auchus I, Law T i wsp. The performance of 11 fingertip pulse oximeters during hypoxemia in healthy human participants with varied, quantified skin pigment. EBioMedicine. 2024;102:105051. [PMID 38458110](https://pubmed.ncbi.nlm.nih.gov/38458110/), DOI 10.1016/j.ebiom.2024.105051. Odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne. Recenzja kliniczna otwarta.

6. **Pulse Oximeter Performance and Skin Pigment: Comparison of 34 Oximeters Using Current and Emerging Regulatory Frameworks.** [PMID 42012940](https://pubmed.ncbi.nlm.nih.gov/42012940/), odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne. Kryteria przedstawiono w kontekście publikacji, nie jako aktualną wykładnię prawną. Niezależna recenzja otwarta.

7. Khanna AK, Beard J, Lamminmäki S i wsp. Assessment of skin pigmentation-related bias in pulse oximetry readings among adults. J Clin Monit Comput. 2024;38:113–120. [PMID 37882880](https://pubmed.ncbi.nlm.nih.gov/37882880/), DOI 10.1007/s10877-023-01095-1. EN, odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne. Niezależna recenzja otwarta.

8. Accuracy of recorded body temperature of critically ill patients related to measurement site: a prospective observational study. [PMID 22934864](https://pubmed.ncbi.nlm.nih.gov/22934864/). EN, odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne. Nie stanowi instrukcji pomiarowej, niezależna recenzja kliniczna otwarta.

9. Bijur PE, Shah PD, Esses D. Temperature measurement in the adult emergency department: oral, tympanic membrane and temporal artery temperatures versus rectal temperature. Emerg Med J. 2016;33(12):843–847. [PMID 27334759](https://pubmed.ncbi.nlm.nih.gov/27334759/), DOI 10.1136/emermed-2015-205122. EN, odczyt 01.01.2027. Parafraza autorska; scenariusze syntetyczne. Bez instrukcji pomiarowej.

10. Cutuli SL, See EJ, Osawa EA i wsp. Accuracy of non-invasive body temperature measurement methods in adult patients admitted to the intensive care unit: a systematic review and meta-analysis. Crit Care Resusc. 2021;23(1):6–13. [PMID 38046384](https://pubmed.ncbi.nlm.nih.gov/38046384/), DOI 10.51893/2021.1.SR1. EN, odczyt 01.01.2027. Parafraza autorska; scenariusze syntetyczne. Bez instrukcji pomiarowej.
