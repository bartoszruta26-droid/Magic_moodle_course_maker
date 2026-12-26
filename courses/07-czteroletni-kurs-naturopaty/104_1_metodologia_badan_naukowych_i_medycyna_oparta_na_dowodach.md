# 104.1. Metodologia badań naukowych i medycyna oparta na dowodach – od pytania do odpowiedzialnej decyzji

> Czteroletni kurs naturopaty. Warsztat zaawansowany, wykorzystujący fikcyjne dane i dokumenty. Opracowanie do recenzji metodologicznej; nie jest badaniem z udziałem ludzi ani rekomendacją leczenia.

## Cele kształcenia

Uczestnik potrafi zdefiniować praktyczne pytanie badawcze, rozróżnić protokół, raport wyników i przegląd systematyczny, odtworzyć podstawowe miary efektu z danych źródłowych, wskazać ryzyko błędu systematycznego w konkretnym wyniku oraz sformułować ostrożny wniosek dla odpowiedniego zespołu. Rozdział integruje wcześniejszą naukę krytycznej analizy publikacji w formie audytu fikcyjnego dossier; nie powtarza ogólnej charakterystyki metod badawczych.

## 1. Problem praktyczny i pytanie PICO

Fikcyjny ośrodek rozważa dodanie programu edukacyjnego do zwykłej opieki. Reklama obiecuje mniej dolegliwości, ale nie wskazuje populacji, czasu obserwacji ani porównania. Zanim zaczniemy czytać wyniki, definiujemy PICO:

| Pole | Pytanie | Fikcyjny przykład |
|---|---|---|
| P (populacja) | U kogo? | Dorośli uczestnicy określonego programu opieki |
| I (interwencja) | Co jest dodawane? | Ustandaryzowany moduł edukacyjny |
| C (porównanie) | Względem czego? | Ta sama zwykła opieka bez modułu |
| O (wynik) | Co i kiedy mierzymy? | Ustalony problem funkcjonalny w 12. tygodniu; osobno działania niepożądane |

Nie zmieniaj pytania po zapoznaniu się z wynikami po to, by „uzyskać” korzystną odpowiedź. W badaniu skuteczności interwencji randomizacja ogranicza ryzyko systematycznych różnic, ale nie eliminuje wszystkich błędów: wynik nadal może być obciążony brakami obserwacji, sposobem pomiaru lub wybiórczym raportowaniem. Badania obserwacyjne mogą być istotne np. przy rzadkich szkodach i długim czasie obserwacji, lecz przy ocenie przyczynowości trzeba uwzględnić czynniki zakłócające. 

SPIRIT i CONSORT 2025 służą przejrzystemu raportowaniu odpowiednio protokołów i wyników badań randomizowanych [1]. Spełnienie listy raportowej ułatwia audyt, ale samo nie gwarantuje poprawnego przeprowadzenia badania. 

### 1.1. 🧩 Pracownia projektu grupowego: jednostka przydziału, jednostka obserwacji i dwa sposoby uśredniania

**Czas:** 90 minut pracy warsztatowej i 30 minut wspólnego omówienia. **Cel:** rozpoznać, czy losowano pojedyncze jednostki, czy całe grupy; oddzielić liczbę obserwacji od liczby niezależnych jednostek przydziału; obliczyć i zinterpretować dwa różne podsumowania przy nierównej wielkości grup; wskazać konsekwencje zależności wewnątrz grupy i niewłaściwego raportowania. Uczestnik powinien potrafić przygotować krótką kartę metodologiczną opisującą jednostki, zakres analizy i granicę wniosku.

> 🔒 Wszystkie przedstawione foldery, kartki, litery, wartości, przydziały i wyniki są fikcyjnymi modelami redakcyjnymi. Nie jest to rzeczywiste badanie osób, plan eksperymentu klinicznego, wskazówki do prowadzenia terapii lub obliczanie wielkości próby dla badania klinicznego. Nie zbieramy danych o ludziach ani zdrowiu. Wszystkie liczby odnoszą się wyłącznie do znaków na papierze.

#### 1.1.1. Teoria — co podlega losowaniu?

W metodologii badań randomizowanych szczególne znaczenie ma jednostka, do której stosuje się przydział. W projekcie indywidualnym przydział dotyczy poszczególnych jednostek. W projekcie grupowym, określanym w literaturze jako cluster randomised trial, całe grupy jednostek otrzymują wspólny przydział. Mogą to być na przykład klasy szkolne, ośrodki lub zespoły organizacyjne. Projekt z wieloma ośrodkami nie zawsze jest projektem grupowym; jeżeli w każdym ośrodku osobno losuje się pojedynczych uczestników, struktura przydziału jest inna. Dopiero opis procedury przydziału pozwala ustalić, jaka jednostka rzeczywiście została wylosowana.

Od jednostki przydziału odróżniamy jednostkę obserwacji. Dane mogą być zapisane na poziomie pojedynczego wyniku, mimo że przydział dotyczył całej grupy, do której należy dana obserwacja. Wspólne otoczenie grupy może wpływać na podobieństwo wyników. Oznacza to, że pomiędzy obserwacjami wewnątrz tej samej grupy może występować zależność. Nie można uznać każdej dodatkowej obserwacji za kolejną niezależnie wylosowaną jednostkę. W literaturze określa się błędy tego rodzaju jako błędy jednostki analizy, a rozszerzenie CONSORT dla projektów grupowych podkreśla potrzebę jawnego raportowania liczby grup i jednostek, przydziału, sposobu analizy, zależności i precyzji wyniku.

Korelacja wewnątrzgrupowa (ICC) opisuje w odpowiednim modelu, jak duża część zmienności może wiązać się z różnicami pomiędzy grupami. W prostym modelu z podobną korelacją wszystkich jednostek w grupie oraz dodatnią korelacją, większa grupa dostarcza nieproporcjonalnie mniej niezależnej informacji niż wskazywałaby sama liczba obserwacji. ICC zależy od cechy, populacji, definicji grupy i warunków; nie jest stałą uniwersalną. W zadaniu przyjmiemy kilka wartości jako wyłącznie umowne współczynniki matematyczne, zamiast wyznaczać parametry dla prawdziwego badania. Nie wyprowadzimy z nich liczebności, mocy ani reguły kwalifikowania ludzi.

Kolejnym rozróżnieniem jest pytanie, jaki wynik zbiorczy chcemy opisać. Średnia obliczona dla wszystkich obserwowanych jednostek daje większą wagę większym grupom. Średnia obliczona z wyników poszczególnych grup z równą wagą daje podobne znaczenie każdej grupie niezależnie od jej liczebności. Są to dwa różne cele opisowe. Nie należy mechanicznie wybierać tego podsumowania, które jest korzystniejsze dla wybranej tezy. W rzeczywistym badaniu cel porównania, sposób uwzględniania struktury zależności i reguły analizy powinny wynikać z pytania badawczego oraz uprzednio określonego planu. 

#### 1.1.2. Autorska mapa jednostek projektu

```mermaid
flowchart TB
 A["Losowanie: cztery fikcyjne foldery"] --> B["Grupa X: folder A, folder B"]
 A --> C["Grupa Y: folder C, folder D"]
 B --> D["Kartki w folderach: 4 + 8"]
 C --> E["Kartki w folderach: 4 + 8"]
 D --> F["Jednostka obserwacji: kartka"]
 E --> F
 F --> G["Oddzielnie: średnia kartek i średnia folderów"]
 G --> H["Nie przyjmuj niezależności kartek bez uzasadnienia"]
```

**Podpis i alt:** cztery fikcyjne foldery otrzymują wspólny przydział X lub Y. W X znajdują się A i B, w Y C i D. Każde ramię zawiera 4+8 kartek. Folder jest jednostką przydziału, kartka jednostką obserwacji. Następnie osobno można opisać średnią dla wszystkich kartek i średnią dla folderów. Brak danych o niezależności obserwacji nie pozwala potraktować 24 kartek jako 24 niezależnych przydziałów. Diagram jest modelem redakcyjnym, nie instrukcją badania ludzi.

#### 1.1.3. Pracownie praktyczne

**Stacja A — cztery foldery, dwadzieścia cztery kartki.** Prowadzący przekazuje papierową tabelę z czterema folderami i informacją, do których ramion przypisano je w sztucznym modelu. Folder oznacza grupę kartek, a znak + oznacza fikcyjne stwierdzenie „pole tekstowe jest obecne”. Nie ma w tabeli żadnych wyników dotyczących osób.

| Folder | Ramię | Kartki ogółem | Kartki z + |
|---|---|---:|---:|
| A | X | 4 | 3 |
| B | X | 8 | 4 |
| C | Y | 4 | 1 |
| D | Y | 8 | 6 |

**Rozwiązanie krok po kroku.** W modelu dokonano czterech przydziałów folderów, po dwa w każdym ramieniu. Zapisano 24 obserwacje kartek, po 12 w każdym ramieniu. Gdy ktoś przedstawia raport „wylosowano 12 kartek do X i 12 do Y”, treść jest nieprecyzyjna: kartki otrzymały oznaczenie ramienia poprzez przynależność do folderu. Byłyby jednostką przydziału tylko w innym modelu, w którym losowano każdą kartkę indywidualnie. Odpowiedź nie zależy od liczby plusów, lecz od tego, jak powstał przydział.

Prowadzący zmienia scenariusz, nie zmieniając tabeli wyników: teraz każda kartka została niezależnie przypisana do X lub Y, następnie zorganizowano je w foldery zgodnie z ramieniem. W takiej wersji liczba jednostek przydziału ulega zmianie. Wygląd raportu jest identyczny, ale znaczenie struktury badania inne. Sam rozkład wartości nie pozwala ustalić projektu. Czytelnik potrzebuje jawnego opisu przydziału, informacji, czy foldery istniały wcześniej, oraz wyjaśnienia, do czego odnoszą się ich identyfikatory. 

Napisz poprawioną dwuzdaniową notatkę: „W pierwotnym modelu przydzielono cztery foldery, a wyniki odczytano z 24 kartek. Nie można wnioskować o niezależności wszystkich odczytów na podstawie liczby wierszy”. Taki zapis umożliwia odbiorcy ocenę ograniczeń raportu bez wymuszania szczególnej metody analizowania rzeczywistych badań. 

**Stacja B — dwie średnie, dwa pytania.** Korzystamy z tej samej tabeli. Najpierw obliczamy udział plusów osobno w każdym folderze: A = 3/4 = 75%, B = 4/8 = 50%, C = 1/4 = 25%, D = 6/8 = 75%.

| Ramię | Średnia ważona liczbą kartek (odsetek wszystkich kartek) | Średnia dwóch odsetków folderowych (równa waga folderów) |
|---|---|---|
| X | (3+4)/(4+8) = 7/12 ≈ 58,3% | (75%+50%)/2 = 62,5% |
| Y | (1+6)/(4+8) = 7/12 ≈ 58,3% | (25%+75%)/2 = 50% |

**Rozwiązanie.** Średnia wszystkich kartek w obu ramionach jest taka sama. Różnica równoważonych średnich folderowych X−Y wynosi 12,5 punktu procentowego. Nie ma sprzeczności: większy folder ma większy wpływ na odsetek wszystkich kartek, ale taki sam wpływ jak mniejszy folder na średnią odsetków folderowych. W X mniejszy folder ma wyższy odsetek plusów niż większy; w Y większy folder ma wyższy odsetek. Dlatego wagi różnie wpływają na oba ramiona.

Uczestnik przygotowuje dwa osobne podpisy, przykładowo „odsetek plusów wśród kartek” i „średni odsetek plusów w przeciętnym obserwowanym folderze”. W modelu nie należy przypisywać tej różnicy znaczenia przyczynowego czy zdrowotnego. To dwa opisy zaobserwowanych danych. Gdyby celem była cecha typowej kartki, pierwsza liczba odpowiada bezpośrednio odsetkowi wśród kartek w zbiorze. Gdyby celem był przeciętny folder, drugie podsumowanie odpowiada temu innemu pytaniu opisowemu.

**Rozwiązana modyfikacja:** w ramieniu X folder B zmniejszono w rejestrze wyłącznie do czterech kartek, z których dwie mają plus. Wówczas A i B są równej wielkości, a średnia kartek (3+2)/8 = 62,5% równa się średniej folderów (75%+50%)/2 = 62,5%. Nie oznacza to, że ujednolicanie liczby dokumentów jest właściwą metodą postępowania. Modyfikacja pokazuje jedynie warunek matematycznej zbieżności: gdy foldery w obrębie ramienia mają tę samą liczebność, wagi w obu prostych formułach są proporcjonalne. W rzeczywistej analizie usuwanie obserwacji lub selektywne zatrzymywanie tylko niektórych uczestników bez uzasadnienia może istotnie zmienić znaczenie wniosku. Nasz zmodyfikowany rejestr jest osobną, jawnie wymyśloną wersją modelu, nie korektą danych źródłowych.

**Stacja C — informacja zależna a liczba wierszy.** Prowadzący tworzy drugi model: sześć folderów po cztery kartki każdy, zatem 24 kartki. Dla każdej kartki odczytano symbol + lub −, a następnie wykonano kopię, zachowując identyfikator oryginału. Po skopiowaniu widok wykazuje 48 wierszy, ale nadal 24 odrębne kartki i sześć folderów. Zapisz te trzy liczby wraz z nazwami jednostek. Nie oznaczaj kopii jako nowej obserwacji.

W odrębnym ćwiczeniu podręcznikowym rozważamy proste wyrażenie D = 1 + (m−1)ρ, gdzie m oznacza równą wielkość grupy w abstrakcyjnym modelu, a ρ fikcyjną dodatnią korelację wewnątrzgrupową. Jest to pewna uproszczona postać efektu projektu dla równych wielkości grup, omawiana w źródłach metodologicznych, a nie uniwersalna recepta zastępująca analizę danych. Przyjmujemy m=4 i trzy wymyślone wartości ρ: 0, 0,1 i 0,3. Żadna z nich nie jest szacowana z danych rzeczywistych.

| Umowne ρ | D = 1 + 3ρ | Ilustracyjne 24/D |
|---:|---:|---:|
| 0 | 1 | 24 |
| 0,1 | 1,3 | ≈ 18,46 |
| 0,3 | 1,9 | ≈ 12,63 |

**Rozwiązanie:** w tej ilustracji dodatnia zależność oznacza większy efekt projektu i mniejszą umowną równoważną liczebność informacji. Nie oznacza to, że 18,46 jest fizyczną liczbą kartek: rzeczywista liczba wierszy, kartek i folderów w scenariuszu nie ulega zmianie. Wartość 24/D jest wyłącznie wskaźnikiem przykładowego modelu matematycznego. Nie zastępuje niezależnych przydziałów, pełnej analizy, oszacowania precyzji ani planowania próby. Nie stosujemy go do kart z poprzedniej stacji, które mają nierówne liczebności folderów.

Uczestnik ma wyjaśnić różnicę między kopiowaniem a zależnością różnych obserwacji. Kopia jest tym samym rekordem i nie powinna stać się kolejną obserwacją. Dwie różne kartki w tym samym folderze nadal są dwiema obserwacjami, ale ich wyniki mogą wykazywać zależność. Uznanie wszystkich obserwacji z grupy za kopie byłoby równie niepoprawne jak przyjęcie, że wszystkie są niezależnymi przydziałami. Zachowuj zarówno odrębność rekordów, jak i jawny opis hierarchii grupowania.

**Stacja D — utrata folderu versus brak kartek.** Modelowe dossier powraca do czterech folderów A–D ze stacji A. W raporcie T1 zapisano, że łącznie brakuje ośmiu kartek ramienia X. Nie podano jednak, czy braki dotyczą jednego folderu, czy obu. Rozpatrz dwie wersje historii, z których każda opisuje tę samą łączną liczbę braków.

| Wersja | A: dostępne / planowane | B: dostępne / planowane | Foldery z co najmniej jedną obserwacją |
|---|---|---|---:|
| T1a | 4/4 | 0/8 | 1/2 |
| T1b | 2/4 | 2/8 | 2/2 |

**Rozwiązanie:** obie wersje mają 4/12 dostępnych kartek w ramieniu X, lecz różnią się pokryciem na poziomie folderów. W T1a całkowicie utracono B, natomiast w T1b oba foldery nadal wnoszą częściową informację. Liczba plusów w końcowych kartkach nie została podana, dlatego nie próbujemy jej odtworzyć z pierwotnej tabeli. Oznaczamy wynik jako nieustalony w przekazanym raporcie, a nie jako zero.

Gdyby raport podał jedynie „66,7% braków”, nie byłoby wiadomo, czy utracono informację o jednej całej grupie czy o części dwóch grup. Pełniejszy zapis obejmuje liczbę folderów przydzielonych, liczbę folderów z dostępną obserwacją oraz liczbę dostępnych kartek w każdym. W sytuacji faktycznie realizowanego badania potrzebna jest szczegółowa analiza przyczyn braków, z góry przyjętych zasad analizy i ich wpływu na wynik; nie można jej zastąpić arytmetyką powyższych modeli. W ćwiczeniu uczymy się tylko identyfikować brakujące informacje na dwóch poziomach.

Na zakończenie opracuj krótką tabelę raportową, oddzielającą cztery kategorie: zaplanowane foldery, dostępne foldery, zaplanowane kartki, dostępne kartki. Zwróć uwagę, że określenie „folder dostępny” zdefiniowano tu jako folder z przynajmniej jedną obserwacją, a nie jako folder pełny. Nie wolno dopisywać do tabeli twierdzeń o zgodności, reprezentatywności, braku szkód lub efekcie klinicznym na podstawie samego pokrycia.

#### 1.1.4. Ćwiczenia, klucz i rubryka 12 pkt

1. Dla stacji A podaj liczbę jednostek przydziału, obserwacji i kart na ramię. Odróżnij drugi scenariusz, w którym losowane były indywidualne kartki.
2. Dla stacji B oblicz oba odsetki w X i Y. Wyjaśnij różnicę między nimi, nie przypisując skuteczności którejkolwiek grupie.
3. Dla stacji C wypisz liczbę folderów, kartek i wierszy po skopiowaniu. Oblicz D dla m=4, ρ=0,3 i wyjaśnij znaczenie umownego 24/D.
4. Dla stacji D podaj liczebność dostępnych kartek i folderów w obu wersjach. Wskaż brakującą informację potrzebną do obliczenia odsetka plusów.

**Klucz:** (1) 4 foldery, 24 kartki, po 12; po indywidualnym przydzielaniu kart jednostka przydziału się zmienia. Punkt za każdą z trzech składowych: jednostki, liczebności, odróżnienie projektu. (2) X i Y 7/12, po 58,3%; średnie folderowe 62,5% i 50%; różnica 12,5 punktu procentowego, dwa różne pytania. Trzy punkty za poprawne dwa zestawienia i wyjaśnienie wag. (3) 6 folderów, 24 kartki, 48 wierszy; D=1,9; 24/D≈12,63 jest ilustracją informacji, nie liczbą niezależnych przydziałów. Trzy punkty. (4) T1a i T1b 4/12 dostępnych kartek; foldery 1/2 i 2/2; brak liczby plusów. Trzy punkty. Przy braku uzasadnienia danego elementu nie przyznajemy punktu za tę część. Dopuszczalne są odpowiedzi tekstowe zamiast tabel i zaokrąglenia uzasadnione precyzją danych. 

Oceniana jest umiejętność czytania metodologicznego modelu. Nie wyciągamy wniosków o skuteczności, leczeniu czy bezpieczeństwie ludzi; nie zaliczamy nieuzasadnionych twierdzeń klinicznych ani zmyślonych danych. Przykład feedbacku: „Zgadza się liczba kartek, ale zapisałeś ją w kolumnie jednostek przydziału. Wróć do zdania o folderach i sprawdź, co naprawdę przypisano do X i Y”.

#### 1.1.5. 🎞️ Interaktywny materiał H5P

[Jednostka przydziału i dwa sposoby uśredniania](h5p/104_1_jednostka_przydzialu.h5p): pakiet treści zgodny z lokalnym wzorcem H5P.Column, zawierający ImageHotspots, ImageSlider, tekst i trzy pytania zamknięte z feedbackiem. Własne pliki PNG przedstawiają cztery foldery, dwa różne odsetki, zależność liczby przydziałów i kartek oraz brak całego folderu. Cztery ponumerowane hotspoty odkrywają pojęcia: jednostka przydziału, jednostka obserwacji, waga, pokrycie. Suwak pozwala użytkownikowi przechodzić przez cztery różniące się graficzne stany bez automatycznych przejść. Kolor nie jest jedynym nośnikiem informacji, wszystkie stany mają podpisy i alternatywy tekstowe.

Alternatywa: (1) 4 foldery w dwóch ramionach, (2) 24 kartki, po 12 na ramię, (3) dwa odsetki całkowite po 58,3% oraz średnie folderowe 62,5% i 50%, (4) 4/12 kartek w obu wersjach braków, lecz 1/2 lub 2/2 dostępnych folderów. Trzy pytania sprawdzają, czy uczestnik odróżnia przydział od obserwacji, dobiera właściwą średnią do pytania oraz oddziela brak całego folderu od braku poszczególnych kartek. Końcowe zadanie praktyczne to wypełnienie czterech kategorii z T1a/T1b. Tekst i tabele umożliwiają samodzielną pracę bez uruchamiania interakcji. 

Pakiet jest plikiem treści, nie instalatorem bibliotek. Zastosowano zweryfikowaną strukturę lokalnego pakietu i zgodne zadeklarowane wersje bibliotek. Formalna walidacja zawartości nie jest równoważna sprawdzeniu dostępności klawiaturą i renderu w Moodle. Nie importowano ani nie uruchamiano zawartości w systemie dydaktycznym.

#### 1.1.6. Źródła i materiały multimedialne 🌍

- [Campbell i wsp., CONSORT 2010 statement: extension to cluster randomised trials, BMJ 2012](https://www.bmj.com/content/345/bmj.e5661). Oficjalne rozszerzenie standardu raportowania prób grupowych. Zwracamy uwagę na jednostkę przydziału i sposób uwzględniania grupowania.
- [Cochrane Handbook, rozdział 23: Including variants on randomized trials](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23), oficjalna metodologia oceny prób o różnych jednostkach analizy. Przykładowe wzory nie zastępują metody planowanej dla rzeczywistego badania.
- [Queen Mary University of London, Cluster Randomised Trials](https://www.qmul.ac.uk/pctu/studies/methods-research/cluster-randomised-trials/), ośrodek akademicki zajmujący się metodologią projektów grupowych.
- [NIH Pragmatic Trials Collaboratory, Cluster Randomized Trials](https://rethinkingclinicaltrials.org/chapters/design/experimental-designs-and-randomization-schemes/cluster-randomized-trials/), rozdział metodologiczny dotyczący struktury przydziału.

| Multimedia publiczne | Autor/data/język | Rola dydaktyczna |
|---|---|---|
| [What Is Outcome Clustering, and How Can It Affect a Trial?](https://rethinkingclinicaltrials.org/news/what-is-outcome-clustering-and-how-can-it-affect-a-trial/) | Liz Turner, NIH Collaboratory / Rethinking Clinical Trials, 22.09.2023, EN, wideo | W jaki sposób wspólna grupa może wpływać na niezależność obserwacji? |
| [8th Annual Meeting: Current Developments in Cluster Randomised Trials and Stepped Wedge Designs Pt 1](https://www.youtube.com/watch?v=NHte8hFu4r0) | Queen Mary University of London PCTU, publikacja 09.09.2023, EN, YouTube, spotkanie 14–15.11.2022 | Po co określać dokładne pytanie, na które odpowiada analiza? |
| [Planning Cluster-Randomized Trials: How to Select and Estimate Intracluster Parameters](https://www.youtube.com/watch?v=iY0ud4NN1LQ) | Yongdong Ouyang, NIH Office of Disease Prevention, seminarium 30.09.2026 wg [strony wydarzenia](https://prevention.nih.gov/education-training/methods-mind-gap/planning-cluster-randomized-trials-how-select-and-estimate-intracluster-correlation-parameters), data publikacji nagrania niepotwierdzona, EN, YouTube | Dlaczego parametry zależności zależą od projektu i wyniku? |

Metadane i publiczne odnośniki zweryfikowano 26.12.2026. Nagrania nie zostały odtworzone, nie potwierdzono licencji kopiowania, napisów ani dostępności regionalnej. Są dobrowolnymi linkami, nie materiałem do kopiowania ani instrukcją organizacji badania. Wszystkie grafiki w pakiecie H5P są własnymi abstrakcyjnymi schematami bez wykorzystania zdjęć czy nagrań innych autorów. Tekst i tabele zapewniają pełną alternatywę.

## 2. Pracownia A – odzyskanie mianowników

Grupa otrzymuje dwa fikcyjne dokumenty: plan randomizacji po 100 osób do każdego ramienia i raport: „w grupie interwencji wystąpiło 10 niekorzystnych zdarzeń u 10 osób, w grupie kontrolnej 20 u 20 osób”. W pierwszej wersji wszyscy ukończyli obserwację. Uczestnicy budują tabelę, z której można policzyć ryzyko:

| Ramię | Osoby ze zdarzeniem | Osoby bez zdarzenia | Ogółem |
|---|---:|---:|---:|
| Interwencja | 10 | 90 | 100 |
| Kontrola | 20 | 80 | 100 |

- Ryzyko w grupie interwencji 10/100 = 0,10, w kontroli 20/100 = 0,20.
- Ryzyko względne (RR) = 0,10/0,20 = 0,50. Punktowe oszacowanie względnego zmniejszenia ryzyka = 50%.
- Różnica ryzyka (interwencja − kontrola) = 0,10 − 0,20 = −0,10, czyli o 10 punktów procentowych mniej.
- Liczba potrzebna do leczenia dla uniknięcia jednego zdarzenia w tym fikcyjnym okresie (NNT) = 1/0,10 = 10.
- Iloraz szans (OR) = (10/90)/(20/80) ≈ 0,444. OR nie jest tym samym co RR.

Gdy ryzyko wyjściowe jest inne, identyczny efekt względny może odpowiadać innej korzyści bezwzględnej. Przykładowo przy ryzyku kontrolnym 2% i RR 0,5 modelowe ryzyko interwencji wynosi 1%, różnica 1 punkt procentowy, NNT 100. Cochrane opisuje różne miary zależnie od rodzaju wyniku oraz potrzebę poprawnego ustalenia jednostki analizy [2]. Nie przenoś fikcyjnych NNT na realnego pacjenta, inną populację lub okres obserwacji. 

## 3. Pracownia B – brakujące wyniki zmieniają odpowiedź

W drugiej wersji dossier z grupy interwencji utracono 20 uczestników, z grupy kontrolnej nie utracono nikogo. Wśród 80 osób z dostępnym wynikiem interwencji 10 miało zdarzenie, w kontroli 20/100. 

| Założenie szkoleniowe | Ryzyko I | Ryzyko C | RR |
|---|---:|---:|---:|
| Tylko dostępne dane | 10/80 = 12,5% | 20% | 0,625 |
| Żadna z 20 brakujących osób I nie miała zdarzenia | 10/100 = 10% | 20% | 0,50 |
| Wszystkie 20 brakujących osób I miało zdarzenie | 30/100 = 30% | 20% | 1,50 |

Skrajne scenariusze nie są oszacowaniem tego, co rzeczywiście się wydarzyło. Pokazują, że brakujące dane mogą zmienić nawet kierunek efektu. Grupa zapisuje: powody utraty obserwacji nieznane; potrzebny opis analizy, założeń i prób weryfikacji. Niedopuszczalne jest zastąpienie braków zerami bez uzasadnienia. Różnice liczby uczestników, zdarzeń i czasu obserwacji trzeba rozpatrywać oddzielnie.

## 4. Ryzyko błędu systematycznego – audyt wyniku, nie marki publikacji

Cochrane RoB 2 dotyczy określonego wyniku z badania randomizowanego i wymaga uzasadnionej oceny konkretnych domen [3]. Badanie może lepiej chronić jeden wynik przed błędem niż inny. W warsztacie uczestnik tworzy notatkę z lokalizacją dowodu w protokole lub raporcie.

| Obszar | Pytanie do dossier | Co się stanie, gdy brakuje informacji? |
|---|---|---|
| Przydział do grup | Czy metoda przydziału ograniczała możliwość przewidywania decyzji? | Odnotuj niepewność, nie zakładaj poprawności z samego słowa randomizacja |
| Realizacja interwencji | Czy grupy różniły się dodatkowymi działaniami? | Rozważ wpływ różnic na dany efekt |
| Braki wyniku | Kogo utracono i dlaczego? | Przeanalizuj wrażliwość wniosku |
| Pomiar | Czy mierzono obie grupy w porównywalny sposób? | Rozważ możliwy błąd pomiaru |
| Raportowanie | Czy publikowany wynik odpowiada wcześniej ustalonemu? | Sprawdź protokół, rejestr i daty zmian |

Karta stanowi uproszczony warsztat, a nie zastępstwo pełnej oceny wykonanej narzędziem RoB 2. Konflikty interesów i finansowanie dokumentujemy osobno; ani finansowanie, ani jego brak nie rozstrzyga automatycznie o prawdziwości wyniku.

## 5. Pracownia C – synteza i zastosowanie

PRISMA 2020 opisuje przejrzyste raportowanie przeglądów systematycznych, w tym wyszukiwanie, selekcję, kryteria, ryzyko błędu, wyniki i ich ograniczenia [4]. Przegląd z przejrzystym diagramem selekcji nie jest automatycznie dowodem wysokiej pewności, a przegląd zbiorczy nie usprawiedliwia łączenia nieporównywalnych wyników. W ćwiczeniu wybierz dwa fikcyjne raporty o odmiennych populacjach i terminach pomiaru; udokumentuj, dlaczego nie można ich bez dodatkowej oceny zsumować.

```mermaid
flowchart TD
 A[Pytanie PICO i plan analizy] --> B[Identyfikacja źródeł]
 B --> C[Odczyt mianowników, wyników i szkód]
 C --> D[Ocena błędów i niepewności]
 D --> E[Wniosek ograniczony do danych]
 E --> F[Ocena zgodności z potrzebami oraz standardem opieki]
```

Opis: dowody są oceniane, zanim zostaną wykorzystane w decyzji. Nie omija się oceny szkód ani niepewności.

## 6. Sześć przypadków sprawdzających

1. Reklama mówi „ryzyko spadło o 50%”, bez ryzyka wyjściowego. **Odpowiedź:** uzupełnić ryzyko bezwzględne oraz czas.
2. W raporcie jest 30 zdarzeń, lecz nie wiadomo u ilu uczestników. **Odpowiedź:** nie obliczać ryzyka osób z liczby powtarzalnych zdarzeń.
3. Badanie ma znaczne różnice w utracie obserwacji. **Odpowiedź:** zbadać możliwe przyczyny i wpływ na wynik; nie dopisać braków jako zer.
4. Przedział ufności RR obejmuje 1. **Odpowiedź:** uwzględnić niepewność; nie ogłaszać równoważności na podstawie samego braku istotności.
5. Raport nie omawia działań niepożądanych. **Odpowiedź:** brak raportu nie jest dowodem braku szkód.
6. Mała poprawa wyniku zastępczego z jednej populacji zostaje użyta do zalecenia zastąpienia standardowej terapii u innej. **Odpowiedź:** odrzucić taką ekstrapolację bez odpowiednich danych i decyzji klinicznej.

## 7. Zaliczenie praktyczne

Oddaj pytanie PICO, dwie tabele obliczeń, notatkę o ryzyku błędu, dwa ograniczenia zastosowania oraz streszczenie wniosku w języku zrozumiałym dla pacjenta. Ocena 0–4 za każdy obszar; próg 16/20. Niezaliczenie następuje niezależnie od punktów, jeśli uczestnik wymyśla dane, ukrywa szkody lub proponuje odstawienie standardowej terapii na podstawie ćwiczenia.

## Piśmiennictwo

1. SPIRIT–CONSORT. SPIRIT 2025 and CONSORT 2025 Statements [Internet]. [cyt. 24.12.2026]. https://www.consort-spirit.org/published-statements
2. Higgins JP, Li T, Deeks JJ, eds. Chapter 6: Choosing effect measures and computing estimates of effect. In: Cochrane Handbook for Systematic Reviews of Interventions, version 6.5. Cochrane; 2024. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06
3. Higgins JP, Savović J, Page MJ, Elbers RG, Sterne JAC. Chapter 8: Assessing risk of bias in a randomized trial. In: Cochrane Handbook for Systematic Reviews of Interventions, version 6.5. Cochrane; 2024. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08
4. Page MJ, McKenzie JE, Bossuyt PM, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. BMJ. 2021;372:n71. doi:10.1136/bmj.n71. https://www.prisma-statement.org/prisma-2020-statement

**Status:** opracowanie praktyczne do niezależnego audytu metodologicznego i importu Moodle.
