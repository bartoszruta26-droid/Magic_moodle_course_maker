# 12.4. Pracownia dokumentacji diagnostyki specjalistycznej

> Materiał dodatkowy do [rozdziału 12.4](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/09795a20805a5419231ee410fc784826ab9b458d/courses/08-badanie-kardiologiczne/modul-12/12-04/rozdzial.md). Wersja robocza, wyłącznie fikcyjne karty dokumentacyjne. Bez badań uczestników, bez interpretacji rzeczywistych danych genetycznych i bez kwalifikacji do procedur.

## Cel praktyczny

Różne rodzaje konsultacji specjalistycznych odpowiadają na różne pytania. Zapis elektrofizjologiczny, raport hemodynamiczny oraz interpretacja wariantu genetycznego nie są trzema sposobami pomiaru jednej wielkości. Praktyczne zadanie kursanta polega na przygotowaniu czytelnej metryki dokumentu oraz uczciwym wskazaniu granicy wniosku. Szczególnej uwagi wymaga sytuacja, kiedy w raporcie pojawia się wariant o nieustalonym znaczeniu (VUS). W klasyfikacji ACMG/AMP [1] rozróżnia się pięć kategorii; samo wykrycie różnicy sekwencji nie oznacza potwierdzenia jej patogenności. Klasyfikacja wymaga specjalistycznej interpretacji i może podlegać aktualizacji.

![Cztery pola opisu dokumentu](cztery_pola.svg)

| Pole | Pytanie do raportu | Przykład fikcyjny |
|---|---|---|
| Pytanie | Jaki był cel konsultacji? | Wyjaśnienie statusu wcześniejszego wyniku |
| Metoda | Co jest źródłem informacji? | Raport laboratorium, wersja 1 |
| Wynik | Co faktycznie zapisano? | VUS; brak danych rozstrzygających |
| Granica | Czego nie można stwierdzić? | Nie potwierdzono przyczyny choroby |

## Stanowisko A. Raport i jego zakres

Prowadzący przedstawia opis trzech dokumentów: rejestracji rytmu, opisu hemodynamicznego oraz raportu genetycznego. Uczestnik zapisuje, które pytanie dotyczy każdego dokumentu. Jeśli pytania nie określono, należy oznaczyć brak. Nie można zamienić wzmianki o wykonaniu testu w rozstrzygnięcie kliniczne. Nie zbiera się historii rodzinnych ani danych z rzeczywistych urządzeń.

## Stanowisko B. Wersja interpretacji i korekta

Dwie fikcyjne wersje raportu dotyczą tego samego symbolicznego wariantu X, lecz mają różne daty. Wersja pierwsza zawiera kategorię nieustaloną, a druga informuje o potrzebie późniejszej weryfikacji. Nie pojawia się nowa klasyfikacja. Zadanie polega na odróżnieniu zalecenia przyszłego sprawdzenia od potwierdzonego wyniku tej czynności. Nie klasyfikujemy wariantu X i nie ustalamy postępowania dla krewnych.

```mermaid
flowchart TD
 A[Określ pytanie] --> B[Oznacz dokument i wersję]
 B --> C[Zachowaj rzeczywisty wynik]
 C --> D[Wskaż granicę wniosku]
```

## Sześć kart decyzyjnych

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| DS1 | Wykonanie konsultacji uznano za potwierdzenie rozpoznania. | Oddziel czynność i jej wynik. |
| DS2 | VUS nazwano potwierdzoną przyczyną. | Zachowaj kategorię niepewności. |
| DS3 | Brak odnotowanej informacji rodzinnej nazwano brakiem choroby. | Oznacz brak danych. |
| DS4 | Raport z innego rodzaju badania wykorzystano do rozstrzygnięcia odmiennego pytania. | Sprawdź cel i ograniczenie metody. |
| DS5 | Zapowiedzianą ponowną interpretację zapisano jako wykonaną. | Zapisz stan rzeczywisty. |
| DS6 | W nagłym realnym zagrożeniu oczekuje się na wynik planowej konsultacji. | Natychmiast wezwij właściwą pomoc. |

## Stanowisko C. Fenotyp, wynik genetyczny i zakres badania rodzinnego

Wytyczne ESC z 2023 r. dotyczące kardiomiopatii [2] rozróżniają ocenę fenotypu, ustalanie etiologii genetycznej i badanie krewnych. Nie każde rozpoznanie kardiomiopatii musi mieć potwierdzoną przyczynę monogenową. Brak wykrycia patogennego lub prawdopodobnie patogennego wariantu nie jest tym samym co wykluczenie choroby. Wariant VUS nie stanowi podstawy do predykcyjnego badania kaskadowego członków rodziny; w wybranych sytuacjach specjalistyczny zespół może rozważać analizę segregacji w celu wyjaśnienia znaczenia wariantu. W pracowni nie dokonujemy takiej kwalifikacji. Dla każdej fikcyjnej karty najpierw ustalamy pytanie, źródło wiadomości, jej status i ograniczenia.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| DS7 | Brak wykrytego wariantu sprawczego uznano za wykluczenie kardiomiopatii. | Rozróżnij wynik genetyczny i ocenę fenotypu. |
| DS8 | Raport VUS nazwano potwierdzoną przyczyną rodzinną. | Zachowaj kategorię niepewności. |
| DS9 | Wzmianka o przyszłej ocenie rodzinnej została zapisana jako przeprowadzony test. | Rozdziel plan i wynik. |
| DS10 | Raport udostępniono rodzinie bez sprawdzenia podstawy. | Zachowaj prywatność i właściwy zakres informacji. |
| DS11 | Wynik uzyskany dla jednej osoby przypisano wszystkim jej krewnym. | Zachowaj odrębne źródła i ograniczenie wniosku. |
| DS12 | Nieznaną interpretację wariantu wykorzystano do ustalenia leczenia. | Pozostaw decyzję właściwemu zespołowi. |

**Warsztat:** przygotuj trzy modelowe metryki bez nazwisk, sekwencji DNA i danych rodzinnych. W pierwszej odnotowano jedynie fenotyp, w drugiej nieustalone znaczenie wariantu, w trzeciej plan konsultacji. Wskaż, której informacji brakuje i kto jest kompetentny do jej rozstrzygnięcia. Nie interpretuj rzeczywistych badań ani nie proponuj testowania osób, procedur czy terapii.

## Stanowisko D. Alert urządzenia i potwierdzony zapis rytmu

W wytycznych ESC z 2024 r. dotyczących migotania przedsionków [3] rozróżnia się rozwiązania rejestrujące EKG i urządzenia wykorzystujące inne sygnały, np. fotopletyzmografię. Sygnał optyczny i elektryczny mają odmienne znaczenie. Alert generowany przez urządzenie przesiewowe nie ustanawia samodzielnie rozpoznania migotania przedsionków; wytyczne wskazują potrzebę potwierdzenia na podstawie odpowiedniego zapisu EKG ocenionego przez lekarza. Nie należy utożsamiać braku powiadomienia z pewnym brakiem zaburzeń rytmu. W ćwiczeniu nie wykonujemy rejestracji, nie interpretujemy rzeczywistych przebiegów i nie podejmujemy decyzji o leczeniu.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| DS13 | Powiadomienie z urządzenia optycznego nazwano zapisem EKG. | Rozróżnij rodzaje sygnałów. |
| DS14 | Alert został przepisany jako potwierdzone rozpoznanie. | Zachowaj status i potrzebę właściwej oceny. |
| DS15 | W raporcie nie podano daty zdarzenia. | Nie zastępuj nieznanego czasu datą odczytania wiadomości. |
| DS16 | Brak powiadomienia uznano za wykluczenie każdej arytmii. | Zachowaj ograniczenia metody i czasu obserwacji. |
| DS17 | Wstępny opis automatyczny nazwano weryfikacją lekarza. | Oznacz odrębne źródła i etapy. |
| DS18 | Rzeczywiste nagłe zagrożenie ma czekać na odczyt urządzenia. | Natychmiast uzyskaj właściwą pomoc. |

**Warsztat:** przygotuj cztery fikcyjne metryki, w których oznaczysz rodzaj sygnału, czas, status potwierdzenia i ograniczenie. Rozdziel opis alertu od zweryfikowanego raportu. Wśród 12 kart osiem zawiera nazwę metody i pięć potwierdzony czas; oba pola mają cztery. Kompletność obu: 4/12 = 33,3%; co najmniej jedno: 9/12 = 75%. To wskaźnik kompletności dokumentacji, nie skuteczności wykrywania arytmii. Nie wykorzystuj realnych danych urządzeń ani nie dokonuj interpretacji klinicznej.

## Stanowisko E. Mianowniki, opóźnienie i kompletność obserwacji

W Apple Heart Study [4] zrekrutowano 419 297 uczestników, z których 2161 otrzymało powiadomienie o nieregularnym tętnie. W analizowalnych późniejszych zapisach EKG pochodzących od 450 osób stwierdzono migotanie przedsionków u 34% tej podgrupy. Odrębnym pytaniem była zgodność kolejnego alertu z równocześnie rejestrowanym EKG. Nie można zatem utożsamiać proporcji osób powiadomionych, odsetka późniejszych potwierdzeń w wybranej podgrupie i wartości predykcyjnej alertu podczas równoczesnej obserwacji. Brak późniejszego zapisu nie oznacza braku arytmii. Wynik dotyczy określonej metody, urządzenia i projektu, nie wszystkich urządzeń ani indywidualnej diagnozy.

| Karta | Materiał modelowy | Rozwiązanie |
|---|---|---|
| DS19 | Liczbę powiadomionych nazwano liczbą potwierdzonych rozpoznań. | Rozdziel etapy. |
| DS20 | Mianownikiem odsetka potwierdzeń uczyniono wszystkich uczestników. | Zachowaj podgrupę z analizowalnym zapisem. |
| DS21 | Późniejsze EKG potraktowano jako równoczesne z pierwszym alertem. | Oznacz odrębne czasowo źródła. |
| DS22 | Braki obserwacji opisano jako wyniki ujemne. | Zachowaj status nieustalony. |
| DS23 | Wynik jednego urządzenia rozszerzono na wszystkie algorytmy. | Wskaż ograniczenie metody. |
| DS24 | Nagłe rzeczywiste dolegliwości mają czekać na wynik urządzenia. | Nie opóźniaj właściwej pomocy. |

**Warsztat:** 2161/419297 ≈ 0,52% uczestników otrzymało alert, natomiast 450/2161 ≈ 20,8% powiadomionych dostarczyło analizowalny późniejszy zapis. To dwa odmienne wskaźniki procesu, nie czułość diagnostyczna. Sporządź metrykę etapu, mianownika, źródła i ograniczeń wniosku. Nie wykorzystuj realnych danych urządzeń, nie wykonuj badań i nie dobieraj leczenia.

## Stanowisko F. Równoczesne potwierdzenie a dalsza obserwacja

W Fitbit Heart Study [5] powiadomienia otrzymało 4728 z 455 699 uczestników. Wśród 1057 osób z powiadomieniem i późniejszym analizowalnym zapisem EKG było 340 potwierdzeń AF. Natomiast w podgrupie 225 osób, u których podczas tej rejestracji wystąpił kolejny alert, 221 miało równoczesne potwierdzenie AF. Te liczby opisują odmienne etapy projektu. Publikacja podaje dla tego ostatniego porównania PPV 98,2% (95% CI 95,5–99,5%). Nie jest to odsetek wszystkich uczestników z AF ani czułość urządzenia.

| Karta | Materiał modelowy | Odpowiedź |
|---|---|---|
| DS25 | 221 podzielono przez wszystkich zarejestrowanych. | Określ właściwe pytanie i mianownik. |
| DS26 | 98,2% nazwano prawdopodobieństwem rozpoznania po dowolnym alercie. | Zachowaj warunek równoczesnej obserwacji. |
| DS27 | Brak zwróconego urządzenia opisano jako wynik ujemny. | Oznacz brak możliwej oceny. |
| DS28 | Podgrupę z drugim alertem nazwano całą kohortą. | Zachowaj kryterium włączenia. |
| DS29 | Przedział ufności zastąpiono gwarancją dla jednej osoby. | Rozróżnij oszacowanie zbiorowe i indywidualny wynik. |
| DS30 | Zestawiono Apple i Fitbit bez opisu różnic projektowych. | Porównaj definicje, okresy obserwacji i dobór grup. |

**Zadanie:** uzupełnij tabelę mianowników: 4728/455699 ≈ 1,04%; 340/1057 ≈ 32,2%; 221/225 ≈ 98,2%. Dopisz do każdej liczby jedno zdanie określające jej populację. Nie interpretuj własnych zapisów, nie testuj urządzeń i nie wybieraj metody diagnostycznej. Wyniki badań nie zastępują oceny klinicznej.

## Stanowisko G. Jednostka oceny i czas noszenia urządzenia

Wasserlauf i wsp. [6] badali 30 osób z wcześniej rozpoznanym migotaniem przedsionków, zestawiając powiadomienia zegarka z zapisami urządzeń wszczepialnych. Odrębnie analizowano osoby i epizody. Spośród 70 odnotowanych epizodów 35 wystąpiło w czasie udokumentowanego noszenia zegarka; alert wykrył 21 z tej ostatniej grupy. Analiza epizodów była ograniczona również przez z góry określony maksymalny ich udział na osobę. Nie można zatem wnioskować o niezależnej obserwacji wszystkich 70 epizodów ani przenosić wyniku na populację bez wcześniej rozpoznanej arytmii. Odróżniamy brak możliwości obserwacji od wyniku ujemnego.

| Karta | Materiał do oceny | Odpowiedź |
|---|---|---|
| DS31 | 70 epizodów nazwano 70 uczestnikami. | Rozdziel jednostki. |
| DS32 | Epizod poza czasem noszenia opisano jako wynik ujemny zegarka. | Oznacz brak obserwacji. |
| DS33 | Odsetek wykrytych epizodów nazwano odsetkiem wykrytych osób. | Określ właściwy mianownik. |
| DS34 | Pominięto ograniczenie liczby epizodów na osobę. | Zachowaj warunki analizy. |
| DS35 | Wynik małej grupy z rozpoznaną chorobą rozszerzono na całą populację. | Wskaż granicę przenoszenia. |
| DS36 | Alert wykorzystano do samodzielnej zmiany leczenia. | Pozostaw decyzję właściwemu zespołowi. |

**Warsztat:** 35/70 = 50% epizodów w przytoczonym zestawieniu wystąpiło podczas noszenia urządzenia, 21/35 = 60% tych epizodów zostało wykrytych alertem. Są to oddzielne pytania badawcze. Nie wykonuj pomiarów, nie interpretuj rzeczywistych zapisów i nie dobieraj leczenia.

## Stanowisko H. Estymacja wyników a obserwacja rzeczywista

W kolejnej analizie Fitbit Heart Study [7] uwzględniono 1057 uczestników z powiadomieniem, którzy nosili i zwrócili monitor EKG. Autorzy ocenili nawroty powiadomień oraz oszacowali potencjalną wykrywalność migotania przedsionków przy różnych konfiguracjach obserwacji. Odsetek ponownych powiadomień nie jest odsetkiem nowych, potwierdzonych rozpoznań. Oszacowanie potencjalnych wyników określonej strategii różni się od bezpośrednio zebranego wyniku niezależnej randomizowanej próby tej strategii. Warto zachować informację o doborze podgrupy, założeniach analizy, horyzoncie czasowym oraz niepewności. Nie wykorzystujemy tej publikacji do wyboru czasu monitorowania dla konkretnej osoby.

| Karta | Materiał do oceny | Odpowiedź |
|---|---|---|
| DS37 | Ponowne powiadomienia nazwano nowymi rozpoznaniami. | Rozdziel status potwierdzenia. |
| DS38 | Oszacowany wynik nazwano bezpośrednią obserwacją. | Sprawdź rodzaj danych. |
| DS39 | Analizowaną podgrupę utożsamiono z całą rekrutacją. | Zachowaj mianownik. |
| DS40 | Wartość dla określonego horyzontu przypisano dowolnemu okresowi. | Wskaż ograniczenie czasowe. |
| DS41 | Przedział ufności zastąpiono pewnością. | Zachowaj niepewność oszacowania. |
| DS42 | Wynik publikacji wykorzystano do ustalenia monitorowania u kursanta. | Nie dokonuj decyzji klinicznych. |

**Warsztat:** przygotuj dwie fikcyjne metryki dotyczące abstrakcyjnego zdarzenia X: w zbiorze A odnotowano 12 spośród 40 zdarzeń oczekiwanych w modelowym rejestrze, w zbiorze B model przewiduje 45%. Wynik 30% z A i estymacja 45% z B nie są automatycznie porównaniem skuteczności. Zapisz rodzaj danych, mianownik, cel i ograniczenie. Nie wykorzystuj realnych zapisów EKG ani nie ustalaj czasu monitorowania. W przypadku rzeczywistego zagrożenia nie opóźniaj właściwej pomocy.

## Stanowisko I. Wskazanie do badania a odsetek udokumentowanych wyników

Bazan i wsp. [8] analizowali retrospektywnie 1017 kolejnych rejestracji holterowskich w hiszpańskiej placówce, wykorzystując określoną definicję diagnostycznego wyniku. Raportowany odsetek takich wyników różnił się według powodu skierowania. Ogólny odsetek uzyskania wyniku spełniającego definicję nie jest czułością metody względem niezależnego punktu odniesienia ani proporcją wszystkich osób z arytmią. W analizie trzeba rozdzielić cel skierowania, jednostkę rejestracji, przyjętą definicję oraz ewentualne czynniki związane z doborem uczestników. Nie wyprowadzamy z danych indywidualnych zaleceń dotyczących monitorowania.

| Karta | Materiał do oceny | Odpowiedź |
|---|---|---|
| DS43 | 1017 zapisów nazwano 1017 niezależnymi osobami. | Sprawdź jednostkę analizy. |
| DS44 | Odsetek wyników nazwano czułością. | Ustal punkt odniesienia. |
| DS45 | Różne cele skierowania uznano za jednakowe. | Zachowaj podgrupy. |
| DS46 | Związek z cechą kliniczną uznano za dowód przyczynowości. | Sprawdź projekt badania. |
| DS47 | Wynik jednej placówki uogólniono na wszystkie ośrodki. | Wskaż ograniczenie. |
| DS48 | Obliczenie ma zastąpić ocenę pacjenta. | Nie dokonuj diagnozy ani wyboru metody. |

**Warsztat:** dwa modelowe rejestry nieklinicznych zapisów A i B obejmują odpowiednio 40 oraz 60 wierszy. Określoną kategorię spełnia 10 i 12 zapisów. Wyniki 25% i 20% opisują udziały w odrębnych grupach; nie pozwalają ustalić czułości bez danych odniesienia. Przygotuj metrykę celu, jednostki, definicji i ograniczenia. Nie wykonuj pomiarów ani nie dobieraj czasu monitorowania.

## Stanowisko J. Powtarzane rejestracje i brak dostępności raportu

Sulfi i wsp. [9] analizowali dokumentację monitorowania holterowskiego w grupie osób kierowanych m.in. z powodu kołatania serca lub zaburzeń świadomości. Z 9729 zapisów dostępnych było 8973 raportów dotyczących 7394 osób. Te trzy liczebności opisują odmienne zbiory. Osoba może mieć więcej niż jeden zapis; brak raportu nie oznacza prawidłowego wyniku. Autorzy ocenili częstość wybranych znalezisk i opisali wyniki w grupach według przyczyny skierowania. Wynik rejestracji nie dowodzi automatycznie, że odnotowane zjawisko wyjaśnia objawy. Analiza historyczna nie określa współczesnej strategii diagnostycznej dla konkretnej osoby.

| Karta | Materiał do oceny | Odpowiedź |
|---|---|---|
| DS49 | 9729 zapisów opisano jako 9729 osób. | Rozdziel jednostki. |
| DS50 | 756 niedostępnych raportów nazwano prawidłowymi. | Zachowaj status braku danych. |
| DS51 | Znalezisko uznano automatycznie za przyczynę dolegliwości. | Sprawdź związek czasowy i zakres wniosku. |
| DS52 | Uśredniono wyniki odrębnych grup bez informacji o ich wielkości. | Ustal odpowiednie mianowniki. |
| DS53 | Badanie historyczne nazwano obowiązującymi wytycznymi. | Określ rodzaj źródła i datę. |
| DS54 | Na podstawie publikacji wykluczono chorobę u kursanta. | Nie dokonuj diagnozy. |

**Warsztat:** 8973/9729 ≈ 92,2% zapisów miało dostępny raport. Różnica 756 opisuje brak raportów, nie brak zaburzeń. Średnia 8973/7394 ≈ 1,21 dostępnego raportu na osobę nie wyznacza liczby raportów każdej z nich. Sporządź metrykę zapisów, osób, dostępności danych oraz ograniczenia. Nie wykonuj pomiarów i nie interpretuj rzeczywistych zapisów. W nagłym zagrożeniu nie opóźniaj właściwej pomocy.

## Stanowisko K. Związek wyniku z celem skierowania i późniejszym postępowaniem

Kühne i wsp. [10] w retrospektywnej analizie spośród 4877 badań holterowskich wyodrębnili 826 wykonywanych w kontekście omdleń. Według zastosowanych w publikacji kryteriów 71 badań uznano za wyjaśniające omdlenie. Autorzy odrębnie analizowali późniejsze postępowanie oraz czynniki związane z uzyskaniem wyniku diagnostycznego. Nie każdy wynik zawierający odchylenie odpowiada na pierwotne pytanie kliniczne. Nie każda późniejsza decyzja o postępowaniu wynika wyłącznie z pierwszego badania. Historyczne badanie nie stanowi aktualnych wytycznych ani podstawy wyboru metody dla konkretnej osoby.

| Karta | Materiał do oceny | Odpowiedź |
|---|---|---|
| DS55 | Wszystkie 4877 badań zaliczono do grupy z omdleniami. | Zachowaj dobór podgrupy. |
| DS56 | 71 wyników nazwano liczbą wszystkich odchyleń. | Sprawdź definicję diagnostycznego wyniku. |
| DS57 | Odsetek uzyskanych wyników utożsamiono z czułością. | Określ właściwy punkt odniesienia. |
| DS58 | Późniejsze postępowanie przypisano wyłącznie pierwszemu raportowi. | Zachowaj oś czasu i ograniczenia. |
| DS59 | Różnice grupowe uznano za pewną prognozę dla osoby. | Nie uogólniaj w ten sposób. |
| DS60 | Wynik ćwiczenia ma zdecydować o rzeczywistym postępowaniu. | Nie dokonuj takiej oceny. |

**Warsztat:** 826/4877 ≈ 16,9% opisuje udział badań dotyczących omdleń, a 71/826 ≈ 8,6% wyniki spełniające definicję z publikacji w tej podgrupie. Zapisz odrębne liczniki, mianowniki i pytania. Nie wykonuj badań, nie interpretuj rzeczywistego EKG i nie dobieraj leczenia. W sytuacji nagłego zagrożenia nie odraczaj właściwej pomocy.

## Stanowisko L. Zróżnicowanie badań w przeglądzie systematycznym

Benabbas i wsp. [11] uwzględnili 41 badań z 21 557 uczestnikami w przeglądzie narzędzi stosowanych w ocenie osób zgłaszających się z omdleniem do oddziałów ratunkowych. Zmienność między badaniami uniemożliwiła przeprowadzenie planowanej metaanalizy; autorzy przedstawili zakresy wyników zamiast jednej wspólnej estymacji. Porównując dane z monitorowania ambulatoryjnego, należy sprawdzić, jakie populacje włączano, co uznano za wynik diagnostyczny i w jakim okresie obserwacji. Rozrzut odsetków nie jest przedziałem ufności wspólnego wyniku ani cechą określonego urządzenia. Publikacja nie zastępuje indywidualnej oceny i nie pozwala na samodzielny dobór badania.

| Karta | Materiał do oceny | Odpowiedź |
|---|---|---|
| DS61 | Zakres wyników badań nazwano przedziałem ufności. | Rozróżnij miary. |
| DS62 | Średnią z krańców zakresu nazwano wynikiem metaanalizy. | Nie twórz nieuprawnionej estymacji. |
| DS63 | Całą liczbę uczestników odniesiono do każdej metody osobno. | Sprawdź podzbiory. |
| DS64 | Różnice definicji wyników pominięto przy porównaniu. | Oceń porównywalność. |
| DS65 | Brak wspólnej estymacji uznano za brak dowodów. | Odróżnij ograniczenie syntezy od dostępności badań. |
| DS66 | Ćwiczenie ma wyznaczać decyzję dla osoby z omdleniem. | Nie dokonuj takiej oceny. |

**Warsztat:** dwa modelowe badania neutralnych kart raportują zakres zgodności 20–80%, ale stosują inne definicje. Nie określaj wartości 50% jako wspólnego wyniku. Sporządź metrykę przedmiotu pomiaru, populacji, czasu i ograniczeń syntezy. W razie rzeczywistego nagłego zagrożenia nie odraczaj właściwej pomocy.

## Warsztat podsumowujący

W 16 modelowych kartach 10 podaje metodę, 8 datę, a 6 oba pola. Oblicz kompletność obu pól (37,5%) i liczbę kart z przynajmniej jednym polem (12). Nie jest to miara trafności klinicznej ani wynik badania pacjentów. Przygotuj notę dla fikcyjnego zespołu zawierającą pytanie, źródło, wynik i ograniczenie. Nie wykorzystuj prawdziwych danych medycznych, genetycznych ani rodzinnych.

[Pobierz interaktywne H5P](cztery_pola_opisu.h5p): trzy pytania decyzyjne z objaśnieniami oraz animowana sekwencja czterech pól. Alternatywa tekstowa: tabela i karty DS1–DS66. Import i renderowanie w Moodle otwarte; cel dalszej rozbudowy 2500–3500 słów.

## Źródła

1. Richards S, Aziz N, Bale S i wsp. Standards and guidelines for the interpretation of sequence variants: a joint consensus recommendation of the ACMG and AMP. Genet Med. 2015;17(5):405–424. [PMID 25741868](https://pubmed.ncbi.nlm.nih.gov/25741868/), DOI 10.1038/gim.2015.30. Odczyt 31.12.2026. Parafraza autorska; scenariusze fikcyjne. Przy rzeczywistym zastosowaniu sprawdzić aktualne specyfikacje i właściwe wytyczne; niezależna recenzja kliniczna otwarta.

2. Arbelo E i wsp. 2023 ESC Guidelines for the management of cardiomyopathies. Eur Heart J. 2023;44:3503–3626. [Wytyczne, rozdział 6.8](https://academic.oup.com/eurheartj/article/44/37/3503/7246608), DOI 10.1093/eurheartj/ehad194. Odczyt 31.12.2026, EN; parafraza autorska; scenariusze syntetyczne. Sprawdzić aktualizacje przed użyciem.

3. Van Gelder IC, Rienstra M, Bunting KV i wsp. 2024 ESC Guidelines for the management of atrial fibrillation developed in collaboration with EACTS. Eur Heart J. 2024;45:3314–3414. [Wytyczne, rozdziały 3.2 i 10](https://academic.oup.com/eurheartj/article/45/36/3314/7738779), DOI 10.1093/eurheartj/ehae176. EN, odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne. Sprawdzić aktualizacje przed użyciem.

4. Perez MV, Mahaffey KW, Hedlin H i wsp. Large-Scale Assessment of a Smartwatch to Identify Atrial Fibrillation. N Engl J Med. 2019;381:1909–1917. [PMID 31722151](https://pubmed.ncbi.nlm.nih.gov/31722151/), DOI 10.1056/NEJMoa1901183. Odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne. Recenzja kliniczna otwarta.

5. Lubitz SA i wsp. Detection of Atrial Fibrillation in a Large Population Using Wearable Devices: The Fitbit Heart Study. Circulation. 2022;146:1415–1424. [PMID 36148649](https://pubmed.ncbi.nlm.nih.gov/36148649/). EN, odczyt 31.12.2026. Parafraza autorska; ćwiczenia dokumentacyjne, nie instrukcja kliniczna.

6. Wasserlauf J i wsp. Accuracy of the Apple watch for detection of AF: A multicenter experience. J Cardiovasc Electrophysiol. 2023;34:1103–1107. [PMID 36942773](https://pubmed.ncbi.nlm.nih.gov/36942773/), DOI 10.1111/jce.15892. EN, odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne. Recenzja kliniczna otwarta.

7. Lubitz SA, McConnell MV, Selvaggi C i wsp. Wearable Irregular Heart Rhythm Detection Recurrences and Electrocardiographic Atrial Fibrillation Confirmation: The Fitbit Heart Study. Circ Arrhythm Electrophysiol. 2025;18(7):e013565. [PMID 40557492](https://pubmed.ncbi.nlm.nih.gov/40557492/), DOI 10.1161/CIRCEP.124.013565. EN, odczyt 01.01.2027. Parafraza autorska; scenariusze syntetyczne. Bez rekomendacji czasu monitorowania.

8. Bazan V, Cediel G, Llibre C i wsp. Contemporary Yield of 24-hour Holter Monitoring: Role of Inter-Atrial Block Recognition. J Atr Fibrillation. 2019;12(2):2225. [PMID 32002114](https://pubmed.ncbi.nlm.nih.gov/32002114/), DOI 10.4022/jafib.2225. EN, odczyt 01.01.2027. Parafraza autorska; scenariusze syntetyczne. Bez zaleceń diagnostycznych.

9. Sulfi S, Balami D, Sekhri N i wsp. Limited clinical utility of Holter monitoring in patients with palpitations or altered consciousness: analysis of 8973 recordings in 7394 patients. Ann Noninvasive Electrocardiol. 2008;13(1):39–43. [Pełny tekst](https://pmc.ncbi.nlm.nih.gov/articles/PMC6932525/), DOI 10.1111/j.1542-474X.2007.00199.x. EN, odczyt 01.01.2027. Parafraza autorska; scenariusze syntetyczne. Bez zaleceń diagnostycznych.

10. Kühne M, Schaer B, Moulay N, Sticherling C, Osswald S. Holter monitoring for syncope: diagnostic yield in different patient groups and impact on device implantation. QJM. 2007;100(12):771–777. [PMID 18089543](https://pubmed.ncbi.nlm.nih.gov/18089543/), DOI 10.1093/qjmed/hcm104. EN, odczyt 01.01.2027. Parafraza autorska; scenariusze syntetyczne. Bez zaleceń diagnostycznych.

11. Benabbas R, Zehtabchi S, Wakai A i wsp. Cardiac Biomarkers, Echocardiography, and Outpatient Cardiac Monitoring for Evaluation of Emergency Department Patients With Syncope: A Systematic Review and Analysis of Direct Evidence for SAEM GRACE. Acad Emerg Med. 2026;33(2):e70175. [PMID 41201260](https://pubmed.ncbi.nlm.nih.gov/41201260/), DOI 10.1111/acem.70175. EN, odczyt 01.01.2027. Parafraza autorska; scenariusze syntetyczne. Bez zaleceń diagnostycznych.
