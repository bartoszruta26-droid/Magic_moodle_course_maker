# 7.4. Układ oddechowy – jak interpretować duszność w chorobie reumatycznej?

[Spis treści](../../course.md) · [7.3. Układ krążenia](../07-03/media.md) · [7.1. Skóra i błony śluzowe](../../7_1_skora_i_blony_sluzowe.md)

[Pytanie H5P](oddech.h5p) · [Karta SVG](badanie.svg) · [Edycja w diagrams.net](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

## Warsztat w parach • 15 minut

Rozwiąż pytanie H5P przed odsłonięciem klucza. Przeznacz cztery minuty na każdą kartę i trzy na informację zwrotną. Jedna osoba prowadzi rozmowę, druga odczytuje dane. Zamieńcie role po każdej karcie. Wszystkie dane są fikcyjne. W symulacji nie wstrzymuj oddechu, nie wychładzaj dłoni, nie wykonuj prób wysiłkowych ani rzeczywistych połączeń alarmowych.

### Karta A. Czy można poczekać na drugi pomiar?

Osoba z twardziną układową w trakcie wizyty nagle zaczyna odczuwać ciężką duszność w spoczynku. Odpowiada pojedynczymi słowami. Palce są zimne i blade. Na ekranie przez chwilę pojawia się 97%, po czym urządzenie traci sygnał.

**Zadanie.** Powiedz, co zrobisz w pierwszych sekundach i jakie zadanie powierzysz drugiej osobie.

**Klucz H5P – prawda.** Natychmiast wezwij pomoc zgodnie z procedurą placówki. Poza placówką w Polsce dzwoń pod 112 albo 999. Nie czekaj na ponowny odczyt. Oceń drożność dróg oddechowych, oddech, krążenie, świadomość i pozostałe zagrożenia w ramach swoich kompetencji. Pozostań przy osobie, pozwól jej przyjąć pozycję ułatwiającą oddychanie. Przy utracie reakcji i braku prawidłowego oddechu rozpocznij RKO i użyj AED, gdy będzie dostępny.

Druga osoba może równolegle zanotować czas początku i sprawdzić jakość sygnału. Skurcz naczyń palca ogranicza pulsacyjny przepływ wykorzystywany przez pulsoksymetr. Zimno, ruch, lakier i pigmentacja skóry mogą wpływać na dokładność. Odczyt nie rozstrzyga o przyczynie duszności ani nie mierzy stężenia dwutlenku węgla. Nawet stabilna wartość nie uzasadnia ignorowania ciężkich objawów.

**Przekazanie.** „Nagła duszność spoczynkowa od 10.20, mowa pojedynczymi słowami, twardzina układowa. Odczyt 97% krótkotrwały przy słabym sygnale, następnie brak odczytu. Wezwano pomoc. Pozostałe parametry w trakcie oceny”.

### Karta B. Stawy czy płuca?

Osoba z reumatoidalnym zapaleniem stawów od dwóch miesięcy wolniej pokonuje drogę do sklepu. Na pytanie o kolana odpowiada, że bolą jak zwykle. Dopiero przy pytaniu o przyczynę zatrzymania mówi o braku powietrza. Pojawił się suchy kaszel. W spoczynku rozmawia swobodnie. Osłuchowo w obu podstawach słychać drobne trzeszczenia w końcowej fazie wdechu.

**Zadanie.** Zbierz trzy informacje różnicujące i pokaż kolejność badania na modelu.

1. Porównaj tę samą czynność teraz i wcześniej. Ustal, czy postój wymusza ból, duszność czy osłabienie mięśni. Zapytaj o tempo pogorszenia, gorączkę, krwioplucie, ból w klatce, obrzęki, duszność na leżąco, narażenia i zmiany leków.
2. Po uzyskaniu zgody oceń w spoczynku możliwość mówienia, wysiłek oddechowy i symetrię ruchów klatki. Policz oddechy przez minutę. Zanotuj pozycję oraz czy pomiar saturacji odbywa się na powietrzu, czy podczas tlenoterapii.
3. W pozycji dobrze tolerowanej przez badanego przyłóż membranę stetoskopu bezpośrednio do skóry. Porównuj symetryczne pola od szczytów do podstaw z tyłu, po bokach i z przodu. Omijaj łopatki. Nie wymuszaj bolesnego ustawienia barków. Przerwij pogłębione oddychanie przy zawrotach głowy.
4. Opisz stronę, wysokość, fazę oddechu i powtarzalność zjawiska. Przekaż lekarzowi nową duszność i obustronne trzeszczenia podczas tej wizyty. Uwzględnij chorobę śródmiąższową płuc (ILD), zakażenie, zastój sercowy i działanie leków. Sam dźwięk nie potwierdza włóknienia.

**Do omówienia.** ACR i CHEST warunkowo zalecają badania czynnościowe płuc oraz tomografię wysokiej rozdzielczości (HRCT) w przesiewie u osób z wybranymi chorobami autoimmunologicznymi zagrożonych ILD. Badania czynnościowe obejmują spirometrię, objętości płuc i zdolność dyfuzyjną dla tlenku węgla (DLCO). W tej karcie objawy już występują, więc lekarz prowadzi diagnostykę ich przyczyny. Nie należy czekać na termin rutynowego przesiewu. Prawidłowa saturacja w spoczynku ani samo zdjęcie RTG nie wykluczają wczesnej ILD.

### Karta C. Dzienniczek pomiarów

Na pierwszej wizycie zapisano 96% na powietrzu. Na kolejnej 96% podczas tlenoterapii przez wąsy donosowe 2 l/min. Osoba podaje, że od wczoraj potrzebuje więcej tlenu niż zwykle.

**Zadanie.** Wyjaśnij, dlaczego identyczne liczby nie dowodzą stabilności. Zapisz rodzaj wsparcia, przepływ, źródło informacji o zmianie, częstość oddechów i tolerancję wysiłku według wywiadu. Ustal, czy zmiana była planowana. Nowe zwiększone zapotrzebowanie wymaga pilnej oceny lekarskiej, a ciężka duszność uruchomienia pomocy ratunkowej. Nie odłączaj tlenu dla porównania i nie zmieniaj samodzielnie przepływu poza zakresem uprawnień i procedurą.

```mermaid
flowchart TD
 A["Kaszel lub duszność"] --> B{"Ciężka duszność, sinica lub zaburzenia świadomości?"}
 B -->|Tak| C["Wezwij pomoc i rozpocznij ABCDE"]
 B -->|Nie| D{"Nagłe pogorszenie, krwioplucie lub ból w klatce?"}
 D -->|Tak| E["Natychmiastowa ocena lekarska"]
 E -->|Niestabilność| C
 D -->|Nie| F["Wywiad, częstość oddechów, SpO₂ i osłuchiwanie"]
 F --> G{"Nowe objawy lub spadek wydolności?"}
 G -->|Tak| H["Przekaż lekarzowi i ustal dalszą diagnostykę"]
 G -->|Nie| I["Sprawdź plan kontroli i ryzyko choroby płuc"]
 H --> J["Ustal termin i objawy alarmowe"]
 I --> J
```

### Ocena wykonania

Przyznaj po jednym punkcie za rozpoznanie alarmu, wezwanie pomocy bez zwłoki, ocenę wiarygodności pomiaru, odróżnienie duszności od bólu, symetryczne osłuchiwanie i zapis warunków tlenoterapii. Maksymalnie 6 punktów. H5P sprawdza osobno tylko decyzję z karty A. Oczekiwanie na kolejny wynik przy ciężkiej duszności lub przerwanie tlenoterapii dla próby wymaga zatrzymania symulacji i powtórki.

## Źródła i warunki użycia

Sprawdzono 31.12.2026. Poniżej podano odsyłacze do wydawców. Nie potwierdzono otwartej licencji na redystrybucję całości materiałów. Nie włączono do pakietu cudzych filmów, ilustracji ani tabel.

- PL · [Pacjent.gov.pl – Kiedy wezwać karetkę, PDF](https://pacjent.gov.pl/print/pdf/node/2575) – przećwicz zgłoszenie nasilonej duszności.
- EN · [Stanford Medicine 25 – Pulmonary Exam](https://med.stanford.edu/stanfordmedicine25/the25/pulmonary.html) – uczelniana demonstracja oglądania i opukiwania. Wskaż, co można ocenić bez obciążania stawów barkowych.
- EN · [ACR/CHEST – wytyczne 2023 dotyczące przesiewu i monitorowania ILD](https://pubmed.ncbi.nlm.nih.gov/38973714/) – odróżnij przesiew od diagnostyki osoby objawowej.
- EN · [FDA – Pulse Oximeters](https://www.fda.gov/medical-devices/products-and-medical-procedures/pulse-oximeters) – ograniczenia odczytu z palca.
- EN · [American Lung Association – Symptoms of Pulmonary Fibrosis](https://www.lung.org/lung-health-diseases/lung-disease-lookup/pulmonary-fibrosis/introduction/symptoms) – przełóż opis duszności na pytania o codzienne czynności.

## Uruchomienie H5P

Pakiet treści wymaga zainstalowanej biblioteki [H5P.TrueFalse 1.8](https://github.com/h5p/h5p-true-false/blob/master/library.json) i jej zależności. [Definicja pól](https://github.com/h5p/h5p-true-false/blob/master/semantics.json). Licencja MIT odnosi się do kodu biblioteki, którego nie załączono. Licencję treści pozostawiono nieokreśloną (U). Kontrola lokalna obejmuje integralność ZIP i odczyt obu plików JSON. Test na platformie docelowej pozostaje do wykonania. Sprawdź punkt za „Prawda”, zero za „Fałsz”, komentarze oraz ponowienie.
