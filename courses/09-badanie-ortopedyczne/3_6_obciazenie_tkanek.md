# 3.6. Obciążenie tkanek

[Spis treści](course.md) · [Multimedia](media/03_06_rejestr.md) · [H5P](h5p/03_06_cztery_pola_obciazenia.h5p)

> Projekt do niezależnego przeglądu ortopedycznego, fizjoterapeutycznego i dydaktycznego. Uczymy się rozumienia pojęć na modelach abstrakcyjnych i fikcyjnej dokumentacji, nie wykonujemy prób obciążeniowych, pomiarów na ludziach, rozpoznawania przyczyn ani ustalania treningu czy terapii. Cel 2500–3500 słów.

## 3.6.1. Podstawy teoretyczne i anatomia kliniczna

Siła działająca na obiekt nie jest tożsama z naprężeniem wewnętrznym. W uproszczonym modelu jednorodnej próbki obciążanej osiowo średnie naprężenie jest ilorazem siły i pola przekroju, σ = F/A; odkształcenie względne oznacza zmianę długości podzieloną przez długość początkową, ε = ΔL/L₀ [1]. Naprężenie ma jednostkę Pa, odkształcenie jest bezwymiarowe. W zakresie liniowo sprężystym moduł sprężystości wiąże te wielkości. Tkanki są złożonymi materiałami biologicznymi, często nieliniowymi i zależnymi od kierunku oraz czasu, więc uproszczony model nie wystarcza do wyznaczania ich indywidualnej tolerancji.

W badaniu mechanicznym ścięgien stopy in vitro [2] rozróżniono cechy strukturalne, zależne między innymi od geometrii próbki, oraz materiałowe, które opisują jej odpowiedź po odniesieniu do wymiarów i odkształcenia. Dane z próbek nie stanowią norm dla osoby podczas ruchu. Przy odczytywaniu publikacji należy zapisać rodzaj tkanki, warunki badania i jednostki, a nie używać pojedynczych liczb jako zaleceń klinicznych.

| Wielkość | Typowa jednostka | Co opisuje | Granica |
|---|---|---|---|
| Siła | N | Oddziaływanie mechaniczne | Nie jest naprężeniem |
| Pole przekroju | m² lub mm² | Geometria modelu | Może być zmienne |
| Naprężenie | Pa lub MPa | Odniesienie siły do pola | Model uśredniony |
| Odkształcenie względne | bez jednostki, % | Zmianę względem długości początkowej | Nie jest samodzielnym kryterium klinicznym |

~~~mermaid
flowchart TD
 A[Siła i geometria] --> B[Naprężenie]
 C[Zmiana długości i długość początkowa] --> D[Odkształcenie]
 B --> E[Model materiału]
 D --> E
 E --> F[Zakres i ograniczenia interpretacji]
~~~

Alternatywa tekstowa: siła i geometria wyznaczają uśrednione naprężenie; zmiana długości odniesiona do początkowej wyznacza odkształcenie. Obie wielkości opisują model o ustalonych warunkach i ograniczeniach.

## 3.6.2. Procedura praktyczna, bezpieczeństwo i interpretacja

### Pracownia A. Sześć kart jednostek

| Karta | Modelowy materiał | Odpowiedź wzorcowa |
|---|---|---|
| OT1 | Siłę w niutonach nazwano naprężeniem. | Rozdziel zmienne i jednostki. |
| OT2 | Zmianę długości w milimetrach nazwano odkształceniem względnym. | Potrzebna długość odniesienia. |
| OT3 | Porównano podatność różnych kształtów bez geometrii. | Ustal warunki i przekrój modelu. |
| OT4 | Parametr in vitro nazwano prostym progiem bezpiecznego wysiłku. | Zachowaj granicę metody i nie wyznaczaj progu klinicznego. |
| OT5 | Brak wartości pomiarowej uznano za zerowe obciążenie. | Zachowaj brak. |
| OT6 | Dwa obiekty o różnym materiale uznano za identyczne ze względu na siłę. | Odróżnij siłę, właściwości materiału i geometrię. |

### Pracownia B. Obliczenia na modelu papierowym

Dwa fikcyjne materiały poddano tej samej abstrakcyjnej sile 10 N. Pole przekroju pierwszego modelu wynosi 5 mm², drugiego 10 mm². Średnie naprężenie wynosi odpowiednio 2 i 1 N/mm², czyli 2 i 1 MPa. Długości początkowe obu modeli wynoszą 100 mm, zmiany długości 1 i 3 mm; odkształcenia względne wynoszą 1% oraz 3%. To przykłady arytmetyczne na idealizowanych obiektach, bez wartości referencyjnej dla tkanek człowieka i bez instrukcji obciążania.

## 3.6.3. Przypadek kliniczny, dokumentacja i samoocena

Fikcyjna karta zawiera wyłącznie określenie „obciążenie większe niż wcześniej” bez jednostki ani daty. Uczestnik zapisuje niewiadome, nie wyprowadza diagnozy uszkodzenia. Przy autentycznych objawach odpowiednia ocena profesjonalna ma pierwszeństwo. Ocena karty: jednostki, metryka, rozróżnienie wielkości, ograniczenie modelu, bezpieczeństwo po dwa punkty. H5P obejmuje interaktywną infografikę, animację i trzy pytania; alternatywą jest tabela i karty OT1–OT6. Import i renderowanie wymagają pilotażu.

## Bibliografia

1. OpenStax. [University Physics Volume 1, 12.3 Stress, Strain, and Elastic Modulus](https://openstax.org/books/university-physics-volume-1/pages/12-3-stress-strain-and-elastic-modulus), EN.
2. [Structural and material properties of human foot tendons](https://pubmed.ncbi.nlm.nih.gov/27280323/). EN, abstrakt badania pierwotnego. Odczyt obu 29.12.2026; bez reprodukcji procedur.
