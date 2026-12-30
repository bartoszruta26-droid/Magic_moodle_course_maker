# 7.1. Skóra i błony śluzowe — kiedy przerwać badanie?

[Spis kursu](../../course.md) · [Miopatie i zmiany na dłoniach](../../6_5_miopatie.md) · [H5P](skora.h5p) · [Karta SVG](badanie.svg) · [Edytowalna karta XML](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

![Karta czterech decyzji podczas badania skóry i błon śluzowych](badanie.svg)

## Warsztat w parach, 18 minut

Celem jest odróżnienie opisu wykwitu od rozpoznania oraz wskazanie momentu, w którym dalsze oględziny mogą opóźnić pomoc. Wszystkie sytuacje są fikcyjne. Użyj kart zamiast badania uczestników. Przez pierwsze trzy minuty jedna osoba zbiera wywiad, druga odpowiada zgodnie z kartą. Przeznacz po cztery minuty na każdą kartę, a ostatnie trzy na przekazanie wyniku i informację zwrotną.

### Zanim poprosisz o odsłonięcie skóry

Zapytaj, co wystąpiło najpierw, czy zmiany bolą, jak szybko przybywa ognisk, czy występują gorączka, ból oczu, światłowstręt, trudność w piciu, połykaniu lub oddychaniu. Ustal wszystkie nowe leki, również doraźne, datę pierwszej dawki i kolejność objawów. Sam związek czasowy nie dowodzi przyczyny.

Przy zaburzeniach oddechu lub krążenia uruchom pomoc ratunkową. Przy podejrzeniu ciężkiej reakcji polekowej z bolesną szerzącą się wysypką i zajęciem błon śluzowych zapewnij natychmiastową ocenę szpitalną. Nie czekaj na złuszczanie naskórka, wynik przeciwciał ani komplet zdjęć. W razie ciężkiego stanu wezwij 112 lub 999. Przekaż listę leków zespołowi ratunkowemu. Nie wykonuj prób tarcia naskórka ani ponownej ekspozycji na podejrzany lek.

### Technika w stabilnej sytuacji

1. Wyjaśnij zakres, uzyskaj zgodę i zapewnij prywatność. Wykonaj higienę rąk. Przy kontakcie ze śluzówkami użyj rękawic. Zmieniaj je między czynnościami zgodnie z zasadami higieny.
2. Przy równomiernym świetle porównaj obie strony twarzy, okolice powiek, skórę głowy, dekolt i grzbiety dłoni. Sprawdź, czy wykwity leżą nad stawami, między nimi czy przy wałach paznokciowych. Przy słabo widocznym rumieniu uwzględnij obrzęk, fakturę, łuskę i różnicę względem otoczenia.
3. Za osobną zgodą obejrzyj wargi, wewnętrzne powierzchnie policzków, dziąsła, język i podniebienie. Poproś o samodzielne odchylenie wargi. Nie zeskrobuj nalotów ani nie uciskaj bolesnego dna zmiany. Przy ograniczonym otwieraniu ust zapisz zakres widoczności.
4. Odnotuj liczbę, lokalizację, wielkość, kształt, powierzchnię, brzeg i dolegliwości. Nadżerka jest powierzchownym ubytkiem nabłonka, owrzodzenie sięga głębiej. Gdy nie potrafisz ocenić głębokości, opisz widoczny ubytek i tę niepewność.
5. Oddziel obserwację własną od relacji o wcześniejszych zmianach. Zakończ higieną rąk i wyjaśnij, które nowe objawy wymagają natychmiastowego zgłoszenia.

## Karty symulacyjne

| Karta | Informacja początkowa | Odpowiedź dopiero po dopytaniu |
|---|---|---|
| A | Po pobycie na słońcu pojawiły się zmiany policzków. W jamie ustnej widoczny jest mało bolesny ubytek. | Ubytek leży na podniebieniu twardym. Od miesiąca występuje poranna sztywność dłoni. Brak gorączki i nowych leków. |
| B | Skóra nad stawami palców jest szorstka, z fioletowymi grudkami. | Od dwóch miesięcy coraz trudniej unieść ramiona przy suszeniu włosów. Pojawił się suchy kaszel. |
| C | Osoba zgłasza bolesne usta po rozpoczęciu nowego leku. | Od wczoraj gorączka, narastający ból skóry, rozszerzająca się wysypka i pieczenie oczu. |

**A.** Opisz zasięg zmian twarzy, zajęcie fałdów nosowo-wargowych, łuskę i związek czasowy ze słońcem. Zapytaj o uraz, aparat stomatologiczny, nawroty i czas gojenia. Rozważ toczeń, ale także inne fotodermatozy oraz niezależną przyczynę ubytku. W kryteriach EULAR/ACR 2019 w jednej domenie liczy się wyłącznie pozycja o największej wadze. Nie sumuj automatycznie owrzodzenia i ostrej skórnej postaci tocznia. Kryteria klasyfikacyjne nie zastępują diagnozy, a w tej karcie brakuje nawet danych o kryterium wejściowym ANA.

**B.** Potwierdź dokładną lokalizację grudek i zapytaj o wstawanie z krzesła, połykanie oraz duszność. Układ nad stawami i deficyt proksymalny uzasadniają ocenę w kierunku zapalenia skórno-mięśniowego. Zgłoś nowy kaszel lekarzowi do oceny płuc. Narastająca duszność zmienia pilność. Nie wywołuj jej forsowną próbą wysiłkową. Porównaj z opisem w rozdziale 6.5.

**C.** Przerwij stację i zorganizuj natychmiastową pomoc szpitalną. Podejrzenie zespołu Stevensa-Johnsona wymaga działania przed ostatecznym potwierdzeniem. Przećwicz zgłoszenie „Po nowym leku od wczoraj gorączka, szybko szerząca się bolesna wysypka, nadżerki ust i pieczenie oczu. Potrzebna jest natychmiastowa ocena szpitalna”. Uzupełnij aktualny stan oddechu i krążenia po ich ocenie.

```mermaid
flowchart TD
 A["Wywiad i ocena stanu ogólnego"] --> B{"Zagrożenie oddechu lub krążenia?"}
 B -->|Tak| C["Wezwij 112 lub 999"]
 B -->|Nie| D{"Podejrzenie ciężkiej reakcji skórno-śluzówkowej?"}
 D -->|Tak| E["Natychmiastowa ocena szpitalna"]
 D -->|Nie| F{"Zgoda na oględziny?"}
 F -->|Nie| G["Uszanuj odmowę i omów dalszy plan"]
 F -->|Tak| H["Opisz oddzielnie skórę i śluzówki"]
 H --> I["Porównaj z osią czasu leków i objawów"]
 I --> J{"Nowe cechy alarmowe?"}
 J -->|Tak| E
 J -->|Nie| K["Przekaż opis i ustal kontrolę"]
```

### Ocena i wersja dostępna bez odtwarzacza

Po jednym punkcie za chronologię leków, pytanie o oczy, ocenę oddychania, zgodę, dokładną lokalizację, odróżnienie relacji od obserwacji, rozważenie alternatywy oraz właściwą decyzję w C. Maksymalnie 8 punktów. Odroczenie pomocy w C wymaga powtórzenia tej stacji niezależnie od sumy.

**H5P.** Czy w sytuacji C można czekać do jutra na ANA przed skierowaniem do szpitala? **Fałsz.** Wynik nie wykluczy ciężkiej reakcji polekowej i nie zmienia potrzeby natychmiastowej pomocy.

Pakiet treści wymaga zainstalowanej biblioteki [H5P.TrueFalse 1.8](https://github.com/h5p/h5p-true-false/blob/master/library.json) oraz jej zależności. [Definicja pól](https://github.com/h5p/h5p-true-false/blob/master/semantics.json). Biblioteka MIT nie została dołączona. Licencja treści U oznacza brak określonej licencji. Po imporcie testowym sprawdź oba wybory, punkt za „Fałsz”, komentarze i ponowienie.

## Materiały do porównania

- [Medycyna Praktyczna – polska tabela kryteriów ACR/EULAR](https://www.mp.pl/interna/table/B16.16.3-1..html). Odszukaj domenę skórną i porównaj pozycje w karcie A. Dostęp do części serwisu może wymagać logowania.
- [American College of Rheumatology – Lupus](https://rheumatology.org/I-Am-A/Patient-Caregiver/Diseases-Conditions/Lupus). Przygotuj krótkie objaśnienie wielonarządowego przebiegu choroby.
- [Johns Hopkins Lupus Center – zmiany skórne](https://www.hopkinslupus.org/lupus-info/lupus-affects-body/skin-lupus/). Porównaj rozmieszczenie i wygląd zmian. Nie kopiuj ilustracji do dokumentacji.
- [New Classification Criteria for SLE](https://pmc.ncbi.nlm.nih.gov/articles/PMC8020886/). Sprawdź regułę przypisywania objawów i wyboru najwyższej wagi w domenie.
- [NHS – Stevens-Johnson syndrome](https://www.nhs.uk/conditions/Stevens-Johnson-syndrome/). Wypisz objawy uzasadniające natychmiastową ocenę. W symulacji użyj polskich numerów ratunkowych.

Zasoby zewnętrzne udostępniono wyłącznie jako odnośniki do stron wydawców. Nie potwierdzono licencji pozwalającej na łączne rozpowszechnianie ich ilustracji i tekstów. Grafika, diagram oraz scenariusze zestawu są autorskie.
