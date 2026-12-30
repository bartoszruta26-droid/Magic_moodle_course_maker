# 7.3. Badanie otoczenia — pracownia porównywalności obrzęku

> Uzupełnienie do istniejącego [rozdziału](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/0c0bf3ff7ef2df015cbfa73eb09dc13ff2108698/courses/12-badanie-dermatologiczne/modul-07/07-03/rozdzial.md) i [pracowni](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/0c0bf3ff7ef2df015cbfa73eb09dc13ff2108698/courses/12-badanie-dermatologiczne/modul-07/07-03/praktyka.md) na main. Nie zastępuje ich. Szkic dydaktyczny do recenzji klinicznej; pracujemy wyłącznie na fikcyjnych danych i opisach, bez badania uczestników.

## 1. Cel

W rozdziale należy odróżniać opis widocznej zmiany skóry, jej otoczenia, relację o dolegliwościach i dodatkowe wyniki pomiarowe. Kursant rozpoznaje, że porównanie wymaga zgodności rodzaju wielkości, obszaru, metody oraz czasu. Wielkość obwodu lub objętości nie jest automatycznie miarą ilości płynu chłonnego ani rozpoznaniem przyczyny obrzęku.

## 2. Metody i granice danych

Heroes i wsp. [1] oceniali właściwości metod pomiaru u 47 osób z obrzękiem limfatycznym kończyn dolnych oraz 30 zdrowych osób kontrolnych. Dwoje oceniających przeprowadziło wielokrotne pomiary, a 50 uczestników oceniono ponownie po dwóch tygodniach. Autorzy raportowali różną powtarzalność poszczególnych wielkości; całkowite objętości były w ich projekcie bardziej wiarygodne niż obliczane różnice między kończynami. Wynik nie stanowi dowodu, że jedna metoda jest najlepsza dla wszystkich populacji, ani podstawy do samodzielnego postępowania klinicznego.

W przeglądzie systematycznym [2] uwzględniono 23 publikacje dotyczące właściwości różnych sposobów oceny obrzęku kończyn dolnych, w tym wielkości objętościowych i cech tkanek. Autorzy wskazali na ograniczoną ilość danych oraz potrzebę dalszych badań trafności, czułości na zmianę i wykonalności. W dokumentacji ważna jest zgodność pytania z rodzajem miary; nie można zastąpić jednej właściwości drugą tylko dlatego, że obie dotyczą obrzęku.

| Pole | Co należy rozróżnić | Przykład braku |
|---|---|---|
| Obszar | Identyfikator regionu i strony | „Noga” bez wskazania okolicy |
| Wielkość | Obwód, objętość, różnica lub inna miara | Wartość bez jednostki |
| Źródło | Relacja, zapis pomiarowy i opis badania | Nieznane pochodzenie |
| Czas i metoda | Data, warunki i definicja porównania | Brak informacji o sposobie uzyskania |

```mermaid
flowchart TD
 A[Dwa zapisy] --> B[Obszar i wielkość]
 B --> C[Źródło i czas]
 C --> D{Porównywalne?}
 D -->|Nieustalone| E[Zachowaj wyniki osobno]
 D -->|Potwierdzone| F[Oblicz różnicę w modelu]
 E --> G[Recenzja kliniczna]
 F --> G
```

## 3. Stacja A. Praktyczne karty

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO1 | 47 osób z obrzękiem i 30 kontrolnych uznano za 77 osób z obrzękiem. | Zachowaj podgrupy. |
| BO2 | 50 osób ponownie ocenionych nazwano całą próbą. | Rozróżnij etapy i liczebności. |
| BO3 | Obwód i objętość połączono w jedną kolumnę. | Rozdziel wielkości i jednostki. |
| BO4 | Równe objętości dwóch kończyn uznano za dowód braku problemu obustronnego. | Nie rozstrzygaj klinicznie na podstawie samej różnicy stron. |
| BO5 | Brak wcześniejszej metody zastąpiono domysłem. | Pozostaw zakres porównania niepotwierdzony. |
| BO6 | Formularz ma opóźniać pomoc przy realnym nagłym zagrożeniu. | Natychmiast wezwać 112/999. |

## 4. Stacja B. Różnice przy zmianach obustronnych

W abstrakcyjnym modelu A i B mają po 100 umownych jednostek w pierwszym zapisie, po 110 w drugim. Różnica między A i B nadal wynosi zero; każda wartość wzrosła o dziesięć. Nie jest to przykład danych pacjenta ani kliniczny próg. Porównaj drugi wariant, w którym A ma 110, B 100. Zmiana A jest taka sama, różnica stron już inna. Zapisz te wielkości osobno i uzasadnij, dlaczego samo porównanie stron nie informuje o wszystkich zmianach.

## 5. H5P i rubryka

[H5P: cztery pola porównywalności obrzęku](porownywalnosc_obrzeku.h5p) — klikalna infografika, wybór etapów, animacja GIF, trzy decyzje i indywidualne objaśnienia. Alternatywa tekstowa: BO1–BO6 i stacja B. Pakiet content-only wymaga sprawdzenia bibliotek, renderowania oraz dostępności w Moodle. Rubryka obejmuje jednostkę, zakres, źródło, rachunek i niepewność. Nie wykonujemy pomiarów, ucisków ani prób na uczestnikach; decyzja o realnym postępowaniu klinicznym należy do właściwych specjalistów.

## 6. Stacja C. Wysoka zgodność statystyczna a różnica pomiędzy zapisami

Jönsson i wsp. [3] porównali trzy sposoby wyliczania objętości kończyny dolnej u 42 osób z jednostronnym lub obustronnym obrzękiem limfatycznym. Oceny powtórzono po dwóch tygodniach. W dwóch porównaniach metod współczynnik ICC był bardzo wysoki (0,999 i 0,998), lecz granice zgodności wynosiły odpowiednio od −117 do 62 ml oraz od −236 do 132 ml. Współczynniki bliskie sobie nie wyrażają identyczności wartości pomiarowych. Szerokość przedziału granic zgodności i kierunek różnicy pomagają zrozumieć rozbieżności, ale ich kliniczne znaczenie wymaga oceny stosownej do celu, populacji i metody. Nie stosujemy podanych liczb do decyzji o leczeniu i nie odtwarzamy protokołu pomiarowego.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO7 | ICC 0,999 nazwano identycznością wszystkich par. | Wysoki ICC nie wyklucza różnic liczbowych. |
| BO8 | Granice zgodności nazwano zakresem prawidłowej objętości. | To zakres różnic między metodami w badaniu. |
| BO9 | 42 osoby nazwano 42 niezależnymi jednostkami w każdym porównaniu bez sprawdzenia. | Zachowaj strukturę powtórzeń i jednostki. |
| BO10 | Dwa tygodnie uznano za zalecany termin kontroli u każdej osoby. | To odstęp badawczy, nie zalecenie. |
| BO11 | Metody zmieniono bez oznaczenia w historii dokumentacji. | Zapisz metodę, wersję i ograniczenie porównania. |
| BO12 | Uzupełnianie danych opóźnia pomoc w nagłym zagrożeniu. | Natychmiast wezwać 112/999. |

Oblicz rozpiętość dwóch raportowanych przedziałów: 62 − (−117) = 179 ml; 132 − (−236) = 368 ml. Nie są to progi indywidualnej zmiany ani dowód skuteczności terapii. Przygotuj dwie fikcyjne metryki z jawnie różnymi metodami i nie łącz ich bez potwierdzenia. H5P pozostaje powiązany.

## 7. Stacja D. Powtarzalność różnych cech a zakres populacji

Jönsson i wsp. [4] badali powtarzalność oszacowań objętości kończyn dolnych oraz lokalnej zawartości wody w tkankach u 33 zdrowych kobiet i 28 zdrowych mężczyzn, ocenianych dwukrotnie. Dla objętości raportowano ICC 0,99 oraz względny błąd standardowy pomiaru (SEM%) 1,1–1,3%. Dla drugiej wielkości powtarzalność i błędy zależały od badanego obszaru. Wyniki dotyczą zdrowej grupy, określonych metod oraz warunków projektu. Nie należy przenosić ich wprost na osoby z chorobą ani uznawać SEM% za odsetek błędnie rozpoznanych przypadków. Powtarzalność nie jest tożsama z trafnością; wartości opisujące lokalną cechę tkanki i objętość całej kończyny są odrębne.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO13 | 61 zdrowych ochotników nazwano 61 osobami z obrzękiem. | Zachowaj populację badania. |
| BO14 | 1,1% SEM nazwano odsetkiem błędnych rozpoznań. | To względny błąd pomiarowy. |
| BO15 | Wysoki ICC uznano za potwierdzenie prawdziwej przyczyny zmiany. | Powtarzalność nie rozstrzyga etiologii. |
| BO16 | Wynik lokalny uśredniono z objętością kończyny bez podstawy. | Zachowaj osobne wielkości i jednostki. |
| BO17 | Różnicę między grupami przedstawiono jako normę każdego człowieka. | Nie wyznaczaj indywidualnych norm. |
| BO18 | Analiza wartości ma opóźniać pilną pomoc. | W realnym zagrożeniu natychmiast wezwać 112/999. |

33 + 28 = 61. W fikcyjnym rejestrze oznacz populację, obszar, cechę i miarę niepewności. Nie wykonujemy żadnych pomiarów na uczestnikach ani nie symulujemy dobierania terapii. H5P pozostaje powiązany.

## 8. Stacja E. Uzupełniające się dane nie muszą być zamienne

Heroes i wsp. [5] badali dwie metody opisu lokalnej zawartości wody w tkankach u 47 osób z obrzękiem limfatycznym kończyn dolnych oraz 30 zdrowych osób kontrolnych. Ponowną oceną objęto odpowiednio 29 i 21 osób. W badaniu cechy powtarzalności zależały od metody, obszaru i rodzaju porównania. Związek między dwiema metodami w analizowanych warunkach wahał się od zerowego do umiarkowanego; autorzy nie rekomendowali ich zamiennego stosowania. Nie oznacza to, że jeden zapis zawsze jest poprawny, drugi zaś błędny. Każdy zachowuje właściwy zakres informacji i ograniczenia.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO19 | 29 i 21 ponownie ocenionych nazwano dodatkowymi uczestnikami. | To część wyjściowych grup. |
| BO20 | Wyniki dwóch różnych metod wpisano do jednej kolumny. | Zachowaj nazwy metod i skale. |
| BO21 | Słaby związek uznano za dowód braku problemu zdrowotnego. | Statystyka porównania nie określa stanu konkretnej osoby. |
| BO22 | Wartość lokalną potraktowano jako pomiar całej kończyny. | Rozdziel zakres i jednostkę obserwacji. |
| BO23 | Powtarzalność zastąpiła dowód trafności klinicznej. | To odrębne właściwości pomiarowe. |
| BO24 | W realnym zagrożeniu oczekuje się na wyjaśnienie rozbieżności. | Natychmiast wezwać 112/999. |

47 + 30 = 77, a 29 + 21 = 50; 50/77 ≈ 64,9% opisuje udział ponownie ocenionych osób. Nie jest to wskaźnik skuteczności metody. W fikcyjnym formularzu zachowaj osobne metryki obu metod bez ustalania progów lub planowania zabiegu. H5P pozostaje powiązany.


## 9. Stacja F. Błąd pomiarowy w różnych jednostkach

Salim i wsp. [6] porównali powtarzalność czterech metod nieobrazowych w grupie 51 osób dorosłych z obrzękiem limfatycznym kończyn dolnych, przy udziale dwóch fizjoterapeutów. Trzy metody uzyskały ICC(2,1) co najmniej 0,900, lecz wartości błędu bezwzględnego i jego jednostki nie były jednakowe. Dwie metody objętościowe opisano w mililitrach, inne metody w jednostkach indeksu lub jako udział określonej cechy tkanki. Wysoka względna powtarzalność nie pozwala zastąpić jednej wielkości drugą. Wartości SRD w tym projekcie dotyczą niepewności pomiaru, nie progu rozpoznania ani kryterium klinicznej poprawy u każdej osoby.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO25 | Cztery metody nazwano czterema niezależnymi grupami osób. | Rozróżnij metody i uczestników. |
| BO26 | ICC 0,900 uznano za 90% czułości rozpoznania. | To różne miary. |
| BO27 | Błąd w ml zestawiono bezpośrednio z błędem indeksowym. | Zachowaj wymiar i zakres. |
| BO28 | SRD przedstawiono jako kliniczny próg choroby. | Rozróżnij błąd pomiaru i ocenę zdrowia. |
| BO29 | Średni wynik przypisano każdemu obszarowi ciała. | Wskaż lokalizację i warunki projektu. |
| BO30 | W nagłym zagrożeniu oczekuje się na obliczenie wskaźnika. | Natychmiast wezwać 112/999. |

**Ćwiczenie:** w fikcyjnych danych 0,25 l odpowiada 250 ml; liczby wyrażonej w jednostkach indeksowych nie można automatycznie przeliczyć na objętość. Przygotuj metrykę rozróżniającą jednostkę, zakres i typ niepewności, bez przeprowadzania pomiaru. H5P pozostaje powiązany.


## 10. Stacja G. Nazwa wielkości objętościowej i jej odniesienie

W przeglądzie narracyjnym [7] rozróżniono objętość zewnętrzną kończyny, różnicę między kończynami, względną różnicę, objętość segmentu i zmianę w czasie. Autorzy wskazali konieczność jawnych granic anatomicznych i wartości odniesienia; przegląd nie obejmował metaanalizy ani formalnej oceny ryzyka błędu poszczególnych badań. Zewnętrzna objętość kończyny nie jest bezpośrednio objętością płynu limfatycznego ani pomiarem funkcji układu limfatycznego. W kursie ćwiczymy jedynie nazywanie już przedstawionych wielkości, bez dokonywania pomiarów i interpretowania stanu zdrowia.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO31 | Objętość segmentu nazwano objętością całej kończyny. | Zachowaj granice opisanego obszaru. |
| BO32 | Względną różnicę zapisano w mililitrach. | Zachowaj definicję i właściwą jednostkę. |
| BO33 | Zewnętrzną objętość utożsamiono z ilością limfy. | Są to odrębne właściwości. |
| BO34 | Przegląd narracyjny nazwano metaanalizą. | Sprawdź sposób syntezy i ograniczenia. |
| BO35 | Dwie wartości mają różne obszary odniesienia, lecz zestawiono je jako trend. | Nie wnioskuj o zmianie bez porównywalności. |
| BO36 | W realnym zagrożeniu oczekuje się na ustalenie jednostki. | Niezwłocznie wezwać 112/999. |

**Warsztat:** opracuj metrykę fikcyjnych danych: nazwa wielkości, obszar odniesienia, jednostka, data i informacja o błędzie. Nie zamieniaj indeksu na objętość, nie wyznaczaj progów rozpoznania. H5P pozostaje powiązany.

## 11. Stacja H. Infografika: trzy różne zakresy

![Trzy karty fikcyjnych danych: całość 2,4 l, segment 0,7 l i indeks 5](porownywalnosc_zakresow.svg)

*Rycina autorska, wartości całkowicie syntetyczne. Inspiracja pojęć: przegląd [7], bez reprodukcji rycin publikacji.*

Alternatywa tekstowa: A określa objętość zewnętrzną całego fikcyjnego obszaru, B objętość jego segmentu, C wartość indeksową bez jednostki objętości. Układ kart nie stanowi osi czasu. Wartości A i B można wyrazić w ml, lecz nie wolno obliczać między nimi zmiany w czasie. C nie jest objętością.

| Karta | Pytanie | Odpowiedź wzorcowa |
|---|---|---|
| BO37 | Ile ml oznacza 2,4 l? | 2400 ml. |
| BO38 | Ile ml oznacza 0,7 l? | 700 ml. |
| BO39 | Czy A i B wykazują zmniejszenie obrzęku? | Nie, opisują inne granice obszaru. |
| BO40 | Czy indeks 5 można zapisać jako 5 ml? | Nie, bezpodstawna zmiana jednostki. |
| BO41 | Czy rysunek przedstawia kliniczny pomiar anatomii? | Nie, jest schematem pojęciowym. |
| BO42 | Czy z A można wnioskować o objętości limfy? | Nie, to inna właściwość. |

Opracuj nowy opis z jawnie rozdzielonymi nazwami i jednostkami. Nie wykonujemy pomiarów, nie interpretujemy realnych wartości ani nie dobieramy terapii. H5P pozostaje powiązany.

## 12. Stacja I. Narzędzie badane a metoda odniesienia

Przegląd systematyczny Buitenhuis i wsp. [8] obejmował 44 publikacje dotyczące oceny obrzęku tkanek miękkich. Wyróżniono 14 narzędzi badanych i dziewięć rodzajów narzędzi lub kryteriów pełniących funkcję odniesienia. Autorzy ocenili trafność i jakość dowodów, a nie tylko wartości poszczególnych wskaźników. Nie wskazali jednej uniwersalnej metody referencyjnej. Różnice w sposobach odniesienia utrudniają proste zestawienie rezultatów badań i nie można z nich wyprowadzić samodzielnej kwalifikacji pacjenta do leczenia.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO43 | 44 prace nazwano 44 osobami. | Publikacja nie jest jednostką obserwacji pacjenta. |
| BO44 | 14 metod badanych i dziewięć referencji dodano jako 23 unikalne metody. | Nieustalony stopień nakładania kategorii. |
| BO45 | Bardzo wysoki wskaźnik trafności uznano za wysoką pewność dowodów. | Rozdziel wartość wskaźnika i ocenę jakości badań. |
| BO46 | Jedną referencję potraktowano jako bezbłędną we wszystkich kontekstach. | Sprawdź zakres i ograniczenia odniesienia. |
| BO47 | Wynik trafności utożsamiono z powtarzalnością. | Inne właściwości pomiarowe. |
| BO48 | Wynik opublikowanej analizy uznano za podstawę samodzielnej terapii. | To omówienie metodyki, nie zalecenie. |

**Ćwiczenie:** przygotuj tabelę trzech fikcyjnych artykułów: właściwość badana, narzędzie, metoda odniesienia i ograniczenie. Wskaż parę artykułów, której nie można bezpośrednio porównać, i uzasadnij dlaczego. Nie wykonujemy pomiarów, nie interpretujemy wyników osób ani nie ustalamy progów. H5P pozostaje powiązany.


## 13. Stacja J. Definicja zmiany ustalona przed analizą

W przeglądzie Sierla, Dylke i Kilbreath [9] dotyczącym oceny obrzęku limfatycznego górnej części ciała wybrano 55 prac. W 21 z nich próg zmiany został zdefiniowany przed analizą, a w tej grupie opisano 20 różnych progów. Autorzy wskazali na niejednorodne sposoby pomiaru, analizy oraz raportowania i potrzebę badań dotyczących minimalnej istotnej różnicy. Nie istnieje więc podstawa, by z samej liczby opublikowanych progów wyprowadzać jeden obowiązujący indywidualnie próg działania. W ćwiczeniu nie przytaczamy ani nie stosujemy progów klinicznych.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO49 | 55 prac opisano jako 55 osób. | Odróżnij jednostkę przeglądu od uczestnika. |
| BO50 | 20 progów nazwano 20 niezależnymi badaniami. | Zachowaj jednostkę wartości progu. |
| BO51 | Brak informacji o ustaleniu progu uznano za dowód braku zmiany. | Nieustalona metoda analizy nie rozstrzyga stanu zdrowia. |
| BO52 | Kryterium wybrane po poznaniu wyników opisano jako ustalone z góry. | Rozróżnij czas zdefiniowania i czas analizy. |
| BO53 | Zmianę przekraczającą błąd pomiaru uznano za korzyść ważną dla osoby. | To różne pojęcia. |
| BO54 | Wyniki dla górnej części ciała przeniesiono bezpośrednio na kończyny dolne. | Zachowaj zakres populacji i badania. |

**Ćwiczenie:** 21/55 ≈ 38,2%; to udział prac, w których opisano ustalone z góry kryterium, nie wynik terapii. Przygotuj metrykę trzech abstrakcyjnych badań: właściwość, jednostka, kryterium analizy i czas jego ustalenia. H5P pozostaje powiązany.


## 14. Stacja K. Wspólny zbiór danych i jego wersja

W dwurundowym zmodyfikowanym badaniu Delphi Sierla i wsp. [10] przedstawiono listę potencjalnych elementów wspólnego zbioru danych do oceny obrzęku limfatycznego kończyny górnej grupie 70 ekspertów. Po drugiej rundzie potwierdzono zestaw podstawowy, a liczba określeń zmian obserwowanych i wyczuwanych palpacyjnie została ograniczona z 42 do 20. Preferencje ekspertów dotyczące wykresów obejmowały objętość kończyny oraz procentową różnicę między kończynami. Nie oznacza to, że zbiór został zwalidowany jako uniwersalny algorytm diagnostyczny ani że można go bezpośrednio przenieść na obrzęk o dowolnym pochodzeniu.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO55 | Liczbę zaproszonych ekspertów uznano za liczbę odpowiedzi w każdej rundzie. | Zachowaj rzeczywiste mianowniki. |
| BO56 | Zmianę 42→20 nazwano poprawą stanu zdrowia. | Dotyczy słownika opisu, nie efektu opieki. |
| BO57 | Preferowany wykres uznano za zwalidowaną metodę diagnozy. | Rozdziel prezentację, pomiar i trafność. |
| BO58 | Dane o kończynie górnej przeniesiono na każdy obszar. | Zachowaj zakres konsensusu. |
| BO59 | Zmianę wersji nazewnictwa zapisano jako zmianę tkanki. | Odróżnij zmiany słownika i obserwacji. |
| BO60 | Brak wartości nazwano brakiem obrzęku. | Zachowaj niewiadomą. |

**Ćwiczenie:** oblicz redukcję liczby określeń: 22 pozycje, czyli około 52,4% pierwotnej listy. Zapisz sposób odróżniania wersji słownika od wersji rekordu. Dane są ćwiczeniowe; nie przeprowadzamy pomiarów, nie interpretujemy objawów osób i nie ustalamy leczenia. H5P pozostaje powiązany.

## 15. Stacja L. Domena wyniku a metoda jego mierzenia

Doubblestein i wsp. [11] opisali dwuetapowe uzgadnianie podstawowego zbioru domen wyników dotyczących obrzęku limfatycznego związanego z rakiem piersi. W pierwszej ankiecie uczestniczyło 78 ekspertów, w drugiej 33. W zbiorze końcowym znalazło się 12 domen, z uwzględnieniem ograniczeń czasu i zasobów. Obejmowały one odrębne właściwości, między innymi objętość, ból, funkcjonowanie i jakość życia zgłaszane przez osobę. Uzgodnienie zakresu tego, co warto obserwować, nie oznacza jeszcze walidacji każdej metody oraz nie potwierdza, że wszystkie osoby wymagają tych samych pomiarów. Nie przenosimy zestawu na obrzęki o innym pochodzeniu.

| Karta | Materiał modelowy | Odpowiedź wzorcowa |
|---|---|---|
| BO61 | 12 domen opisano jako 12 urządzeń pomiarowych. | Domena i instrument to różne pojęcia. |
| BO62 | Liczby respondentów obu rund zsumowano jako niezależne osoby. | Wskaż potencjalne nakładanie się prób. |
| BO63 | Konsensus ekspertów nazwano dowodem czułości metody. | Rozdziel uzgodnienie i walidację. |
| BO64 | Objętością zastąpiono ocenę jakości życia. | Zachowaj odrębne właściwości. |
| BO65 | Brak danych o zmęczeniu przyjęto jako brak zmęczenia. | Pozostaw niewiadomą. |
| BO66 | Wybrany zestaw uznano za instrukcję samodzielnego leczenia. | To materiał o raportowaniu, nie terapia. |

**Ćwiczenie:** zapisz 33/78 ≈ 42,3% jako stosunek liczebności rund, nie jako potwierdzony odsetek tych samych osób bez weryfikacji powiązania rekordów. Przygotuj tabelę fikcyjnych wyników: trzy domeny, źródło, jednostka lub forma opisu, czas i status dostępności. Nie wykonujemy badań osób, nie interpretujemy indywidualnych wartości. H5P pozostaje powiązany.

## Źródła

1. Heroes AK i wsp. Reliability, concurrent validity, and clinical feasibility of measurement methods determining volume in patients with lower limb lymphedema and healthy controls. Disabil Rehabil. 2025. [PMID 38975645](https://pubmed.ncbi.nlm.nih.gov/38975645/), doi:10.1080/09638288.2024.2374482.
2. Clinimetric properties of clinical objective measurement methods for screening, diagnosis, and/or evaluation of lower limb lymphoedema: a systematic review with narrative synthesis of results. [PMID 39949107](https://pubmed.ncbi.nlm.nih.gov/39949107/).

3. Jönsson C i wsp. Circumferential Measurements to Calculate Lower Limb Volume in Persons with Lymphedema: What Segment Length Is to Be Recommended? Lymphat Res Biol. 2023;21(3):275–282. [PMID 36449394](https://pubmed.ncbi.nlm.nih.gov/36449394/), doi:10.1089/lrb.2022.0032.

4. Jönsson C i wsp. Test-Retest Reliability of Volume and Local Tissue Water Measurements in Lower Limbs of Healthy Women and Men. Lymphat Res Biol. 2020;18(3):261–269. [PMID 31697608](https://pubmed.ncbi.nlm.nih.gov/31697608/), doi:10.1089/lrb.2019.0044. EN, abstrakt odczytano 30.12.2026.

5. Heroes AK, Devoogdt N, Damstra RJ i wsp. Reliability, concurrent validity and clinical feasibility of measurement methods determining local tissue water in patients with lower limb lymphedema and healthy controls. Disabil Rehabil. 2025;47(9):2399–2425. [PMID 39473191](https://pubmed.ncbi.nlm.nih.gov/39473191/), doi:10.1080/09638288.2024.2419958. EN; odsyłacz do abstraktu, odczyt 30.12.2026.

6. Salim D, Bučan A, Wittenkamp MC i wsp. Lower limb lymphedema: reliability of four non-imaging measurement modalities. Disabil Rehabil. 2026; publikacja online. [PMID 42989851](https://pubmed.ncbi.nlm.nih.gov/42989851/), doi:10.1080/09638288.2026.2758361. EN; odsyłacz do abstraktu, odczyt 30.12.2026.

7. A Focused Narrative Review of Objective Limb Volume Assessment in Lymphedema. [PMID 43192851](https://pubmed.ncbi.nlm.nih.gov/43192851/), EN, abstrakt odczytano 30.12.2026.

8. Buitenhuis MB, Gane EM, Hidding JT i wsp. The diagnostic accuracy of soft tissue oedema measurements: a systematic review and best-evidence synthesis. Support Care Cancer. 2026;34(3). [PMID 41781791](https://pubmed.ncbi.nlm.nih.gov/41781791/), doi:10.1007/s00520-026-10373-y. EN, abstrakt odczytano 30.12.2026.

9. Sierla R, Dylke ES, Kilbreath S. A Systematic Review of the Outcomes Used to Assess Upper Body Lymphedema. Cancer Invest. 2018;36(8):458–473. [PMID 30289283](https://pubmed.ncbi.nlm.nih.gov/30289283/), doi:10.1080/07357907.2018.1517362. EN, abstrakt odczytano 30.12.2026.

10. Sierla R, Dylke E, Poon S, Shaw T, Kilbreath S. Attaining consensus on a core dataset for upper limb lymphoedema using the Delphi method: A foundational step in creating a clinical support system. Health Inf Manag. 2025;54(1):64–72. [PMID 37653585](https://pubmed.ncbi.nlm.nih.gov/37653585/), DOI 10.1177/18333583231188396. EN, abstrakt odczytano 30.12.2026.

11. Doubblestein D, Koehler L, Anderson E i wsp. Development of a core outcome set for breast cancer-related lymphedema: a Delphi study. Breast Cancer Res Treat. 2024;205(2):359–370. [PMID 38424364](https://pubmed.ncbi.nlm.nih.gov/38424364/), DOI 10.1007/s10549-024-07262-5. EN, abstrakt odczytano 30.12.2026.

Streszczenia EN odczytano 30.12.2026; odsyłacze bez reprodukcji procedur i rycin. Recenzja kliniczna otwarta.
