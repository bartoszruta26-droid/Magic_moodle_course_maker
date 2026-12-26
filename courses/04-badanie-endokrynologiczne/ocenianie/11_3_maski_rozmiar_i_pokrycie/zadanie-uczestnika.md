# 11.3 – Zadanie oceniane: rozmiar maski, pokrycie geometryczne i granice porównania

**Moduł 11, temat 11.3 Zaawansowane techniki obrazowe.** Pracownia modelu papierowego. Wszystkie maski są wymyślonymi zestawami kwadratów na siatce, nie obrazami medycznymi, segmentacjami narządów ani wynikami pacjentów. Nie wykonujemy badań, nie otwieramy dokumentacji medycznej, nie korzystamy z obrazów rzeczywistych, nie dobieramy żadnego protokołu, nie oceniamy poprawności klinicznej i nie tworzymy narzędzia medycznego. Liczby mają wyłącznie znaczenie geometryczne.

🎯 Celem jest odróżnienie wielkości zbioru od zgodności położenia jego elementów, obliczenie wskaźników Dice i Jaccard/Intersection over Union (IoU) na wspólnej siatce, rozpoznanie sytuacji bez zdefiniowanego mianownika i rozróżnienie dwóch sposobów agregacji wyników. Uczestnik potrafi opisać, dlaczego identyczna liczba pikseli lub mała różnica liczby pól nie dowodzi zgodnego położenia. Umie wskazać, kiedy wspólna współrzędna lub etykieta nie została potwierdzona. Zadanie rozszerza pracownię jakości i porównywalności opisaną w 11.3; nie odtwarza żadnej metody medycznego obrazowania.

## 1. Materiał do przygotowania

Potrzebujesz kartki w kratkę i ołówka. Na papierze oznacz wiersze A, B, C, D, E oraz kolumny 1, 2, 3, 4, 5. Symbole takie jak B2 czy C3 identyfikują jedno abstrakcyjne pole w tej samej siatce. Każde pole ma umowną powierzchnię 1. Możesz również pracować wyłącznie na listach symboli bez widzenia wykresu. W czasie ćwiczenia liczebność oznacza liczbę różnych symboli w zbiorze, a nie liczbę powtórzeń symbolu w pliku. Zapis B2, B2, C2 wymaga uznania dwóch unikalnych pól, jeżeli wiadomo, że obie pozycje B2 są odwołaniem do tego samego pola.

Nie wprowadzamy klinicznego standardu odniesienia ani rzeczywistych masek. W przykładach A i B są dwoma papierowymi zbiorami o zadanej roli. Żaden z nich nie jest automatycznie „prawdą biologiczną”. W praktyce badawczej dobór miary zależy od cechy zadania, rozmiaru obiektów, rodzaju odniesienia i charakteru błędów. Artykuł Tahy i Hanbury'ego z 2015 r. przedstawia różne miary oceny segmentacji, a konsensus Metrics Reloaded z 2024 r. porządkuje ich dobór z uwzględnieniem celu analizy. Korzystamy z matematycznych definicji, nie z danych medycznych zawartych w tych pracach.

### Oznaczenia

- |A| i |B| to liczby zaznaczonych pól w każdej masce.
- I to liczba pól wspólnych, czyli takich, które pojawiają się w obu zbiorach.
- U to liczba pól w sumie zbiorów — pola wspólne liczymy tylko raz. U = |A| + |B| − I.
- Dice = 2I / (|A| + |B|), gdy mianownik jest dodatni.
- Jaccard, czyli IoU = I / U, gdy U jest dodatnie.
- Różnica rozmiaru |A| − |B| jest innym parametrem. Mówi o odmienności liczby zaznaczonych pól, nie ich położeniu.
- Jeśli oba zbiory są puste, oba wzory mają postać 0/0. Przyjęcie specjalnej reguły raportowej wymaga jawnego uzgodnienia — nie jest wynikiem zwykłego dzielenia.

Dice i Jaccard są bezwymiarowe; często podaje się je jako ułamki lub procenty po przeliczeniu. Jeżeli w papierowym przykładzie A i B są rzeczywiście określone na tej samej siatce i dotyczą tej samej etykiety, można bezpośrednio porównać pola. W przypadku odmiennych siatek albo etykiet nie wolno po prostu połączyć symboli. Najpierw należy określić, czy oznaczają te same abstrakcyjne elementy. W pracowni nie wykonujemy przekształcenia ani dopasowywania rzeczywistych obrazów.

## 2. Rozwiązany przykład

| Maska | Zaznaczone pola |
|---|---|
| A | B2, B3, C2, C3 |
| B | B3, B4, C3, C4 |

Obie maski mają cztery pola. Ich wspólna część obejmuje B3 i C3, zatem I=2. Suma zbiorów obejmuje B2, B3, B4, C2, C3, C4, zatem U=6. Dice wynosi 2×2/(4+4)=4/8=0,5, a Jaccard wynosi 2/6=1/3≈0,333. Różnica liczby pól wynosi 0. Wynika z tego, że liczba pól jest identyczna, natomiast geometria oznaczeń nie jest identyczna.

| Wiersz | Kolumna 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| A | · | · | · | · | · |
| B | · | A | W | B | · |
| C | · | A | W | B | · |
| D | · | · | · | · | · |
| E | · | · | · | · | · |

Znaki A i B w tabeli oznaczają pola wyłącznie w odpowiednim zbiorze, W – pola wspólne. Kropki nie należą do żadnego zbioru. Przygotuj tę tabelę ręcznie lub odczytaj listy symboli. Jeżeli w modelowej karcie przyjęto B jako odniesienie, dwa pola należą do obu, dwa tylko do A i dwa tylko do B. Zmiana roli odniesienia zamieni znaczenie „tylko A” i „tylko B”, ale nie zmieni tych dwóch symetrycznych miar pokrycia. Nie uzasadnia to twierdzenia, że A albo B jest biologicznie prawidłowe.

![Autorska ilustracja wspólnej siatki papierowej: dwa pola tylko A, dwa wspólne W, dwa tylko B; Dice 0,5, Jaccard 1/3.](../../materialy/11_3_maski_rozmiar_i_pokrycie.svg)

```mermaid
flowchart LR
 A["A: Zbiór pól"] --> C["C: Część wspólna i suma"]
 B["B: Zbiór pól"] --> C
 C --> D["D: Dice i Jaccard"]
 D --> E["Opis geometrii, nie walidacja kliniczna"]
 A --> F["Wspólna siatka i etykieta konieczne"]
 B --> F
```

Alternatywa: zbiór A ma B2/B3/C2/C3, B ma B3/B4/C3/C4. Wspólne pola B3/C3, suma sześć. Obliczamy obie miary z różnych mianowników. Równa liczba czterech pól nie dowodzi pokrycia. Wspólna siatka i etykieta są warunkiem interpretacji w tym modelu.

[Interaktywna mapa papierowej siatki H5P](../../h5p/11_3_maski_rozmiar_i_pokrycie.h5p) zawiera cztery punkty do odkrywania: zbiór A, zbiór B, część wspólną i sumę, obie miary; cztery ręcznie przełączane plansze, oryginalną animację 4 klatek po 1,8 s bez pętli, trzy pytania wyjaśniające oraz tekstowy odpowiednik. Uczeń odkrywa punkty, odczytuje listy pól naprzemiennie, porównuje nakładanie i mianowniki, a następnie wykonuje papierowe zadania. Nie jest wymagane oglądanie animacji; statyczne obrazy, SVG i pełny opis umożliwiają pracę bez ruchu. Pakiet stosuje zweryfikowaną strukturę lokalnych bibliotek. Sprawdzono ZIP, CRC, ścieżki, dane i dokładny odczyt, nie testowano renderu/importu w Moodle ani faktycznego działania dostępności na instancji.

## 3. Stacja A – identyczne rozmiary, różne pokrycie

Dla wszystkich podpunktów A pozostaje maską z przykładu: B2, B3, C2, C3. Porównaj ją kolejno z trzema innymi zbiorami:

| Zbiór | Zaznaczone pola |
|---|---|
| C | D4, D5, E4, E5 |
| D | B2, C2 |
| E | B2, B3, C2, C3 |

Przygotuj trzy kartki porównawcze A/C, A/D, A/E. W każdym przypadku zapisz liczebności zbiorów, listę wspólnych pól, sumę zbiorów, Dice, Jaccard i różnicę liczebności. Oceń wyłącznie relacje geometryczne. Uzasadnij, który przypadek ma identyczną liczbę pól mimo braku wspólnej części, który jest właściwym podzbiorem i który zawiera te same elementy. Czy porównanie maski A z C ma zerową różnicę rozmiaru? Czy z tego wynikają wysokie wartości pokrycia?

W odpowiedzi końcowej napisz trzy zdania przeznaczone do fikcyjnego audytu: „Rozmiary są …; część wspólna …; miara pokrycia …”. Nie stosuj określeń „prawidłowy” lub „patologiczny”, gdyż nie opisują one matematycznej relacji między tymi kartami. Przypominamy, że E nie jest „prawdą”, lecz idealnie pokrywa się z A w zdefiniowanej siatce. To zawężony wniosek geometryczny.

## 4. Stacja B – puste maski, nieocenialność i różne etykiety

W nowym folderze znajdują się cztery pary:

| Para | Pierwszy zapis | Drugi zapis |
|---|---|---|
| P1 | A = zbiór pusty, potwierdzony | B = zbiór pusty, potwierdzony |
| P2 | A = zbiór pusty, potwierdzony | B = B2, C2 |
| P3 | A = brak pliku | B = B2, C2 |
| P4 | A = B2, C2 w siatce S1, etykieta „kwadrat” | B = B2, C2 w siatce S2, etykieta „koło” |

Dla każdej pary zdecyduj, czy wolno zastosować podany wzór, a jeśli nie, odnotuj właściwy brak. W P1 odróżnij przyjętą konwencję specjalną od rezultatu rachunku. W P2 rozpisz licznik i mianownik. W P3 nie traktuj braku pliku jako zbioru pustego. W P4 wyjaśnij, dlaczego identyczny zapis B2 i C2 nie potwierdza zgodności współrzędnych ani etykiety.

Wariant B: w skrócie eksportu wszystkie cztery pary mają status „brak obiektu” i Dice 1. Przygotuj korektę raportu. Nie zmieniaj brakującego pliku P3 na pustą kartę, nie nadaj na podstawie samych nazw znaczenia geometrycznego polom P4. Zaznacz, że P1 może być ważną informacją dla oceny modelu, nawet jeśli wzór jest niezdefiniowany. Jeżeli projekt używa konwencji nadającej specjalną liczbę dwóm pustym zbiorom, trzeba opisać to jako regułę, nie dowód rozpoznania obiektu. Nie wymyślaj konwencji dla innych par.

## 5. Stacja C – jedna średnia i jeden zbiorczy iloraz

Dostajesz dwie pary niezależnych papierowych siatek. W pierwszej (S) maski mają po 2 pola, jedno jest wspólne. W drugiej (L) maski mają po 8 pól, wszystkie są wspólne. Nazwy współrzędnych z różnych siatek nie są ze sobą porównywalne; w tym zadaniu sumujemy wyłącznie odpowiednio zdefiniowane liczebności, nie współrzędne.

**Zadanie:** oblicz Dice i Jaccard osobno dla S oraz L. Następnie policz dwie miary dla całego zestawu:
- średnią arytmetyczną dwóch wartości Dice oraz osobno dwóch Jaccard (każda para ma identyczną wagę);
- zbiorczy iloraz liczników i mianowników: podwójna suma pól wspólnych dzielona przez sumę rozmiarów wszystkich odpowiadających masek dla Dice, a suma pól wspólnych przez sumę liczebności sum zbiorów dla Jaccard.

Wyjaśnij, dlaczego te wartości mogą być różne bez błędu arytmetycznego. W pierwszym podejściu każda siatka ma taką samą wagę, w drugim liczebności mają wpływ na wagę. Zapisz cztery konkretne wartości z właściwymi etykietami. Nie ogłaszaj, że większa liczba jest dowodem lepszego działania algorytmu: w modelu nie ma algorytmu, ludzi ani klinicznej walidacji.

W wariancie C2 do zestawu dodano parę pustych zbiorów. Nie podano specjalnej konwencji. Wskaż, dlaczego nie wolno automatycznie włączać jej do średniej jako 0 lub 1. Zapisz liczbę par z określonym wskaźnikiem i jedną parę bez zdefiniowanego ilorazu. Porównując zestaw przed i po dodaniu pustej pary, zachowaj informację o zmianie zakresu. Nie ukrywaj pustego przypadku przez usunięcie go bez komentarza.

## 6. Stacja D – raport nie utożsamia geometrii z walidacją

Fikcyjna redakcja podsumowuje cztery karty:

| Zdanie | Dostępna informacja |
|---|---|
| R1 | „Maski mają taką samą powierzchnię 4, więc identycznie pokrywają się”, lecz chodzi o A i C ze stacji A. |
| R2 | „Dice 0,5 i Jaccard 0,5 potwierdzają to samo”, lecz chodzi o A i B z przykładu. |
| R3 | „Średnia Dice 0,90 dla dwóch przypadków”, lecz oznacza zbiorczy iloraz S/L. |
| R4 | „Dice 1 udowadnia skuteczność kliniczną”, choć chodzi o dwa jednakowe zestawy kwadratów A/E. |

Przygotuj korektę z kolumnami: twierdzenie, właściwy rachunek, poprawiona nazwa wskaźnika, granica wniosku. Przy R2 zwróć uwagę, że Dice i Jaccard mają powiązaną, ale różną definicję. Przy R3 rozróżnij ważenie par od ważenia liczebności. Przy R4 zachowaj wartość geometryczną, ale usuń wniosek kliniczny. Jeżeli tworzysz podpis tabeli, dodaj wspólną siatkę, etykietę oraz liczbę porównywanych par. W każdej stacji oceniamy modelowe dane, nie pacjentów ani możliwość wykonywania badań.

Po oddaniu prowadzący może udostępnić 12 pytań GIFT, których zakres odpowiada pracy. Ocena bada poprawność rozumienia relacji, rachunków i granicy wniosku. Nie stanowi potwierdzenia umiejętności segmentowania obrazów medycznych.

## 7. Bibliografia i multimedia

- Taha AA, Hanbury A., [Metrics for evaluating 3D medical image segmentation: analysis, selection, and tool](https://pmc.ncbi.nlm.nih.gov/articles/PMC4533825/), 2015; pierwotna publikacja metodologiczna, w tym definicje miar pokrycia i rozmiaru.
- Maier-Hein L. i wsp., [Metrics Reloaded: recommendations for image analysis validation](https://pubmed.ncbi.nlm.nih.gov/38347141/), 2024; konsensus metodologiczny dotyczący doboru wskaźników do zadania. Nie wykorzystujemy klinicznych zbiorów ani parametrów z publikacji.

| Odsyłacz publiczny | Autor, region, data, język | Pytanie |
|---|---|---|
| [CV3DST – Object Detection 1](https://www.youtube.com/watch?v=tlMlF5h9DCc) | L. Leal-Taixé / TUM, Niemcy, 17.07.2020, EN | Czym różni się suma i część wspólna figur w zadaniach geometrii? |
| [Intersection Over Union in Object Detection & Segmentation](https://www.youtube.com/watch?v=RgQbweTwrkU) | LearnOpenCV, 31.07.2023, metadane EN | Dlaczego IoU nie jest różnicą rozmiaru? |
| [Intersection and union of sets](https://www.youtube.com/watch?v=jAfNg3ylZAI) | Khan Academy, USA, 12.03.2013, EN | Jak uniknąć dwukrotnego liczenia elementu wspólnego? |
| [Intersection and union of sets – Hindi](https://www.youtube.com/watch?v=mienYVSgUb0) | Tanmay Singh / Khan Academy India, Indie, 29.01.2025, HI | Jak zapisać tę samą relację bez użycia grafiki? |

Sprawdzono publicznie indeksowane metadane 26.12.2026 bez odtworzenia nagrań. Nie potwierdzono licencji na reprodukcję, napisów ani dostępności regionalnej. Materiały są odsyłaczami do nauki geometrii, nie instrukcjami medycznej segmentacji lub wdrożenia systemu. Nie kopiujemy filmów, muzyki, materiałów chronionych ani obrazów medycznych. Alternatywą jest powyższa tekstowa lista pól i własny diagram.
