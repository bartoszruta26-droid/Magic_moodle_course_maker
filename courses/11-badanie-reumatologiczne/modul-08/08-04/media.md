# 8.4. ANCA, dopełniacz i przeciwciała antyfosfolipidowe

[Spis](../../course.md) · [Poprzednia pracownia](../08-03/media.md) · [Zadanie H5P](apl.h5p) · [Plansza SVG](badanie.svg) · [Edycja w diagrams.net](badanie.drawio.xml) · [Źródło Mermaid](decyzja.mmd)

## Pracownia decyzji klinicznych, 15 minut

W parach przeznaczcie po cztery minuty na każdą fikcyjną kartę. Jedna osoba przekazuje wynik i proponuje działanie, druga wskazuje brakującą informację oraz ryzyko pomyłki. Zamieńcie role po każdej karcie. Przez ostatnie trzy minuty porównajcie odpowiedzi z kluczem. Wykonajcie zadanie H5P przed odsłonięciem odpowiedzi.

### Karta A. Ujemny wynik sprzed tygodnia

Osoba badana przynosi ujemne wyniki przeciwciał przeciw proteinazie 3 (PR3) i mieloperoksydazie (MPO). Dziś pojawiły się krwioplucie i narastająca duszność. Wczoraj wykryto krew w moczu. Co robisz najpierw? Które dane przekażesz dyspozytorowi? Czy powtarzanie serologii może poczekać?

### Karta B. Zmiana w czasie

U osoby z toczniem C3 spadło z 1,08 do 0,68 g/l (zakres pracowni 0,90–1,80), C4 z 0,21 do 0,13 g/l (0,10–0,40). Nie ma aktualnego badania moczu. Wskaż, który składnik spadł poniżej normy. Jakich informacji potrzebujesz przed oceną aktywności choroby? Jak zmieniłaby się pilność przy nowym skąpomoczu i obrzękach?

### Karta C. Dwa dodatnie wyniki

Przeciwciała antykardiolipinowe IgG wykryto dwukrotnie w odstępie ośmiu tygodni. Brakuje informacji o zakrzepicy i przebiegu ciąż. Czy odstęp dokumentuje trwałość według kryteriów ACR/EULAR? O co zapytasz i czego nie zalecisz na podstawie tych danych?

## Klucz dla prowadzącego

| Karta | Oczekiwana decyzja | Uzasadnienie |
|---|---|---|
| A | Przerwij ćwiczenie, wezwij 112. Podaj miejsce, stan świadomości, oddech, początek objawów i krwioplucie. | Możliwe jest krwawienie płucne, ale także zatorowość lub zakażenie. Ujemne ANCA nie wykluczają zapalenia naczyń. Nie czekaj na ponowne oznaczenie. |
| B | Oba wyniki spadły, tylko C3 jest poniżej zakresu. Sprawdź objawy, ciśnienie, kreatyninę z eGFR, osad moczu i ilościowo białkomocz. Nowy skąpomocz z obrzękami wymaga pilnej oceny lekarskiej tego samego dnia. | Zużycie dopełniacza może towarzyszyć aktywności tocznia. Sam spadek nie rozpoznaje zapalenia nerek ani nie wyznacza dawki leków. |
| C | Osiem tygodni to za krótko. Ustal daty, metodę, miano, udokumentowane incydenty zakrzepowe i powikłania położnicze. Nie rozpoczynaj samodzielnie leczenia przeciwkrzepliwego. | Do wykazania trwałości potrzeba dodatnich oznaczeń w odstępie co najmniej 12 tygodni. Ocena ostrej zakrzepicy nie może czekać na kontrolę. |

W karcie A dopytaj po zabezpieczeniu chorego, czy opis dotyczył swoistości PR3/MPO, czy jedynie wzoru fluorescencji. Wzór cytoplazmatyczny lub okołojądrowy nie określa jednoznacznie antygenu. W karcie C odróżnij antykoagulant toczniowy badany metodami krzepnięciowymi od oznaczeń przeciwciał antykardiolipinowych i przeciw β2-glikoproteinie I. Leki przeciwkrzepliwe mogą utrudniać interpretację antykoagulantu toczniowego. Zgłoś je laboratorium i lekarzowi, nie odstawiaj ich samodzielnie. Kryteria klasyfikacyjne służą tworzeniu porównywalnych grup badawczych. Indywidualne rozpoznanie wymaga oceny lekarskiej.

**Ocena:** po jednym punkcie za decyzję, uzasadnienie i wskazanie ograniczenia wyniku w każdej karcie (maksymalnie 9). Odroczenie wezwania pomocy w karcie A wymaga ponownego przećwiczenia stacji niezależnie od sumy.

~~~mermaid
flowchart TD
 A["Wynik serologii"] --> B{"Krwioplucie z dusznością?"}
 B -->|Tak| C["112 bez oczekiwania na badania"]
 B -->|Nie| D{"Inne ostre objawy narządowe?"}
 D -->|Tak| E["Pilna ocena lekarska"]
 D -->|Nie| F{"Co wymaga wyjaśnienia?"}
 F -->|ANCA| G["PR3 i MPO oraz obraz kliniczny"]
 F -->|C3 i C4| H["Trend i ocena nerek"]
 F -->|aPL| I["Wywiad i trwałość wyniku"]
~~~

## Materiały do pracy i prawa do wykorzystania

- [Uniwersytet Medyczny we Wrocławiu – Hematologia dla studentów medycyny, s. 110](https://wydawnictwo.umw.edu.pl/download.php?file=hematologia_dla_studentow.pdf#page=110) – odszukaj polskie nazwy badań aPL.
- [Portal Ministerstwa Zdrowia – zespół antyfosfolipidowy](https://chorobyrzadkie.gov.pl/pl/choroby-rzadkie/80) – przygotuj dwuzdaniowe wyjaśnienie dla osoby badanej.
- [ACR/EULAR 2023 – klasyfikacja APS](https://rheumatology.org/api/asset/blt0be481ccff13699a#page=3) – sprawdź definicję trwałości i uwagi o antykoagulacji.
- [EULAR – aktualizacja zaleceń dotyczących zapaleń naczyń związanych z ANCA](https://ard.bmj.com/content/early/2023/03/16/ard-2022-223764) – przeczytaj zalecenie dotyczące testów PR3 i MPO.
- [MedlinePlus – badanie dopełniacza](https://medlineplus.gov/lab-tests/complement-blood-test/) – porównaj przyczyny obniżenia składowych.
- [NHS – krwioplucie](https://www.nhs.uk/symptoms/coughing-up-blood/) – wskaż objawy alarmowe. W Polsce w sytuacji zagrożenia użyj numeru 112.

Materiały zewnętrzne udostępniono wyłącznie jako odnośniki do wydawców. Nie potwierdzono wspólnej otwartej licencji na reprodukcję. Plansza, diagram i scenariusze są autorskie. Nie dołączono cudzych plików.

## Kontrola techniczna

Pakiet zawiera jedno pytanie i wymaga [H5P.TrueFalse 1.8](https://github.com/h5p/h5p-true-false/blob/master/library.json) wraz z zależnościami na platformie. Licencja treści U (nieokreślona). Sprawdzono strukturę ZIP, CRC i oba dokumenty JSON. Do wykonania pozostaje import testowy, ocena „Fałsz” za 1 punkt, „Prawda” za 0 oraz próba ponowienia.
