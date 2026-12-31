# 6.6. Różnicowanie bólu — pracownia porównywania opisów

> Materiał dodatkowy do pracy na fikcyjnych rekordach; nie jest narzędziem diagnostycznym, nie służy do oceniania uczestników ani przeprowadzania prób prowokacyjnych czy leczenia. W razie rzeczywistego nagłego zagrożenia życia lub zdrowia należy uzyskać pomoc (112/999), nie kończyć zadania dydaktycznego.

Punkt odniesienia: [oryginalny rozdział 6.6](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/blob/edd6d0a80f1b207ce9b2d621a3c278ea4dd9677d/courses/11-badanie-reumatologiczne/6_6_roznicowanie_bolu.md). Pracownia stanowi odrębne uzupełnienie teorii, bez ingerencji w jej treść.

## 1. Cztery pola, które nie zastępują diagnozy

Nie każdy zapis o nasileniu bólu opisuje jego rozmieszczenie, wpływ na funkcję lub mechanizm biologiczny. Jeżeli ktoś wskazuje miejsce dolegliwości na schemacie, informacja dotyczy jego doświadczenia, a nie automatycznie lokalizacji uszkodzenia. Z kolei podobna powierzchnia dwóch oznaczeń nie gwarantuje, że dotyczą tej samej okolicy. Na tym polega różnica między ilościowym podsumowaniem a porównaniem przestrzennym. Dwie osoby mogą też opisywać to samo ograniczenie innymi słowami. Rzetelna dokumentacja zachowuje ich własne relacje i odróżnia je od wniosków specjalisty.

![Cztery pola opisu bólu: obszar, czas, funkcja, niepewność](media/06_06_cztery_pola_opisu_bolu.svg)

| Pole | Treść zapisu | Ograniczenie |
|---|---|---|
| Obszar | Schemat, strona, zakres relacji | Nie określa samodzielnie źródła bólu. |
| Czas | Okres, data zmiany, data zapisu | Data konsultacji nie zawsze oznacza początek. |
| Funkcja | Zgłoszona trudność lub udokumentowane wykonanie czynności | Nie jest bezpośrednią miarą uszkodzenia. |
| Niepewność | Pochodzenie, nieporównywalność, brak danych | Niewiadome nie oznacza normy. |

```mermaid
flowchart TD
 A[Fikcyjny opis] --> B[Obszar i czas]
 B --> C[Funkcja i zrodlo]
 C --> D{Porownywalnosc?}
 D -->|Tak w danym zakresie| E[Opis roznicy]
 D -->|Nie albo brak danych| F[Zapis ograniczenia]
 E --> G[Ocena specjalisty]
 F --> G
```

Alternatywa tekstowa: wybierz źródło, obszar i czas, następnie funkcję oraz niepewność. Porównuj wyłącznie równoważne dane, a pozostałe wyjaśnij z uprawnionym zespołem.

## 2. Stacja A — powierzchnia i zgodność obszarów

Badanie porównujące rysunki bólu z listami okolic anatomicznych [1] objęło 20 ochotników z przewlekłym bólem mięśniowo-szkieletowym. Odnotowano korelację Spearmana 0,823 dla rozległości bólu, natomiast średni wskaźnik Jaccarda dla lokalizacji wynosił 0,54. To różne właściwości pomiarowe: związek miar rozległości i nakładanie się oznaczonych obszarów. Wyniki nie uzasadniają zamiennego stosowania obu instrumentów do identyfikowania lokalizacji.

**Ćwiczenie na siatkach umownych:** A = {1, 2, 3, 4}; B = {3, 4, 5, 6}. Oba opisy zawierają po cztery pola. Część wspólna to dwa pola, suma zbiorów sześć; Jaccard = 2/6 ≈ 0,33. Nie są to dane anatomiczne ani kliniczne. Wyjaśnij, dlaczego identyczna liczebność nie oznacza zgodnej lokalizacji. Partner odtwarza obliczenia bez znajomości etykiety źródła.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB1 | Korelację 0,823 nazwano 82,3% trafnych rozpoznań. | Rozdziel miarę związku i trafność. |
| RB2 | Wskaźnik Jaccarda uznano za odsetek poprawy klinicznej. | Przywróć znaczenie nakładania. |
| RB3 | 20 osób nazwano liczbą regionów. | Zachowaj jednostkę analizy. |
| RB4 | Opisy o tej samej liczebności uznano za identyczne. | Sprawdź część wspólną. |
| RB5 | Jeden brakujący opis zastąpiono domysłem. | Oznacz brak. |
| RB6 | Wynik ćwiczenia nazwano rozpoznaniem. | Pozostaw interpretację kliniczną właściwemu specjaliście. |

## 3. Stacja B — opis przestrzenny i ograniczenie funkcji

W duńskim badaniu [2] przeanalizowano cyfrowe rysunki dolegliwości 15 345 pacjentów z przewlekłym bólem dolnego odcinka pleców. Większa rozległość obszarów była powiązana m.in. z nasileniem bólu kończyny dolnej, czasem trwania i ograniczeniem sprawności. Zależności obserwacyjne nie pozwalają przypisać pojedynczemu pacjentowi przyczyny dolegliwości ani rozpoznać stanu jego psychiki na podstawie rysunku. Nie odtwarzamy rysunków pacjentów, nie stosujemy pomiaru na osobach.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB7 | Obserwacyjną zależność nazwano dowodem przyczynowym. | Zachowaj ograniczenie projektu. |
| RB8 | Rozległość obrazu uznano za bezpośrednią miarę sprawności. | Rozdziel domeny danych. |
| RB9 | Wynik z poradni bólu pleców przypisano każdej chorobie reumatologicznej. | Ustal populację. |
| RB10 | Duży zaznaczony obszar nazwano dowodem zaburzenia psychicznego. | Nie oceniaj osoby z obrazu. |
| RB11 | Zmianę daty zapisu uznano za zmianę stanu. | Zapisz oba zdarzenia. |
| RB12 | Brak kompletności ma opóźniać pomoc w nagłym zagrożeniu. | Nie opóźniaj właściwej pomocy. |

**Ćwiczenie:** porównaj dwa fikcyjne opisy: X podaje dłuższy okres dolegliwości, Y większe ograniczenie codziennej czynności. Bez dodatkowych danych nie ustalaj wspólnego rankingu ani rozpoznania. Przygotuj neutralne przekazanie z czterech pól: relacja, czas, funkcja, niewiadome.

## 3.1. Stacja C — grupowanie objawów a potwierdzenie mechanizmu

Bittencourt i wsp. [3] w badaniu przekrojowym 308 osób z bólem mięśniowo-szkieletowym analizowali charakterystyki dolegliwości w trzech grupach wyłonionych przy użyciu kwestionariusza painDETECT. 173 osoby znalazły się w kategorii opisywanej jako ból nocyceptywny, 69 w niejednoznacznej, a 66 w kategorii objawów podobnych do neuropatycznych. Grupy różniły się wybranymi cechami bólu i funkcji; wyniki modulacji bólu nie wykazały istotnych różnic w tym zestawieniu. Klasyfikacja przesiewowa nie jest jednoznacznym potwierdzeniem biologicznego mechanizmu ani podstawą do doboru leczenia. Nie kopiujemy kwestionariusza i nie ustalamy progów.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB13 | 66 osób nazwano potwierdzonymi przypadkami neuropatii. | Zachowaj status kategorii badawczej. |
| RB14 | Kategorię niejednoznaczną usunięto z mianownika. | Uzasadnij każde wyłączenie. |
| RB15 | Różnicę w natężeniu nazwano dowodem przyczynowym. | Zachowaj ograniczenie projektu przekrojowego. |
| RB16 | Brak wykazanej różnicy w jednej mierze uznano za identyczność wszystkich wyników. | Rozdziel miary. |
| RB17 | Kwestionariusz ma zastąpić wysłuchanie osoby. | Zapisz odrębne źródła. |
| RB18 | Wynik ćwiczenia nazwano wskazaniem do terapii. | Decyzję pozostaw uprawnionemu zespołowi. |

**Ćwiczenie:** 173 + 69 + 66 = 308. Udział kategorii niejednoznacznej wynosi 69/308 ≈ 22,4%. To struktura badanej grupy, nie częstość choroby w populacji. W modelowym raporcie oznacz narzędzie, datę, zakres oraz brakujące potwierdzenie. H5P pozostaje powiązany.

## 3.2. Stacja D — zgodność klasyfikacji różnych narzędzi

Moreton i wsp. [4] badali właściwości painDETECT i S-LANSS u osób z chorobą zwyrodnieniową kolana, analizując dwie grupy (192 oraz 77 osób) o różnym zakresie zbieranych danych. Mimo związku wyników kwestionariuszy zgodność klasyfikacji była ograniczona (κ 0,33–0,46). Autorzy zaznaczyli niepewność co do przydatności narzędzi w przewidywaniu wyników leczenia. Współczynnik kappa odnosi się do zgodności, nie określa odsetka pacjentów z rozpoznanym mechanizmem ani nie dowodzi zamienności skal. W ćwiczeniu nie stosuje się tych kwestionariuszy i nie odtwarza ich pozycji.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB19 | Kappa 0,33 nazwano 33% osób z neuropatią. | Zachowaj znaczenie miary zgodności. |
| RB20 | Różniące się klasyfikacje uznano za błąd pacjenta. | Zachowaj oba wyniki, bez obwiniania. |
| RB21 | Dwie grupy miały różne procedury, lecz opisano je jako jednolitą próbę. | Wskaż zakres danych każdej grupy. |
| RB22 | Korelację utożsamiono z zgodnością kategorii. | Rozdziel miary. |
| RB23 | Wynik przypisano wszystkim chorobom reumatologicznym. | Zachowaj badaną populację. |
| RB24 | Z klasyfikacji wyprowadzono wybór leczenia. | Pozostaw decyzję uprawnionemu zespołowi. |

**Warsztat:** w 24 fikcyjnych parach zapisów 18 ma zgodne etykiety, czyli 75% surowej zgodności. Bez rozkładu poszczególnych etykiet nie ustalamy współczynnika kappa. Przygotuj opis różnic i niewiadomych z zachowaniem źródeł. Nie oceniaj osób i nie ustalaj progów. H5P pozostaje powiązany.

## 3.3. Stacja E — tłumaczenie i walidacja wersji językowej

Migliore i wsp. [5] badali włoskie adaptacje LANSS i painDETECT w grupie 100 pacjentów, dobranych z dwóch kategorii klinicznych po 50 osób. Adaptacja obejmowała m.in. porównanie przekładów przez osoby kompetentne językowo i weryfikację wersji przez ekspertów. Autorzy przedstawili odrębne oszacowania rzetelności powtórzeń (ICC odpowiednio 0,76 oraz 0,96) i zgodności z odniesieniem. Wyniki nie przesądzają o właściwościach dowolnego automatycznego tłumaczenia ani o częstości określonej kategorii bólu w populacji. W ćwiczeniu nie tłumaczymy pozycji chronionych kwestionariuszy i nie odtwarzamy procedur badawczych.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB25 | Włoska walidacja została przypisana dowolnej wersji polskiej. | Sprawdź zweryfikowaną wersję i zakres. |
| RB26 | ICC 0,96 nazwano 96% trafnych rozpoznań. | Rozdziel powtarzalność i trafność. |
| RB27 | Dwie równo dobrane grupy uznano za naturalną częstość obu stanów. | Uwzględnij sposób doboru. |
| RB28 | Przekład maszynowy nazwano adaptacją zwalidowaną. | Nie zastępuj walidacji deklaracją. |
| RB29 | Niejasne słowo zinterpretowano jako brak dolegliwości. | Zachowaj źródło i niewiadomą. |
| RB30 | Wynik ćwiczenia nazwano decyzją o leczeniu. | Pozostaw decyzję uprawnionemu zespołowi. |

**Warsztat:** zestaw dwa fikcyjne opisy codziennej trudności w odmiennych językach, bez używania kwestionariuszy. Wskaż podobne znaczenie, różnice i nieustaloną interpretację. Nie oceniaj osób z powodu różnic językowych; nie ustalaj progów. H5P pozostaje powiązany.

## 3.4. Stacja F — przegląd właściwości pomiarowych i późniejsza wytyczna

Mathieson i wsp. [6] uwzględnili 37 badań w przeglądzie właściwości kwestionariuszy przesiewowych dotyczących bólu neuropatycznego. Wiele prób pochodziło z poradni bólu, a dla adaptacji językowych zebrano zasadniczo mniej dowodów niż dla oryginalnych wersji. Poszczególne właściwości, takie jak rzetelność i trafność względem kryterium, oceniano odrębnie. W późniejszej wytycznej EAN, EFIC i NeuPSIG [7] oceniono przydatność narzędzi w ścieżce diagnostycznej, a siła rekomendacji różniła się zależnie od narzędzia. Przegląd z 2015 r. i wytyczna z 2023 r. mają inne cele, kryteria oraz moment wyszukiwania. Nie wyprowadzamy z ich porównania rankingu leczenia ani rozpoznań u konkretnych osób.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB31 | 37 badań nazwano 37 pacjentami. | Zachowaj jednostkę analizy. |
| RB32 | Rzetelność zastąpiła ocenę trafności. | Rozdziel właściwości pomiarowe. |
| RB33 | Z wyników wersji oryginalnej wyprowadzono pewność dla dowolnego przekładu. | Sprawdź dowody danej wersji. |
| RB34 | Zalecenie dotyczące ścieżki diagnostycznej nazwano samodzielnym rozpoznaniem. | Zachowaj zakres zalecenia. |
| RB35 | Różnica między starszym przeglądem i wytyczną uznana za sprzeczność bez porównania pytań. | Sprawdź cel, populację i datę. |
| RB36 | Kwestionariusz ma zastąpić ocenę specjalistyczną. | Nie zastępuj kompleksowej oceny. |

**Warsztat:** przygotuj dwie metryki źródeł z datą, rodzajem dokumentu, zakresem oraz ograniczeniem. Bez odtwarzania kwestionariuszy, ustalania progów lub testowania uczestników. Nie sumuj liczebności przeglądów i zawartych w nich badań pierwotnych. H5P pozostaje powiązany.

## 3.5. Stacja G — aktualność walidacji i zmieniające się kryteria

Mesaroli i wsp. [8] w przeglądzie narracyjnym z systematycznym wyszukiwaniem zidentyfikowali 12 publikacji dotyczących trafności narzędzia LANSS. Zwrócili uwagę na zmianę definicji bólu neuropatycznego i kryteriów diagnostycznych od czasu powstania części badań, przez co wcześniejsze wyniki mogą mieć ograniczoną aktualność. W sześciu pozostałych badaniach trafności względem kryterium zakresy raportowanych wartości były szerokie. Autorzy postulowali dalszą ocenę zrozumiałości i znaczenia pozycji narzędzia. To przykład ciągłości procesu walidacji; nie uzasadnia samodzielnej zmiany kwestionariusza ani jego progów. Publikacja odwołuje się również do prac [4,6], więc nie sumujemy danych bez ustalenia pokrywania się źródeł.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB37 | Dawne kryterium odniesienia uznano za niezmienne. | Zachowaj jego datę i wersję. |
| RB38 | Zakres wyników różnych badań nazwano przedziałem ufności. | Rozróżnij te miary. |
| RB39 | Przegląd i cytowaną pracę pierwotną dodano jako niezależne próby. | Sprawdź pokrywanie danych. |
| RB40 | Zmianę kryterium utożsamiono z błędem osoby opisującej ból. | Oddziel własność metody i relację osoby. |
| RB41 | Postulat dalszej walidacji uznano za zakończony test nowej wersji. | Zapisz status niepotwierdzony. |
| RB42 | Uczestnika proszono o przerobienie realnego kwestionariusza klinicznego. | Pracuj wyłącznie na syntetycznej metryce. |

**Warsztat:** przygotuj tabelę wersji narzędzia, standardu odniesienia, populacji i daty. Nie kopiuj pytań, nie przeprowadzaj badań osób ani nie wyznaczaj leczenia. H5P pozostaje powiązany.

## 3.6. Stacja H — opracowanie narzędzia i późniejsza ocena jego właściwości

Portenoy [9] przedstawił w 2006 r. opracowanie narzędzia przesiewowego ID Pain. W pierwszej wieloośrodkowej grupie 586 osób z bólem przewlekłym innym niż ból głowy analizowano redukcję pozycji i budowanie modelu; kolejne badanie wieloośrodkowe obejmowało 308 osób leczonych przez specjalistów bólu i dotyczyło rzetelności oraz trafności. Autor raportował wskaźniki zgodności predykcyjnej c równe 0,73 i 0,69. Późniejszy przegląd [6] uwzględniał różne właściwości pomiarowe i wykazał ograniczenia dowodów. Opracowanie, ocena w kolejnej grupie i niezależna ocena piśmiennictwa stanowią odrębne etapy. Nie odtwarzamy pozycji narzędzia i nie stosujemy go do klasyfikacji kursantów.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB43 | Grupę tworzenia narzędzia nazwano niezależną walidacją. | Rozróżnij etapy projektu. |
| RB44 | Wskaźnik c 0,73 nazwano 73% rozpoznanych chorób. | Ustal znaczenie raportowanej miary. |
| RB45 | Wynik uzyskany w poradniach bólu uznano za reprezentatywny dla wszystkich ludzi. | Zachowaj dobór i populację. |
| RB46 | Przegląd i badanie pierwotne dodano do jednej liczby osób. | Sprawdź możliwość pokrywania danych. |
| RB47 | Różnicę c przypisano zmianie stanu zdrowia. | Dotyczy charakterystyki modelu, nie efektu klinicznego. |
| RB48 | W ćwiczeniu przepisuje się chronione pytania. | Posługuj się abstrakcyjną metryką i odsyłaczem. |

**Warsztat:** przygotuj schemat etapów opracowania narzędzia i oceny w kolejnej grupie. Różnica wskaźników 0,73 − 0,69 = 0,04 nie jest różnicą odsetka chorób. Wskaż ograniczenia porównania. Bez ustalania progów, testów na osobach lub decyzji terapeutycznych. H5P pozostaje powiązany.

## 3.7. Stacja I — polska wersja pełna i skrócona

Dwie polskie publikacje walidacyjne [10,11] dotyczą pełnej wersji NPQ-PL i skróconej NPQ-SF-PL. W abstraktach obu opisano 140 osób z bólem przewlekłym, w tym 90 w grupie neuropatycznej i 50 w grupie porównawczej, z identycznym średnim wiekiem. Ta zgodność wskazuje na możliwość wykorzystania tej samej lub pokrywającej się kohorty; nie traktujemy obu prób jako 280 niezależnych osób. Wartości AUC podane dla wersji pełnej i skróconej wynoszą odpowiednio 0,97 i 0,94, natomiast ICC dla powtarzalności 0,635 i 0,631. Są to odrębne właściwości pomiarowe i odrębne wersje narzędzia. Wynik nie jest indywidualnym rozpoznaniem, nie uzasadnia automatycznego wyboru wersji ani ustalania progów w pracowni.

| Karta | Modelowy błąd | Rozwiązanie |
|---|---|---|
| RB49 | Zsumowano obie liczebności jako odrębne osoby. | Sprawdź możliwość pokrywania kohort. |
| RB50 | Skróconą i pełną wersję nazwano identycznym narzędziem. | Zachowaj dokładną wersję. |
| RB51 | AUC nazwano odsetkiem chorych. | Odróżnij miarę klasyfikacji od rozpowszechnienia. |
| RB52 | Wysoki AUC uznano za wysoką powtarzalność. | Rozdziel AUC i ICC. |
| RB53 | Wartość punktową z publikacji uznano za zalecenie terapii. | Zachowaj właściwy zakres dowodu. |
| RB54 | Formularz ma zostać zastosowany do wszystkich kursantów. | Posługuj się jedynie fikcyjną metryką. |

**Warsztat:** różnica AUC wynosi 0,03, a różnica ICC 0,004. Samo odjęcie nie pozwala stwierdzić istotności statystycznej ani równoważności obu wersji. Wymień populację, miarę, wersję i potrzebne dane porównawcze. Nie odtwarzaj chronionych pozycji ani nie testuj osób. H5P pozostaje powiązany.

## 3.8. Stacja J — narzędzie przesiewowe a ocena wyniku w czasie

Searle, Bennett i Tennant [12] przeprowadzili analizę Rascha danych LANSS z wcześniejszego badania 2480 osób z bólem przewlekłym. Badali przydatność tej skali jako miary wyniku, czyli zastosowanie inne niż pierwotna funkcja przesiewowa. Akceptowalne dopasowanie modelu uzyskano tylko w dwóch badanych kategoriach: neuropatii cukrzycowej i przewlekłym bólu pooperacyjnym. W tych grupach rzetelność odpowiadała zastosowaniu na poziomie grupowym, a nie indywidualnym. Wynik nie uzasadnia przeniesienia skali na wszystkie kategorie dolegliwości ani zastępowania jej inną miarą bez sprawdzenia celu i właściwości pomiarowych.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| RB55 | Przesiew i ocena odpowiedzi na interwencję zostały utożsamione. | Rozdziel cele pomiaru. |
| RB56 | Dopasowanie w dwóch kategoriach przypisano wszystkim. | Ogranicz wniosek do zakresu analizy. |
| RB57 | Wynik grupowy uznano za wystarczający do decyzji indywidualnej. | Rozróżnij poziomy rzetelności. |
| RB58 | Dane z wcześniejszego badania nazwano nową niezależną kohortą. | Zachowaj pochodzenie. |
| RB59 | Zmianę sumy punktów nazwano liniową zmianą mierzonej cechy. | Sprawdź model i skalę pomiaru. |
| RB60 | W ćwiczeniu proponuje się zastosowanie oryginalnego formularza u uczestników. | Pozostań przy fikcyjnej metryce. |

**Warsztat:** opracuj modelową tabelę metryk dwóch narzędzi: pierwotny cel, analizowana populacja, poziom wnioskowania oraz źródło dowodów. Wskaż, której informacji brakuje do uzasadnienia nowego zastosowania. Nie odtwarzaj pozycji kwestionariusza, nie ustalaj progów ani nie oceniaj stanu zdrowia. H5P pozostaje powiązany.

## 3.9. Stacja K — zmodyfikowana wersja narzędzia i odrębna walidacja

Packham i wsp. [13] wykorzystali dane przekrojowe 624 osób z różnymi postaciami bólu neuropatycznego do oceny właściwości pomiarowych painDETECT w modelu Rascha. Opisane dopasowanie uzyskano po modyfikacjach skali, a autorzy wskazali konieczność dalszej weryfikacji trafności i zdolności do wykrywania zmian w warunkach klinicznych. Wyniku dla zmodyfikowanej wersji nie wolno przenosić automatycznie na pierwotny kwestionariusz ani na wszystkie populacje reumatologiczne. Analiza przekrojowa nie dostarcza samodzielnie dowodu przewidywania odpowiedzi na leczenie. W ćwiczeniu nie reprodukujemy chronionych pozycji, modyfikacji punktacji ani progów klasyfikacji.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| RB61 | Wynik wersji zmodyfikowanej przypisano oryginałowi. | Zachowaj wersję narzędzia. |
| RB62 | Dane przekrojowe nazwano obserwacją zmian po terapii. | Ustal typ badania. |
| RB63 | Dopasowanie modelu uznano za dowód indywidualnej diagnozy. | Rozróżnij właściwości pomiarowe i rozpoznanie. |
| RB64 | Własną zmianę formularza uznano za zwalidowaną. | Nie przenoś automatycznie właściwości. |
| RB65 | Wszystkie grupy chorobowe uznano za identyczne. | Zachowaj zakres populacji. |
| RB66 | W ćwiczeniu proponuje się samodzielny dobór progu. | Nie ustalaj progów ani nie testuj osób. |

**Warsztat:** przygotuj metrykę dwóch fikcyjnych wersji narzędzia opisujących tę samą cechę. Jednej przypisz wyłącznie badanie przekrojowe, drugiej brak odniesienia do wersji. Wymień, jakie informacje są potrzebne, aby porównać wyniki. Nie twórz rzeczywistych skal ani nie interpretuj objawów uczestników. H5P pozostaje powiązany.

## 3.10. Stacja L — zgodność klasyfikacji a rzetelność wartości liczbowej

Rifbjerg-Madsen i wsp. [14] wykorzystali 900 kwestionariuszy z badania DANBIO (po 300 dla trzech grup chorób zapalnych stawów) do analizy Rascha. Odrębna grupa 30 osób uczestniczyła w ocenie powtarzalności klasyfikacji. Autorzy przedstawili łączny ICC 0,94 i zgodność klasyfikacji 80%. Wartości te opisują różne aspekty pomiaru: powtarzalność wyników liczbowych i zgodność przypisania do kategorii. Wysoki ICC nie gwarantuje identycznej klasyfikacji każdej osoby. Nie należy też traktować zgodności kategorii w dwóch pomiarach jako skuteczności rozpoznawania przyczyn bólu względem niezależnego wzorca.

| Karta | Materiał do oceny | Rozwiązanie |
|---|---|---|
| RB67 | ICC 0,94 zapisano jako 94% prawidłowych rozpoznań. | Rozróżnij rodzaje miar. |
| RB68 | Zgodność kategorii nazwano czułością. | Wskaż przedmiot porównania. |
| RB69 | 900 kwestionariuszy użyto jako mianownika zgodności w grupie 30 osób. | Zachowaj odrębne etapy badania. |
| RB70 | Różnicę wyników przypisano automatycznie zmianie mechanizmu bólu. | Ustal warunki i ograniczenia pomiaru. |
| RB71 | Wynik jednej grupy uogólniono na wszystkie dolegliwości. | Zachowaj zakres populacji. |
| RB72 | Wynik warsztatu wykorzystano do wyboru leczenia. | Nie dokonuj decyzji klinicznych. |

**Warsztat:** 30 × 80% = 24 zgodne klasyfikacje przy założeniu dokładnie raportowanych 80%. Pozostałe sześć to nie dowód sześciu błędnych rozpoznań. Zapisz cel, mianownik, rodzaj miary i ograniczenie. Nie odtwarzaj pozycji narzędzia, nie testuj uczestników. H5P pozostaje powiązany.

## 4. H5P i samoocena

[Interaktywny H5P — cztery pola opisu bólu](h5p/06_06_cztery_pola_opisu_bolu.h5p) zawiera trzy pytania z objaśnieniami oraz autorską animowaną infografikę czterech etapów (3,2 sekundy, bez zapętlenia). Alternatywa tekstowa: tabela pól i karty RB1–RB72. Pakiet content-only wymaga bibliotek z manifestu; import i odtwarzanie pozostają otwarte.

Po dwa punkty za rozpoznanie jednostki, zakresu, daty, ograniczenia i bezpiecznego przekazania. Uczestnik poprawia błędny opis zamiast dopisywać diagnozę. Cel objętości pracowni 2500–3500 słów osiągnięty; co najmniej połowa praktyki. Niezależna recenzja reumatologiczna i dydaktyczna przed publikacją.

## Źródła

1. The Convergent Validity of Pain Drawings and Anatomic Checklists in Individuals With Chronic Pain. [PMID 40145148](https://pubmed.ncbi.nlm.nih.gov/40145148/). EN, abstrakt odczytano 31.12.2026.
2. Exploring the association between patient-drawn pain diagrams and psychological and physical health variables: a large-scale study of patients with low back pain. [PMID 39113466](https://pubmed.ncbi.nlm.nih.gov/39113466/). Dania, EN; abstrakt odczytano 31.12.2026.

3. Bittencourt JV, Bezerra MC, Pina MR i wsp. Use of the painDETECT to discriminate musculoskeletal pain phenotypes. Arch Physiother. 2022;12(1):7. [PMID 35172904](https://pubmed.ncbi.nlm.nih.gov/35172904/), DOI 10.1186/s40945-022-00129-2. EN, abstrakt odczytano 31.12.2026. Parafraza autorska; scenariusz syntetyczny.

4. Moreton BJ, Tew V, das Nair R i wsp. Pain phenotype in patients with knee osteoarthritis: classification and measurement properties of painDETECT and self-report Leeds assessment of neuropathic symptoms and signs scale in a cross-sectional study. Arthritis Care Res (Hoboken). 2015;67(4):519–528. [PMID 25155472](https://pubmed.ncbi.nlm.nih.gov/25155472/). DOI 10.1002/acr.22431. EN, abstrakt odczytano 31.12.2026.

5. Migliore A, Gigliucci G, Moretti A i wsp. Cross Cultural Adaptation and Validation of Italian Version of the Leeds Assessment of Neuropathic Symptoms and Signs Scale and Pain DETECT Questionnaire for the Distinction between Nociceptive and Neuropathic Pain. Pain Res Manag. 2021;2021:6623651. [PMID 34012496](https://pubmed.ncbi.nlm.nih.gov/34012496/). DOI 10.1155/2021/6623651. Włochy, EN; abstrakt odczytano 31.12.2026.

6. Mathieson S, et al. Neuropathic pain screening questionnaires have limited measurement properties. A systematic review. J Clin Epidemiol. 2015;68(8):957–66. [PMID 25895961](https://pubmed.ncbi.nlm.nih.gov/25895961/).
7. Joint European Academy of Neurology-European Pain Federation-Neuropathic Pain Special Interest Group of the International Association for the Study of Pain guidelines on neuropathic pain assessment. 2023. [PMID 37253688](https://pubmed.ncbi.nlm.nih.gov/37253688/). Odczyt obu źródeł 31.12.2026.

8. Mesaroli G, Perruccio AV, Davidge KM, Stinson J. Maintaining validity of neuropathic pain screening tools over time: challenges and opportunities. J Patient Rep Outcomes. 2026;10:139. [PMID 42243582](https://pubmed.ncbi.nlm.nih.gov/42243582/). Odczyt 31.12.2026.

9. Portenoy R. Development and testing of a neuropathic pain screening questionnaire: ID Pain. Curr Med Res Opin. 2006;22(8):1555–1565. [PMID 16870080](https://pubmed.ncbi.nlm.nih.gov/16870080/), DOI 10.1185/030079906X115702. Odczyt 31.12.2026.

10. Translation and cross-cultural adaptation of Polish version of Neuropathic Pain Questionnaire (NPQ-PL) and its comparisons with different questionnaires. [PMID 38175147](https://pubmed.ncbi.nlm.nih.gov/38175147/). Odczyt 31.12.2026.
11. Szewczyk AK, Jamroz-Wiśniewska A, Rejdak K. Validation analysis of Polish version of Neuropathic Pain Questionnaire - Short Form (NPQ-SF-PL) and assessment of quality of life in patients with chronic neuropathic pain. Neurol Neurochir Pol. 2025;59(1):33–40. [PMID 39530324](https://pubmed.ncbi.nlm.nih.gov/39530324/). Odczyt 31.12.2026.

12. Searle RD, Bennett MI, Tennant A. Can neuropathic screening tools be used as outcome measures? Pain Med. 2011;12(2):276–281. [PMID 21223498](https://pubmed.ncbi.nlm.nih.gov/21223498/), DOI 10.1111/j.1526-4637.2010.01037.x. Odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne.

13. Packham TL, Cappelleri JC, Sadosky A, MacDermid JC, Brunner F. Measurement properties of painDETECT: Rasch analysis of responses from community-dwelling adults with neuropathic pain. BMC Neurol. 2017;17:48. [PMID 28259159](https://pubmed.ncbi.nlm.nih.gov/28259159/), DOI 10.1186/s12883-017-0825-2. Odczyt 31.12.2026. Parafraza autorska; scenariusze syntetyczne.

Parafrazy, siatki, karty, grafiki i animacja autorskie; bez reprodukcji skal i materiałów pacjentów.

14. Rifbjerg-Madsen S, Wæhrens EE, Danneskiold-Samsøe B, Amris K. Psychometric properties of the painDETECT questionnaire in rheumatoid arthritis, psoriatic arthritis and spondyloarthritis: Rasch analysis and test-retest reliability. Health Qual Life Outcomes. 2017;15:110. [PMID 28532452](https://pubmed.ncbi.nlm.nih.gov/28532452/), DOI 10.1186/s12955-017-0681-1. Dania, EN; odczyt 31.12.2026. Parafraza autorska, bez reprodukcji pozycji.
