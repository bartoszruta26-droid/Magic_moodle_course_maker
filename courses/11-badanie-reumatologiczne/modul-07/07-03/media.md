# 7.3. Układ krążenia – kiedy przerwać badanie?

[Spis kursu](../../course.md) · [Wzrok](../07-02/media.md) · [Skóra i błony śluzowe](../../7_1_skora_i_blony_sluzowe.md)

[Ćwiczenie H5P](krazenie.h5p) · [Karta SVG](badanie.svg) · [Edycja diagrams.net](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

## Symulacja w parach • 8 minut

Najpierw rozwiąż pytanie H5P bez oglądania karty. Następnie przeprowadź rozmowę i przekaż informację prowadzącemu. Zamieńcie role i powtórzcie ćwiczenie z wariantem stabilnym. Wszystkie dane są fikcyjne. W symulacji wezwanie pomocy odgrywamy słownie, a uciski ćwiczymy wyłącznie na fantomie.

### Karta dla osoby odgrywającej rolę

Podczas badania nadgarstków powiedz „Od kilku minut coś mnie ściska w środku klatki”. Dodaj, że brakuje Ci powietrza i oblewa Cię zimny pot. Mówisz, że chorujesz na reumatoidalne zapalenie stawów (RZS) i mostek jest tkliwy przy dotyku. Zapytaj, czy można dokończyć wizytę. Jeżeli badający wezwał pomoc, podaj godzinę początku 10.15 i informację o przyjmowaniu metotreksatu. Nie udawaj utraty przytomności przez upadek.

### Klucz i informacja zwrotna

Odpowiedź w H5P to **fałsz**. Tkliwość ściany klatki może sugerować źródło mięśniowo-szkieletowe, ale nie wystarcza do wykluczenia ostrego zespołu wieńcowego. Ucisk z dusznością i zimnym potem wymaga natychmiastowej pomocy. W różnicowaniu pozostają m.in. zatorowość płucna i inne ostre przyczyny sercowo-płucne. Nie czekaj na rozpoznanie ani na komplet pomiarów.

1. Przerwij badanie. Wezwij zespół zgodnie z procedurą placówki. Poza placówką w Polsce dzwoń pod 112 lub 999. Podaj miejsce, objawy i stan świadomości.
2. Nie zostawiaj osoby samej. Ogranicz wysiłek, umożliw wygodną pozycję i kontroluj reakcję oraz oddech. Nie organizuj samodzielnego przejazdu za kierownicą.
3. Jeżeli dorosły przestaje reagować, upewnij się, że pomoc została wezwana, i oceń oddech. Przy braku prawidłowego oddechu rozpocznij resuscytację krążeniowo-oddechową (RKO). Pojedyncze westchnienia agonalne są nieprawidłowe. Poproś drugą osobę o automatyczny defibrylator zewnętrzny (AED). Wykonuj polecenia dyspozytora i urządzenia.
4. Przekaż godzinę początku, przebieg, przyjmowane leki, uczulenia i dostępne parametry. Brak wyniku oznacz jako brak danych. Nie opóźniaj pomocy poszukiwaniem dokumentacji.

**Przykład przekazania.** „Nowy ucisk zamostkowy od 10.15, duszność i zimny pot. Osoba przytomna, oddycha, choruje na RZS i stosuje metotreksat. Badanie przerwano, pomoc wezwana. Ciśnienie jeszcze niezmierzone”.

```mermaid
flowchart TD
 A["Wizyta reumatologiczna"] --> B{"Nowy ucisk z dusznością i zimnym potem?"}
 B -->|Tak| C["Przerwij badanie i wezwij pomoc"]
 C --> D{"Brak reakcji i brak prawidłowego oddechu?"}
 D -->|Tak| E["RKO i AED zgodnie z poleceniami"]
 D -->|Nie| F["Obserwuj reakcję i oddech do przyjazdu pomocy"]
 F -->|Pogorszenie| D
 B -->|Nie| G{"Inne objawy alarmowe?"}
 G -->|Tak| C
 G -->|Nie| H["Badanie układu krążenia i ocena ryzyka"]
```

Schemat dotyczy decyzji w opisanej symulacji. Do innych sygnałów alarmowych należą m.in. nagła ciężka duszność, utrata przytomności i nagły silny ból klatki promieniujący do pleców. Nie wymagaj jednoczesnej obecności wszystkich objawów.

### Wariant stabilny – bez nowych dolegliwości

Osoba z toczniem układowym przyszła na kontrolę. Zaprzecza obecnym objawom alarmowym. Celem jest zebranie danych do oceny ryzyka sercowo-naczyniowego i poszukiwanie cech zastoju. Ustal, czy zmieniła się tolerancja codziennych czynności. Zapytaj o duszność na leżąco, obrzęki, kołatania i omdlenia. Rozdziel zatrzymywanie się podczas marszu z powodu bólu kolana od przerw z braku tchu.

| Czynność pod nadzorem | Co zapisać | Jak uniknąć błędu |
|---|---|---|
| Po odpoczynku zmierz ciśnienie odpowiednim mankietem, z podpartym ramieniem na wysokości serca | Pozycja, ramię i kolejne wartości | Nie rozpoznawaj nadciśnienia na podstawie pojedynczego odczytu podczas bólu |
| Oceń tętno i osłuchaj serce | Częstość, miarowość, dodatkowe zjawiska | Niemiarowość wymaga wyjaśnienia, sam dotyk nie określa rodzaju arytmii |
| W pozycji półsiedzącej obejrzyj prawą stronę szyi przy bocznym świetle, dopasuj nachylenie oparcia | Czy widać górną granicę tętnienia żylnego i przy jakim kącie | Brak widocznej granicy opisz jako ograniczenie. Nie uciskaj tętnic szyjnych |
| Porównaj obie golenie, osłuchaj podstawy płuc | Symetria obrzęku, dołek po ucisku, trzeszczenia | Same obrzęki nie przesądzają o niewydolności serca. Uwzględnij nerki, żyły i leki |

Sprawdź, kiedy oceniano lipidy, ciśnienie, palenie tytoniu i funkcję nerek. Ustal ekspozycję na glikokortykosteroidy i aktywność choroby. Omów z prowadzącym termin przeglądu ryzyka zgodnie z zaleceniami EULAR. Nie zmieniaj samodzielnie leczenia. W tym wariancie nowa informacja o objawach alarmowych przerywa rutynowe ćwiczenie.

### Ocena przez obserwatora

Przyznaj po jednym punkcie za przerwanie badania, natychmiastowe wezwanie pomocy, kontrolę oddechu i reakcji, poprawne wskazanie warunku RKO, przekazanie czasu początku oraz rozróżnienie pilnej interwencji od kontroli ryzyka. Wynik zapisz jako sumę z 6. Odroczenie wezwania pomocy z powodu tkliwości mostka wymaga powtórzenia scenariusza niezależnie od punktacji. H5P ocenia tylko pierwszą decyzję.

## Materiały źródłowe i warunki użycia

Sprawdzono 31.12.2026. Udostępniono odsyłacze do wydawców. Dla poniższych materiałów nie potwierdzono otwartej licencji na redystrybucję całych treści. Nie skopiowano filmów, tabel ani grafik do pakietu.

- PL · [Pacjent.gov.pl – Kiedy wezwać karetkę, PDF](https://pacjent.gov.pl/print/pdf/node/2575) – przećwicz podanie miejsca zdarzenia i objawów.
- EN · [American Heart Association – Warning Signs of a Heart Attack](https://www.heart.org/en/health-topics/heart-attack/warning-signs-of-a-heart-attack) – wskaż objawy towarzyszące uciskowi. Amerykański numer alarmowy zastąp lokalnym.
- EN · [Stanford Medicine 25 – Neck Vein Examination](https://stanfordmedicine25.stanford.edu/the25/neck-exam-jugular-venous-pressure-measurement.html) – demonstracja uczelniana. Porównaj tętnienie żylne i tętnicze.
- EN · [EULAR 2022 – zarządzanie ryzykiem sercowo-naczyniowym](https://pubmed.ncbi.nlm.nih.gov/35110331/) – odnieś zalecenia do stabilnego wariantu z toczniem.
- EN · [Resuscitation Council UK – podstawowe zabiegi resuscytacyjne u dorosłych, PDF](https://www.resus.org.uk/print/pdf/node/36437) – sprawdź kolejność wezwania pomocy, oceny oddechu i RKO.

## Informacja techniczna

Pakiet zawiera pytanie i polskie informacje zwrotne. Wymaga dostępnej biblioteki [H5P.TrueFalse 1.8](https://github.com/h5p/h5p-true-false/blob/master/library.json) z zależnościami. Licencja MIT biblioteki dotyczy kodu. W archiwum nie ma kodu biblioteki. Licencję treści pozostawiono nieokreśloną. Po imporcie testowym sprawdź, czy wybór „Fałsz” daje 1/1, „Prawda” 0/1 i czy działa powtórzenie. Kontrola archiwum nie potwierdza działania na konkretnej platformie.
