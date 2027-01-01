# 8.5. CK, aldolaza, urykemia, HLA-B27

[Spis kursu](../../course.md) · [Pracownia 8.4](../08-04/media.md) · [Pytanie H5P](urykemia.h5p) · [Plansza SVG](badanie.svg) · [Edytowalna plansza XML](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

## Cztery wyniki, cztery decyzje

Pracujcie w parach. Najpierw rozwiążcie zadanie H5P. Następnie przeznaczcie po trzy minuty na każdą kartę. Jedna osoba odczytuje opis, druga wskazuje brakującą informację, pilność i ograniczenie testu. Po każdej karcie zamieńcie się rolami. Wszystkie przypadki są fikcyjne. W symulacji nie wykonujcie prób wysiłkowych.

### Karta 1. CK i sprawność

Od sześciu tygodni coraz trudniej wstać z niskiego fotela i umyć włosy. Kinaza kreatynowa (CK) mieści się w zakresie laboratorium. Zapytaj, czy zadanie przerywa ból, czy trudność w rozwinięciu siły. Jakich informacji o połykaniu i oddychaniu brakuje? Czy wynik wystarczy do zakończenia diagnostyki?

**Zmiana sytuacji.** Po intensywnym treningu u innej osoby pojawiły się wyjątkowo silne bóle mięśni, osłabienie i mocz koloru herbaty. Czy wolno zaplanować kontrolę dopiero po kilku dniach odpoczynku?

### Karta 2. Aldolaza i jakość próbki

Aldolaza jest powyżej granicy laboratorium, CK prawidłowa. W raporcie widnieje uwaga o hemolizie. Osoba badana pyta, czy ten wynik potwierdza zapalenie mięśni. Wskaż dwie przyczyny ostrożności i zaproponuj następny krok. Jak zmieniłaby się odpowiedź, gdyby narastało osłabienie mimo prawidłowych wyników?

### Karta 3. Urykemia w czasie napadu

W nocy wystąpił nagły ból pierwszego stawu śródstopno-paliczkowego. Staw jest czerwony, gorący i obrzęknięty. Urykemia wynosi 5,2 mg/dl. Jaką groźną przyczynę trzeba uwzględnić? Kiedy ponowne oznaczenie może pomóc, jeśli po ocenie lekarskiej podejrzenie dny pozostaje silne?

### Karta 4. HLA-B27 i oko

Ból pleców zaczął się w wieku 27 lat, trwa osiem miesięcy, budzi w drugiej połowie nocy i łagodnieje podczas ruchu. HLA-B27 ujemny. Od rana jedno oko boli, jest czerwone i źle toleruje światło. Który problem wymaga działania jeszcze dziś? Jak wyjaśnić znaczenie wyniku osobie oczekującej na konsultację reumatologiczną?

## Klucz dla prowadzącego

| Karta | Oczekiwana decyzja i uzasadnienie |
|---|---|
| 1 | Zapytaj o krztuszenie się, trudność połykania i duszność. Zapewnij ocenę lekarską postępującego osłabienia. W części miopatii zapalnych CK pozostaje prawidłowa. Przy ciężkiej duszności lub zagrożeniu drożności dróg oddechowych wezwij 112. W wariancie powysiłkowym przerwij wysiłek i zapewnij natychmiastową pomoc medyczną z powodu podejrzenia rabdomiolizy. |
| 2 | Aldolaza występuje także poza mięśniami szkieletowymi, a hemoliza może zaburzyć pomiar. Wyjaśnij z laboratorium przydatność wyniku i potrzebę powtórzenia oznaczenia. Izolowane podwyższenie nie ustala etiologii. Narastające osłabienie wymaga oceny niezależnie od enzymów. |
| 3 | Pilnie oceń możliwość septycznego zapalenia stawu. Podejrzenie wymaga natychmiastowego skierowania w trybie ostrym. Urykemia podczas napadu może się obniżyć. Przy silnym podejrzeniu dny i wyniku poniżej 6 mg/dl NICE zaleca powtórzenie pomiaru co najmniej dwa tygodnie po ustąpieniu napadu. Termin licz od ustąpienia objawów. |
| 4 | Ból oka, zaczerwienienie i światłowstręt sugerują m.in. ostre zapalenie przedniego odcinka błony naczyniowej. Zorganizuj niezwłoczną ocenę okulistyczną tego samego dnia. Ujemny HLA-B27 nie wyklucza spondyloartropatii osiowej. Wynik dodatni również sam nie potwierdziłby rozpoznania. |

Za każdą kartę przyznaj po jednym punkcie za rozpoznanie ograniczenia testu, trafne pytanie uzupełniające i właściwą decyzję (łącznie 12). Powtórz stację niezależnie od sumy, jeśli zdający odracza pomoc przy podejrzeniu rabdomiolizy, zakażenia stawu lub ostrych objawach ocznych.

## Schemat do karty 3

~~~mermaid
flowchart TD
 A["Nagły ból i obrzęk stawu"] --> B["Pilna ocena kliniczna"]
 B --> C{"Podejrzenie zakażenia stawu?"}
 C -->|Tak| D["Natychmiastowe skierowanie w trybie ostrym"]
 C -->|Nie| E{"Podejrzenie dny?"}
 E -->|Nie| F["Diagnostyka innych przyczyn"]
 E -->|Tak| G{"Urykemia poniżej 6 mg/dl podczas napadu?"}
 G -->|Tak| H["Przy silnym podejrzeniu powtórz co najmniej 2 tygodnie po ustąpieniu napadu"]
 G -->|Nie| I["Oceń zgodność z obrazem klinicznym"]
 H --> I
 I -->|Nadal niejasne| J["Lekarz rozważa badanie płynu stawowego"]
~~~

**Sprawdzenie rozumienia.** Napad zaczął się 2 marca, ustąpił 8 marca. Przy utrzymującym się silnym podejrzeniu dny i niskim wyniku z czasu napadu najwcześniejszy termin kontrolny według wskazanego odstępu to 22 marca. Nawrót gorącego obrzęku wymaga ponownej pilnej oceny bez oczekiwania na termin badania.

## Materiały źródłowe i zadania

- [Pacjent.gov.pl – Dna moczanowa](https://pacjent.gov.pl/dna-moczanowa-jak-o-siebie-dbac) oraz [American College of Rheumatology – Gout](https://rheumatology.org/patients/gout). Ułóż po polsku dwa zdania o różnicy między hiperurykemią a napadem dny.
- [NICE NG219, punkty 1.1.3–1.1.8](https://www.nice.org.uk/guidance/ng219/resources/gout-diagnosis-and-management-pdf-66143783599045#page=6). Sprawdź kolejność decyzji na schemacie.
- [NICE NG65](https://www.nice.org.uk/guidance/ng65/resources/spondyloarthritis-in-over-16s-diagnosis-and-management-1837575441349#page=7). Odszukaj zalecenie 1.1.12 dotyczące oka oraz ograniczenia HLA-B27.
- [University of Michigan, MLabs – Aldolase](https://mlabs.umich.edu/tests/aldolase). Sprawdź wpływ hemolizy. Do interpretacji używaj zakresu laboratorium wykonującego badanie.
- [ARUP Consult – Inflammatory Myopathies](https://arupconsult.com/content/inflammatory-myopathies). Wyjaśnij możliwą rozbieżność między CK a osłabieniem.
- [CDC – Signs and Symptoms of Rhabdomyolysis](https://www.cdc.gov/niosh/rhabdo/signs-symptoms/). Wymień objawy wymagające działania po wysiłku.

## Prawa i kontrola techniczna

Stan sprawdzenia 1 stycznia 2027 r. Materiały instytucji są linkowane u wydawców. Nie potwierdzono otwartej licencji na redystrybucję całego zestawu źródeł. Scenariusze i grafiki opracowano samodzielnie. Pakiet zawiera treść z oznaczeniem U (licencja nieokreślona). Licencja MIT w [manifeście H5P.TrueFalse 1.8](https://github.com/h5p/h5p-true-false/blob/master/library.json) dotyczy kodu biblioteki. Platforma musi mieć tę bibliotekę i jej zależności.

Sprawdzono ZIP, CRC, oba dokumenty JSON, pola ćwiczenia względem [semantyki biblioteki](https://github.com/h5p/h5p-true-false/blob/master/semantics.json) i składnię XML obu plansz. Pozostaje test importu i działania. Oczekiwane wyniki to 1/1 za „Fałsz” i 0/1 za „Prawda”. Sprawdź także komentarze po odpowiedzi i ponowienie próby.
