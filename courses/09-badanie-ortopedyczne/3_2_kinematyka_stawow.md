# 3.2. Kinematyka stawów

> Materiał dydaktyczny do recenzji ortopedycznej i fizjoterapeutycznej. Wszystkie modele, kąty i czasy są syntetyczne. Nie wykonujemy badań osób, mobilizacji, prób obciążeniowych, ruchów wymuszonych ani pomiarów rzeczywistej sprawności.

[Spis treści](course.md) · [H5P: cztery pola kinematyki](h5p/03_02_cztery_pola_kinematyki.h5p)

## 3.2.1. Podstawy teoretyczne i anatomia kliniczna

Kinematyka opisuje ruch bez wyjaśniania sił, które go powodują. W biomechanice stawów można opisywać położenie, orientację i zmiany w czasie dwóch segmentów względem siebie. Kinematyka różni się od kinetyki, która obejmuje m.in. siły i momenty sił. Sam zapis trajektorii nie pozwala obliczyć działających sił bez odpowiedniego modelu, informacji o masie i innych warunkach.

Ruch całego segmentu w przestrzeni nie jest automatycznie kątem w jednym stawie. Aby opisać taką relację, trzeba określić układy odniesienia segmentu bliższego i dalszego, kierunki osi oraz konwencję znaku. W schemacie płaskim można odjąć kąty orientacji dwóch segmentów, jeżeli są określone względem tej samej osi w tej samej chwili i z identycznym zwrotem dodatnim. W ruchu przestrzennym proste odejmowanie kątów nie zawsze jest poprawne, ponieważ orientacja zależy od konwencji opisu i kolejności obrotów.

| Parametr | Znaczenie | Jednostka modelowa |
|---|---|---|
| Położenie kątowe | Orientacja względem wybranego odniesienia | ° lub rad |
| Przemieszczenie kątowe | Różnica orientacji przy ustalonej konwencji | ° lub rad |
| Średnia prędkość kątowa | Przemieszczenie podzielone przez odstęp czasu | °/s lub rad/s |
| Droga kątowa | Suma bezwzględnych zmian kątów w uproszczonym modelu | ° lub rad |

Ruchy stawów opisuje się za pomocą terminów anatomicznych, np. zgięcia, wyprostu i rotacji. Przykłady w [OpenStax Anatomy and Physiology 2e, §9.5](https://openstax.org/books/anatomy-and-physiology-2e/pages/9-5-types-of-body-movements) stanowią ilustrację pojęć. Rzeczywiste stawy nie są tożsame z idealnymi zawiasami; nie należy przypisywać ruchu powierzchni stawowych lub obciążenia tkanek wyłącznie na podstawie prostego kąta. Definicje przemieszczenia i prędkości odpowiadają podstawom kinematyki obrotowej w [OpenStax University Physics, §10.1](https://openstax.org/books/university-physics-volume-1/pages/10-1-rotational-variables).

## 3.2.2. Warsztat bezpiecznej interpretacji

Przygotuj trzy kartoniki z narysowanymi odcinkami i umowną osią poziomą. Na papierze uczymy się oznaczania orientacji; nie porównujemy ciała uczestników, nie przykładamy przyrządów do stawów. Każdy zapis zawiera segment, układ odniesienia, czas oraz jednostkę.

~~~mermaid
flowchart LR
 A[Segment i odniesienie] --> B[Orientacja początkowa]
 B --> C[Orientacja końcowa i czas]
 C --> D[Różnica i ograniczenia]
~~~

Opis alternatywny: wybieramy układ odniesienia i dwa stany, obliczamy różnicę w określonym czasie, po czym opisujemy granice modelu.

### Stacja A. Dwa ruchome segmenty

W układzie płaskim odcinek bliższy w chwili A ma orientację 10°, dalszy 50°. W chwili B ich orientacje wynoszą odpowiednio 30° i 100°. Kąt względny modelu w A = 40°, w B = 70°; zmiana względna = 30°. Orientacja dalszego odcinka zmieniła się o 50°, a nie o 30°. To dwie różne wielkości.

### Stacja B. Kąt, czas i jednostka

Model obraca się od 20° do 80° w 2 s. Przemieszczenie = 60°, średnia prędkość kątowa = 30°/s, czyli π/6 rad/s. Jeśli następnie wraca do 20°, całkowite przemieszczenie jest zerowe; droga kątowa wynosi 120°. Nie wnioskujemy o rzeczywistym zakresie ruchu, sile mięśni ani tolerancji obciążenia.

## 3.2.3. Przypadek, dokumentacja i samoocena

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| K1 | Dalszy segment zmienił orientację o 50°, bliższy o 20°. | Przy wspólnej konwencji zmiana względna wynosi 30°, nie 50°. |
| K2 | W raporcie zestawiono stopnie z radianami. | Zapisać jednostki i przeliczyć: 180° = π rad. |
| K3 | Dwa stany mają ten sam kąt, lecz model wykonał ruch w obie strony. | Zerowe przemieszczenie nie oznacza zerowej drogi. |
| K4 | Z trajektorii wyprowadzono pewną wartość siły. | Oddzielić kinematykę od kinetyki. |
| K5 | Nie podano orientacji segmentu bliższego. | Nie można ustalić kąta względnego w tym zapisie. |
| K6 | Opis modelu nazwano wynikiem badania osoby. | Sprostować pochodzenie danych; żadnego rzeczywistego badania nie wykonano. |

Karta prowadzącego: po dwa punkty za poprawną odpowiedź i cztery za obliczenia oraz wskazanie ograniczenia. Kryterium praktyczne to rzetelne rozróżnienie układu odniesienia, ruchu i wielkości mechanicznych, a nie odgadnięcie rozpoznania. Interakcja H5P zawiera mapę czterech pól, cztery wybierane etapy, animację i trzy decyzje z objaśnieniami. Alternatywą jest tabela; pakiet content-only do pilotażu i kontroli dostępności w Moodle.

## Źródła

1. OpenStax. Anatomy and Physiology 2e. [9.5 Types of Body Movements](https://openstax.org/books/anatomy-and-physiology-2e/pages/9-5-types-of-body-movements), EN, odsyłacz do ilustracji wydawcy.
2. OpenStax. University Physics Volume 1. [10.1 Rotational Variables](https://openstax.org/books/university-physics-volume-1/pages/10-1-rotational-variables), EN, odsyłacz do opisu kinematyki.

Odczyt 28.12.2026. Nie reprodukowano grafik źródłowych. Cel rozbudowy 2500–3500 słów, niezależna recenzja i test Moodle otwarte.
