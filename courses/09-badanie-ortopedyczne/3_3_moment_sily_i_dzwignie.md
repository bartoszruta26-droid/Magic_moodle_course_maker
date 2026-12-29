# 3.3. Moment siły i dźwignie

## 3.3.1. Podstawy teoretyczne i anatomia kliniczna

### Cele i organizacja
Po zajęciaciach uczestnik rozróżnia siłę i moment, oblicza moment względem określonej osi, identyfikuje dźwignie anatomiczne, dobiera bezpieczne warunki pomiaru i interpretuje wynik bez utożsamiania go z rozpoznaniem choroby. Proponowany czas: 90 minut teorii i 120 minut praktyki nadzorowanej. Wymagania: znajomość płaszczyzn, osi, anatomii i podstaw badania neurologicznego.

### Mechanika
Siła jest wektorem wyrażanym w niutonach (N). Moment siły względem punktu O jest iloczynem wektorowym M = r × F, gdzie r oznacza wektor od punktu O do punktu przyłożenia siły. W modelu płaskim wartość bezwzględna wynosi F·r·sin(α), gdzie α jest kątem między wektorami. Ramię momentu d = r·sin(α) jest prostopadłą odległością od osi (w modelu płaskim od punktu obrotu) do linii działania siły. Jednostką jest N·m; nie należy nazywać momentu energią, mimo identycznego wymiaru jednostek. W przestrzeni moment względem osi jest rzutem wektora momentu na tę oś. Przyjmij konwencję znaku, np. zgięcie dodatnie, wyprost ujemny, i stosuj ją konsekwentnie.

Przykład: siła 100 N działa prostopadle w odległości 0,30 m od osi łokcia. Moment wynosi 30 N·m. Przy kącie 30° wynosi 15 N·m. Przy działaniu wzdłuż segmentu moment względem osi w tym modelu jest zerowy, ale siła może nadal obciążać tkanki. Wartość 100 N nie oznacza 100 kg; masa 1 kg odpowiada ciężarowi około 9,81 N w ziemskim polu grawitacyjnym.

W równowadze statycznej suma momentów i suma sił są zerowe. Nie oznacza to braku obciążenia stawu. W ruchu przyspieszonym prosty model sztywnego segmentu obracającego się wokół stałej osi wymaga uwzględnienia momentu bezwładności i przyspieszenia kątowego: ΣM = I·α. W ruchach wielosegmentowych dochodzą oddziaływania między segmentami. Dynamika odwrotna szacuje moment netto na podstawie kinematyki, sił zewnętrznych i modelu antropometrycznego, a nie siłę pojedynczego mięśnia.

### Dźwignie
| Klasa | Element pośrodku | Przykład modelowy | Znaczenie |
|---|---|---|---|
| I | Oś | Równoważenie głowy względem stawu szczytowo-potylicznego | Zależnie od geometrii przewaga siły lub ruchu |
| II | Opór | Wspięcie na palce w uproszczonym modelu stopy z podparciem przodostopia | Możliwa przewaga mechaniczna siły |
| III | Siła napędowa | Zginanie łokcia przez mięśnie przy oporze w dłoni | Duży zakres i prędkość końca segmentu kosztem siły |

Klasyfikacja zależy od przyjętej osi, warunków podparcia i rozpatrywanego segmentu; nie jest stałą etykietą całego stawu. W idealnej dźwigni statycznej Fm·dm = Fo·do, więc przewaga mechaniczna Fout/Fin = dm/do. Przy ramieniu mięśnia 0,04 m i obciążenia 0,30 m siła zewnętrzna 100 N wymaga w modelu jednego mięśnia 750 N. Pominięto ciężar kończyny, współskurcz i siły bierne. Wynik nie jest pomiarem rzeczywistej siły ścięgna ani dopuszczalnego obciążenia.

### Anatomia funkcjonalna
- Łokieć: mięsień ramienny, dwugłowy ramienia i ramienno-promieniowy uczestniczą w zgięciu. Ustawienie przedramienia i barku zmienia warunki pracy, dlatego pomiary w różnych pozycjach nie są bezpośrednio porównywalne.
- Kolano: aparat wyprostny obejmuje mięsień czworogłowy, rzepkę i więzadło rzepki. Geometria aparatu wyprostnego oraz chwilowa oś ruchu zmieniają się wraz z kątem.
- Biodro: podczas podporu jednonóż moment zewnętrzny związany z ciężarem ciała może być równoważony przez odwodziciele. Pochylenie tułowia zmienia geometrię obciążenia, ale samo nie rozpoznaje osłabienia konkretnego mięśnia.
- Bark: momenty mięśni naramiennego i stożka rotatorów zależą od płaszczyzny i ustawienia ramienia. Ruch łopatki zmienia układ odniesienia.
- Staw skokowy: mięsień trójgłowy łydki działa przez ścięgno Achillesa. Zgięcie kolana zmienia długość mięśnia brzuchatego, a podparcie stopy zmienia warunki zewnętrzne.

Ramię momentu nie jest stałą długością kości. Zależy od przebiegu ścięgna, kąta stawowego i przyjętej osi. Przegląd Chen i Franklin (2025) zestawia 300 zbiorów danych dla biodra, kolana i stawu skokowego, wskazując na znaczenie zależności geometrycznych. Przegląd dotyczący barku (2018) pokazuje zróżnicowanie funkcji mechanicznej mięśni zależnie od kierunku ruchu. Nie wolno przenosić wartości z modeli populacyjnych na konkretnego pacjenta bez walidacji.

Moment czynny zależy także od aktywacji, długości mięśnia, prędkości skurczu, zmęczenia i bólu. Maksimum ramienia momentu nie musi odpowiadać maksimum momentu czynnego. Współskurcz może zwiększać obciążenie wewnętrzne mimo niezmienionego momentu netto.

### Autorski schemat SVG/XML
Kod do zapisania jako SVG przez prowadzącego; schemat poglądowy, nie skala anatomiczna.
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-labelledby="t d">
<title id="t">Ramię momentu siły zewnętrznej</title>
<desc id="d">Poziomy segment obraca się wokół punktu O. Pionowa siła działa na prawym końcu. Odległość pozioma jest ramieniem momentu.</desc>
<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#9b2226"/></marker></defs>
<rect width="640" height="300" fill="#fff"/>
<path d="M90 120 H490" stroke="#264653" stroke-width="16" stroke-linecap="round"/>
<circle cx="90" cy="120" r="13" fill="#fff" stroke="#264653" stroke-width="4"/>
<path d="M490 120 V235" stroke="#9b2226" stroke-width="4" marker-end="url(#a)"/>
<path d="M90 85 H490 M90 75 V95 M490 75 V95" stroke="#264653" stroke-width="2"/>
<path d="M475 120 V135 H490" fill="none" stroke="#264653" stroke-width="2"/>
<g font-family="sans-serif" font-size="20" fill="#17252a"><text x="65" y="160">O</text><text x="235" y="68">d = 0,30 m</text><text x="500" y="195">100 N</text><text x="110" y="270">M = 30 N·m</text></g>
</svg>
```

## 3.3.2. Procedura praktyczna, bezpieczeństwo i interpretacja

### Kwalifikacja
Przed próbą ustal cel, zgodę, stronę dominującą, historię urazu, zabiegów, ograniczenia pooperacyjne, ból spoczynkowy i wysiłkowy, objawy neurologiczne oraz tolerancję wysiłku. Zbadaj czynny i bierny zakres w granicach bezpieczeństwa. Nie wykonuj maksymalnego testu przy podejrzeniu złamania, zwichnięcia, świeżego zerwania ścięgna, ostrej infekcji stawu lub niestabilności, ani wbrew ograniczeniom pooperacyjnym. Nagły deficyt neurologiczny, niedokrwienie kończyny, duszność lub ból w klatce piersiowej wymagają przerwania i odpowiedniej pilnej oceny. Gorący obrzęknięty staw z gorączką wymaga pilnej diagnostyki. Nie prowokuj bólu dla uzyskania wyniku.

### Stanowisko
Dynamometr ręczny o odpowiednim zakresie, pas stabilizacyjny, goniometr, taśma pomiarowa, stabilne siedzisko i formularz. Sprawdź stan urządzenia, jednostki, zerowanie i aktualność kalibracji zgodnie z instrukcją producenta. Jeżeli urządzenie pokazuje kgf, przelicz na N mnożąc przez 9,80665. Zaznacz punkt przyłożenia i mierz odległość od przyjętej osi. Ustal kierunek siły; nie zakładaj automatycznie kąta 90°. Stabilizacja pasem może ograniczyć wpływ siły badającego, lecz nie może uciskać struktur naczyniowo-nerwowych.

### Procedura A: izometryczne zgięcie łokcia
1. Pacjent siedzi z podpartym tułowiem, ramię przy tułowiu, łokieć około 90°, przedramię w ustalonej pozycji. Zapisz rzeczywiste kąty i pozycję.
2. Ustal oś orientacyjnie w okolicy nadkłykci; umieść czujnik na przedramieniu proksymalnie od nadgarstka, omijając bolesne miejsca.
3. Zmierz odległość do środka czujnika i ustaw kierunek oporu prostopadle do segmentu. Stabilizuj ramię bez wymuszania pozycji.
4. Przeprowadź próbę zapoznawczą submaksymalną. Poleć stopniowo naciskać na nieruchomy czujnik bez szarpnięcia i wstrzymywania oddechu.
5. U osoby zakwalifikowanej wykonaj przykładowo trzy próby po 3–5 sekund z odpoczynkiem 60–90 sekund, modyfikując protokół do tolerancji i celu. Zapisz każdą wartość oraz ból. Przerwij przy ostrym bólu, parestezjach, zawrotach głowy lub utracie stabilizacji.
6. Powtórz po stronie przeciwnej w identycznych warunkach, jeżeli jest to bezpieczne. Ustal z góry, czy raportujesz maksimum czy średnią.
7. Oblicz moment zewnętrzny czujnika; jeżeli celem jest moment netto mięśni, uwzględnij ciężar segmentu i inne siły według zwalidowanego protokołu. Bez korekcji opisz wynik jako moment od siły czujnika.

### Procedura B: wyprost kolana
Pacjent siedzi na stabilnym siedzisku z podpartym udem; ustal kąt kolana, np. 60° zgięcia licząc od pełnego wyprostu, o ile pozycja jest dozwolona. Czujnik umieść na przedniej powierzchni podudzia powyżej kostek, stabilizuj urządzenie pasem do odpowiednio wytrzymałego punktu. Nie naciskaj na miejsce urazu. Mierz odległość od przyjętej osi kolana do czujnika. Zastosuj analogiczną próbę zapoznawczą, kontroluj unoszenie uda i odchylenie tułowia. W razie ograniczeń pooperacyjnych odstąp lub zastosuj wyłącznie zatwierdzony protokół. Zapisz kąt biodra, kolana, ustawienie stopy, metodę korekcji grawitacyjnej i typ próby.

### Procedura C: demonstracja krótkiej i długiej dźwigni
Na modelu mechanicznym przyłóż 20 N kolejno w odległości 0,10 i 0,30 m prostopadle do segmentu. Momenty wyniosą 2 i 6 N·m. Następnie dla docelowych 6 N·m porównaj 60 N przy 0,10 m i 20 N przy 0,30 m. Nie przenoś tych wartości automatycznie na pacjenta. Na zdrowym ochotniku można demonstrować wyłącznie łagodny opór po kwalifikacji. Skrócenie dźwigni zmniejsza moment przy tej samej sile, ale nie gwarantuje zmniejszenia wszystkich obciążeń tkanek.

### Jakość pomiaru i interpretacja
| Problem | Skutek | Kontrola |
|---|---|---|
| Zmienny punkt czujnika | Zmiana momentu mimo tej samej siły | Zapis odległości i oznaczenie miejsca |
| Skośny kierunek siły | Błąd przy założeniu prostopadłości | Kontrola kąta i obliczenie sinusa |
| Ruch tułowia | Udział innych segmentów | Stabilizacja i obserwacja |
| Ból lub lęk | Ograniczona aktywacja | NRS, próba zapoznawcza, opis ograniczeń |
| Zmęczenie | Spadek kolejnych wyników | Odpoczynek, stała kolejność |
| Niedopasowanie osi | Zmiana efektywnej geometrii | Dokumentacja osi, procedura urządzenia |
| Brak korekcji ciężaru | Niepełny bilans momentów | Raportowanie rodzaju wyniku |

Przykład błędu: 150 N przy ramieniu 0,25 m daje 37,5 N·m. Błąd odległości 1 cm daje przy tej sile 1,5 N·m różnicy. Jeśli rzeczywisty kąt wynosi 60°, moment wynosi około 32,5 N·m, a nie 37,5. Nie interpretuj różnicy mniejszej niż znany błąd pomiarowy jako poprawy. Jeżeli dostępne są dane o SEM i zgodnym protokole, MDC95 = 1,96·√2·SEM; nie myl minimalnej wykrywalnej zmiany z klinicznie istotną zmianą. Normalizacja N·m/kg może ułatwiać porównania, ale nie usuwa wpływu proporcji ciała. Wskaźnik symetrii 100·wynik strony badanej/wynik strony odniesienia nie jest samodzielnym kryterium powrotu do sportu.

### Diagnostyka różnicowa obniżonego momentu
| Hipoteza | Dane wspierające | Dalsze postępowanie |
|---|---|---|
| Hamowanie bólowe | Ból podczas próby, zmienność zależna od pozycji | Ocena bólu, zakresu i tolerancji, bez wymuszania |
| Uszkodzenie mięśnia lub ścięgna | Uraz, krwiak, nagła utrata funkcji | Odstąp od maksymalnego testu, ocena lekarska |
| Neuropatia lub radikulopatia | Zmiana czucia, odruchów, wzorzec miotomalny | Badanie neurologiczne i odpowiednie skierowanie |
| Zanik lub dekondycja | Stopniowy spadek funkcji, unieruchomienie | Wywiad, pomiary funkcjonalne i plan kontroli |
| Ograniczenie mechaniczne | Ograniczony ROM, obrzęk, blokowanie | Badanie stawowe, diagnostyka według wskazań |
| Błąd techniczny | Niespójna geometria, kompensacja | Powtórzenie standaryzowanego pomiaru |

Żaden pojedynczy wynik momentu nie potwierdza etiologii. Rozpoznanie wymaga integracji wywiadu, badania i w razie wskazań diagnostyki dodatkowej.

```mermaid
flowchart TD
 A[Wywiad i zgoda] --> B{Czy test jest bezpieczny?}
 B -->|Nie| C[Odstąp i skieruj według pilności]
 B -->|Tak| D[Ustal pozycję i geometrię]
 D --> E[Próba zapoznawcza]
 E --> F{Objawy alarmowe lub nietolerancja?}
 F -->|Tak| C
 F -->|Nie| G[Pomiar i kontrola kompensacji]
 G --> H{Wynik technicznie wiarygodny?}
 H -->|Nie| D
 H -->|Tak| I[Oblicz moment i opisz ograniczenia]
 I --> J[Integracja z badaniem klinicznym]
```

## 3.3.3. Przypadek kliniczny, dokumentacja i samoocena

### Przypadek 1: asymetria po unieruchomieniu
Fikcyjny pacjent po zakończonym leczeniu urazu łokcia, dopuszczony do testu oporowego. Prawa strona: 100, 105, 110 N; lewa: 140, 145, 150 N. Ramię obu stron 0,25 m, kierunek prostopadły. Średnie momenty czujnika: 26,25 i 36,25 N·m. Wskaźnik symetrii 72,4%. Ból po prawej NRS 2/10, po lewej 0/10. Wniosek: niższa zdolność generowania momentu w badanej pozycji; nie można rozstrzygnąć, czy przyczyną jest zanik, hamowanie bólowe czy inny mechanizm. Ocenić ROM, funkcję i tolerancję obciążenia; powtórzyć identyczny protokół.

### Przypadek 2: pozorna poprawa
Pierwszy pomiar wyprostu kolana 120 N przy 0,30 m = 36 N·m. Drugi 150 N przy 0,24 m = 36 N·m. Siła czujnika wzrosła o 25%, moment nie zmienił się. Warunki pomiaru były różne; nie wolno wnioskować o poprawie siły mięśniowej. Należy odtworzyć pozycję i punkt czujnika.

### Przypadek 3: sytuacja alarmowa
Pacjent po nagłym urazie zgłasza trzask w okolicy ścięgna Achillesa i trudność odbicia stopy. Nie przeprowadzać maksymalnego wspięcia ani dynamometrii. Zabezpieczyć kończynę zgodnie z kompetencjami i skierować do pilnej oceny. Wynik momentu nie jest potrzebny do decyzji o bezpieczeństwie.

### Przykład dokumentacji SOAP (dane fikcyjne)
S: Pacjent zgłasza trudność podnoszenia przedmiotów po unieruchomieniu prawego łokcia; zgoda na próbę, ból spoczynkowy 0/10.
O: Siedzenie, łokieć 90°, przedramię w supinacji, czujnik stabilizowany pasem, ramię 0,25 m, siła prostopadła. Trzy próby po 4 s, przerwy 90 s. P: 100/105/110 N; L: 140/145/150 N. Średni moment czujnika P 26,25; L 36,25 N·m. Bez korekcji ciężaru kończyny. Ból P 2/10, L 0/10; bez widocznych kompensacji.
A: Asymetria momentu w określonym protokole; możliwy udział bólu i dekondycji. Brak podstaw do izolowanego rozpoznania uszkodzenia.
P: Uzupełnić ocenę funkcjonalną i ROM, dobrać dalsze postępowanie do tolerancji i ograniczeń, powtórzyć pomiar w porównywalnych warunkach.

### Stacja OSCE (12 minut)
Wyposażenie: dynamometr, pas, taśma, goniometr, karta. Zadanie: zakwalifikuj ochotnika, wykonaj bezpieczną próbę submaksymalną, oblicz moment, udokumentuj wynik.
Punktacja dydaktyczna: zgoda i wywiad 3; kwalifikacja i przeciwwskazania 4; pozycja i stabilizacja 4; pomiar geometrii 3; instrukcja i kontrola objawów 3; obliczenie z jednostką 3; interpretacja i dokumentacja 4. Razem 24. Proponowany próg 18/24 oraz brak błędu krytycznego. Błąd krytyczny: kontynuacja mimo alarmowego objawu, naruszenie ograniczeń pooperacyjnych lub niebezpieczna stabilizacja. Próg jest autorską propozycją, nie zwalidowanym standardem.

### Pytania kontrolne
1. Dlaczego moment może być zerowy przy niezerowej sile?
2. Oblicz moment dla 80 N, 0,35 m i kąta 30°.
3. Jak zmieni się moment po podwojeniu ramienia przy stałej sile prostopadłej?
4. Dlaczego dynamometr nie mierzy bezpośrednio siły pojedynczego mięśnia?
5. Podaj trzy źródła błędu pomiarowego.
6. Czy symetria 90% wyklucza chorobę obu kończyn?
7. Jak postąpić przy nagłej utracie funkcji po urazie?
8. Dlaczego maksymalny moment nie musi wystąpić przy największym ramieniu momentu?
9. Jak odróżnić MDC od klinicznie istotnej zmiany?
10. Jakie dane geometryczne należy zapisać?

Klucz: 1. Linia działania przechodzi przez oś w modelu płaskim. 2. 14 N·m. 3. Podwoi się. 4. Wynik obejmuje bilans oddziaływań wielu struktur. 5. Np. punkt czujnika, kąt, kompensacja. 6. Nie. 7. Przerwać obciążanie i skierować według pilności. 8. Zmienna aktywacja, długość, prędkość i geometria. 9. MDC dotyczy błędu pomiaru, istotność kliniczna znaczenia dla pacjenta. 10. Oś, kąty, punkt i kierunek siły, odległość, stabilizacja.

### Bibliografia i multimedia
Sprawdzenie dostępności źródeł: 29.12.2026. Odnośniki służą do samodzielnej lektury; nie kopiowano cudzych ilustracji. Nie potwierdzono indywidualnych licencji materiałów audiowizualnych, dlatego nie osadzono zewnętrznych filmów.
- Chen Z, Franklin DW. Muscle Moment Arm–Joint Angle Relations in the Hip, Knee, and Ankle: A Visualization of Datasets. Ann Biomed Eng. 2025;53:1757–1776. https://link.springer.com/article/10.1007/s10439-025-03735-w — wydawca oznacza jako open access; szczegółowe warunki ponownego użycia grafik wymagają sprawdzenia.
- Ingram D i wsp. Muscle moment-arms: a key element in muscle-force estimation. 2015. https://pubmed.ncbi.nlm.nih.gov/23998280/ — rekord bibliograficzny; nie zakładać otwartej licencji pełnego tekstu.
- The moment arms of the muscles spanning the glenohumeral joint: a systematic review. https://onlinelibrary.wiley.com/doi/full/10.1111/joa.12903 — przegląd naukowy, odnośnik.
- What is a moment arm? Calculating muscle effectiveness in biomechanical models using generalized coordinates. https://pmc.ncbi.nlm.nih.gov/articles/PMC4404026/ — metodologia modelowania, odnośnik.
- University of California San Diego (USA), Joint Moment Arm: https://muscle.ucsd.edu/refs/musintro/ma.shtml — materiał dydaktyczny, odnośnik; licencja reprodukcji niepotwierdzona.
- University of California San Diego, Muscle-Joint Interactions: https://muscle.ucsd.edu/refs/musintro/interaction.shtml — zależność momentu od kąta.
- University of Patras (Grecja), Neuromusculoskeletal Modeling, slajdy: https://eclass.upatras.gr/modules/document/file.php/EE917/Lectures/Lecture%204%20-%20Neuromusculoskeletal%20Modeling/3%20Neuromusculoskeletal%20Modeling.pdf — międzynarodowy materiał wizualny; wyłącznie odnośnik, licencja niepotwierdzona.

Materiał edukacyjny, nie zastępuje indywidualnej oceny klinicznej ani instrukcji producenta. Diagramy i przypadki są autorskimi przykładami dydaktycznymi.
