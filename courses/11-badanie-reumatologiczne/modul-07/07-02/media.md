# 7.2. Wzrok — jak pilnie potrzebna jest pomoc?

[Spis kursu](../../course.md) · [Skóra i błony śluzowe](../07-01/media.md) · [Różnicowanie bólu](../../6_6_roznicowanie_bolu.md)

[Ćwiczenie H5P](wzrok.h5p) · [SVG](badanie.svg) · [Karta do edycji w diagrams.net](badanie.drawio.xml) · [Mermaid](decyzja.mmd)

![Priorytety oceny wzroku i przekazania zgłoszenia](badanie.svg)

## Warsztat w parach • 18 minut

Celem jest rozpoznanie sytuacji, w której zakończenie badania stawów musi ustąpić miejsca pilnej ocenie wzroku. Przeznaczcie po cztery minuty na każdą kartę, trzy na przekazanie zgłoszenia i trzy na informację zwrotną. Wszystkie przypadki są fikcyjne. Wyniki odczytajcie z kart. Nie prowokujcie bólu światłem i nie stosujcie kropli podczas symulacji.

### Pierwsza minuta

1. Ustal, czy obraz zniknął, zamazał się, podwoił czy został przesłonięty w części pola. Zapytaj o ostatni moment prawidłowego widzenia i czas trwania zaburzenia. Jeśli objaw ustąpił, zachowaj tę informację wraz z godziną początku.
2. Ustal stronę. Zapytaj, czy podczas epizodu osoba sprawdzała każde oko osobno. Jeśli nie, zapisz niepewność. Nie wyciągaj wniosku o prawidłowym widzeniu obu oczu na podstawie czytania obojgiem.
3. Zapytaj o ból, zaczerwienienie, światłowstręt, nowe błyski, męty i zasłonę przed okiem. Dopytaj o uraz, soczewki kontaktowe, zabieg, immunosupresję i przebyte zapalenia oka. Ustal, czy jednocześnie wystąpiły zaburzenia mowy lub osłabienie kończyny.
4. U osoby po 50. roku życia z nowym bólem głowy zapytaj o tkliwość skóry głowy, ból lub męczenie się żuchwy podczas żucia i sztywność obręczy. Nowe objawy wzrokowe w takim kontekście wymagają natychmiastowej oceny. Nie czekaj na OB, CRP ani na powtórzenie epizodu.

### Badanie przesiewowe w stabilnej sytuacji

Za zgodą, jeżeli nie opóźnia to pomocy, sprawdź ostrość każdego oka osobno. Ustaw tablicę w odległości określonej dla danego testu, zapewnij równe oświetlenie i zapytaj o zwykłą korekcję do dali. Zasłoń drugie oko bez ucisku. Powtórz po zmianie strony. Zapisz rodzaj tablicy, odległość, korekcję, wynik oddzielnie dla oka prawego i lewego oraz ograniczenia współpracy. Jeżeli nie masz odpowiedniej tablicy, nie przeliczaj czytania telefonu na wynik Snellena.

Oceń widoczne zaczerwienienie, wydzielinę i powieki bez uciskania gałki ocznej. Nie próbuj oceniać ciśnienia palcami. Badanie przesiewowe nie umożliwia wykluczenia zapalenia wewnątrzgałkowego. Ocenę komórek zapalnych w przedniej komorze przeprowadza okulista w lampie szczelinowej. Nie zalecaj ponownego użycia pozostałych po poprzednim epizodzie kropli steroidowych bez decyzji lekarza.

## Stacje decyzyjne

| Karta | Początek rozmowy | Informacja po dopytaniu |
|---|---|---|
| A | „Mam zapalenie stawów kręgosłupa. Od rana lewe oko jest czerwone, ale czytam gazetę.” | Głęboki ból i światłowstręt. Po zasłonięciu prawego oka obraz po lewej jest mniej wyraźny. |
| B | „Mam 71 lat. Wczoraj przez chwilę zrobiło mi się ciemno przed prawym okiem. Dziś widzę jak zwykle.” | Od tygodnia nowy ból skroni, podczas żucia twardego pokarmu trzeba przerwać z powodu bólu żuchwy. |
| C | „Od kilku miesięcy po pracy przy ekranie mam piasek pod powiekami.” | Obustronne pieczenie, przejściowa poprawa po mrugnięciu, suchość ust. Bez nagłej zmiany widzenia, bólu głębokiego i światłowstrętu. |

**A.** Podejrzewaj ostre zapalenie przedniego odcinka błony naczyniowej. Zgodnie z NICE NG65, zalecenie 1.1.12, skieruj od razu do oceny okulistycznej tego samego dnia. Zapalenie rogówki, twardówki i ostry atak jaskry również mogą powodować bolesne czerwone oko. Przy gwałtownym pogorszeniu widzenia, silnym bólu z nudnościami lub wymiotami potrzebna jest natychmiastowa pomoc. Nie odsyłaj do domu z rozpoznaniem zapalenia spojówek wyłącznie na podstawie zaczerwienienia.

**B.** Przemijająca utrata widzenia może oznaczać niedokrwienie. Zestaw objawów nasuwa podejrzenie olbrzymiokomórkowego zapalenia tętnic. Możliwa jest także inna przyczyna naczyniowa. Zapewnij natychmiastową ocenę w trybie nagłym. Przy trwającej nagłej utracie wzroku lub objawach udaru wezwij 112 lub 999. Nie pozwól, aby osoba sama prowadziła pojazd. Powrót ostrości nie wyklucza ryzyka trwałego uszkodzenia.

**C.** Obraz może odpowiadać zaburzeniu filmu łzowego. Dopytaj o leki, soczewki, potrzebę popijania suchego jedzenia i nawracające obrzmienie ślinianek. Uzgodnij ocenę okulistyczną i lekarską suchości. Współistnienie objawów ocznych i ustnych uzasadnia rozważenie choroby Sjögrena, lecz nie wystarcza do rozpoznania. Pojawienie się bólu, światłowstrętu lub zmiany widzenia zmienia pilność.

```mermaid
flowchart TD
 A["Ustal początek i stronę objawów"] --> B{"Nagła utrata widzenia, także przemijająca?"}
 B -->|Tak| C["Natychmiastowa pomoc w trybie nagłym"]
 B -->|Nie| D{"Nowy ból głowy po 50. roku życia z bólem żuchwy przy żuciu?"}
 D -->|Tak| E["Pilna ocena lekarska dziś pod kątem zapalenia tętnic"]
 E -->|Objawy wzrokowe| C
 D -->|Nie| F{"Bolesne czerwone oko lub światłowstręt?"}
 F -->|Tak| G["Skieruj od razu do okulisty na dziś"]
 F -->|Nie| H["Oceń każde oko i pozostałe objawy alarmowe"]
 H --> I{"Nagłe pogorszenie lub objawy neurologiczne?"}
 I -->|Tak| C
 I -->|Nie| J["Uzgodnij dalszą ocenę i zasady powrotu"]
```

Schemat obejmuje wybrane sytuacje. Nowe błyski z licznymi mętami lub zasłoną w polu widzenia wymagają pilnej oceny siatkówki także przy braku bólu. Nie stosuj gałęzi planowej tylko dlatego, że oko jest białe.

### Przekazanie i punktacja

Przykład dla karty B — „Osoba 71-letnia zgłasza wczorajszy epizod zaniewidzenia po prawej stronie. Obecnie według relacji obraz wrócił do normy. Od tygodnia nowy ból skroni i ból żuchwy przy żuciu. Podejrzewam niedokrwienie, w tym w przebiegu zapalenia tętnic. Potrzebna jest natychmiastowa ocena”. Dodaj ustaloną godzinę i czas trwania, a jeśli są nieznane, wyraźnie to powiedz.

Po jednym punkcie za ustalenie początku, strony, dynamiki, objawów towarzyszących, bezpieczną technikę, właściwą pilność, przekazanie informacji i sprawdzenie zrozumienia. Maksymalnie 8 punktów na kartę. Odroczenie pomocy w B lub skierowanie A dopiero na kolejny tydzień wymaga powtórzenia stacji niezależnie od sumy.

## Źródła i zadania do lektury

- [Medycyna Praktyczna – Światłowstręt](https://www.mp.pl/pacjent/objawy/85959%2Cswiatlowstret). Ułóż po polsku pytanie odróżniające ból wywoływany światłem od niewyraźnego widzenia.
- [NICE NG65 – Spondyloarthritis, zalecenie 1.1.12](https://www.nice.org.uk/guidance/ng65/resources/spondyloarthritis-in-over-16s-diagnosis-and-management-1837575441349#page=9). Odszukaj czas skierowania w karcie A.
- [Johns Hopkins Medicine – Uveitis](https://www.hopkinsmedicine.org/health/conditions-and-diseases/uveitis). Porównaj objawy i zakres badania specjalistycznego z przesiewem.
- [American College of Rheumatology – Giant Cell Arteritis](https://rheumatology.org/patients/giant-cell-arteritis) oraz [NHS – Temporal arteritis](https://www.nhs.uk/conditions/temporal-arteritis/). Wyjaśnij, dlaczego poprawa w karcie B nie uzasadnia oczekiwania.
- [NHS – błyski i męty](https://www.nhs.uk/symptoms/floaters-and-flashes-in-the-eyes/). Porównaj objawy alarmowe z kartą C.

Materiały wydawców udostępniono jako odsyłacze. Nie potwierdzono uprawnień do przedruku całości lub ilustracji. Nie skopiowano ich do pakietu.

## H5P i alternatywa tekstowa

Czy osoba z karty A może czekać tydzień, skoro nadal czyta gazetę? **Fałsz.** Potrzebna jest ocena okulistyczna dziś. Widzenie drugim okiem może kompensować deficyt.

Pakiet treści wymaga H5P.TrueFalse 1.8 i zależności na platformie. [Manifest biblioteki](https://github.com/h5p/h5p-true-false/blob/master/library.json) wskazuje MIT dla kodu. [Definicja pól](https://github.com/h5p/h5p-true-false/blob/master/semantics.json). Kod biblioteki nie został dołączony. Licencję treści pozostawiono nieokreśloną (U). Po imporcie testowym sprawdź punkt za „Fałsz”, zero za „Prawda”, oba komentarze i ponowienie.
