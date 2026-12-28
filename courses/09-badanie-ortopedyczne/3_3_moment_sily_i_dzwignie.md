# 3.3. Moment siły i dźwignie

[Spis treści](course.md) · [H5P: cztery pola momentu](h5p/03_03_cztery_pola_momentu_sily.h5p) · [Rejestr multimediów](media/03_03_rejestr.md)

> Projekt do niezależnego przeglądu ortopedy, fizjoterapeuty i nauczyciela biomechaniki. Ćwiczenia na abstrakcyjnych rysunkach i danych matematycznych; nie obciążamy ludzi, nie wykonujemy prób siłowych ani manipulacji stawami. Wyniki nie wyznaczają dopuszczalnych obciążeń klinicznych.

## 3.3.1. Podstawy teoretyczne i anatomia kliniczna

Moment siły opisuje wpływ siły na tendencję do obrotu względem wybranej osi. W płaskim modelu z ustaloną osią wartość bezwzględna wynosi M = r F sin α = d F, gdzie r jest odległością od osi do punktu przyłożenia siły, α kątem między kierunkiem wektora położenia a kierunkiem siły, a d odległością prostopadłą od osi do linii działania siły. Jednostką jest N·m. W modelu z przyjętym dodatnim zwrotem obrotu przeciwnym do ruchu wskazówek zegara moment zgodny z ruchem wskazówek zegara ma znak ujemny. Nie utożsamiamy momentu siły z pracą mechaniczną, mimo zgodności wymiarów jednostek [1].

W układzie narządu ruchu kości, stawy i mięśnie mogą być modelowane jako dźwignie. OpenStax Anatomy and Physiology 2e, sekcja 11.1 [2], wykorzystuje tę analogię do wyjaśnienia zależności między organizacją mięśni, siłą i ruchem. Jest to uproszczenie. Rzeczywiste stawy nie zawsze mają stałą oś, ich geometria zmienia się w trakcie ruchu, a momenty wielu struktur mogą się sumować lub znosić. Obserwacja samej pozycji nie pozwala obliczyć rzeczywistej siły mięśnia, nacisku powierzchni stawowej ani ryzyka uszkodzenia.

| Klasa modelowego układu | Element pomiędzy pozostałymi | Co należy rozróżnić |
|---|---|---|
| I | Oś obrotu | Kierunek i momenty sił po obu stronach osi. |
| II | Obciążenie | Odległości linii działania sił do osi. |
| III | Siła napędowa | Relacja momentu napędowego do przeciwdziałającego. |

Dźwignia nie wytwarza energii. W idealnym modelu zmiana mechanicznej przewagi siłowej wiąże się z relacją przemieszczeń. Biologiczny ruch jest bardziej złożony niż pojedyncza sztywna belka. Nie przypisujemy człowiekowi jednego typu dźwigni niezależnie od czynności.

![Dwie abstrakcyjne belki z osią i strzałką siły; punkty przyłożenia w różnych odległościach, prostopadła linia działania](media/03_03_model_dzwigni.svg)

Rycina autorska: model pojęciowy, nie anatomiczny. Pokazuje, dlaczego identyczna siła może wywoływać odmienne momenty.

## 3.3.2. Procedura praktyczna, bezpieczeństwo i interpretacja

### Stacja A. Rozpoznanie geometrii

Na dwóch rysunkach zapisz punkt O, kierunek wektora r, kierunek F oraz prostopadłą odległość d. Nie używamy przyrządów obciążających ani nie wykonujemy prób na osobach. Zanim obliczysz moment, sprawdź jednostki i konwencję znaku. Przyjmij wyłącznie wartości z fikcyjnego arkusza.

| Przykład matematyczny | Obliczenie w modelu | Wynik |
|---|---|---:|
| F = 10 N, r = 0,20 m, α = 90° | 10 × 0,20 × 1 | 2 N·m |
| F = 10 N, r = 0,10 m, α = 90° | 10 × 0,10 × 1 | 1 N·m |
| F = 10 N, r = 0,20 m, α = 30° | 10 × 0,20 × 0,5 | 1 N·m |
| F = 10 N, r = 0,20 m, α = 0° | 10 × 0,20 × 0 | 0 N·m |

Wartości nie pochodzą z pomiaru człowieka i nie służą wyborowi terapii. Dwa różne zestawy parametrów mogą dawać ten sam moment, nie oznacza to identycznego działania wszystkich sił i reakcji podporowych.

### Stacja B. Równowaga

W statycznym modelu belki z ustaloną osią przyjmij moment dodatni +2 N·m i ujemny −2 N·m. Ich suma wynosi zero. To warunek równowagi obrotowej; dla pełnej równowagi trzeba również uwzględniać sumę sił [3]. Nie wynika z tego brak sił w układzie, brak reakcji podpory ani brak naprężeń wewnętrznych. Dwa zera: moment danej siły i suma momentów wielu sił, opisują inne sytuacje.

~~~mermaid
flowchart TD
 A[Model i os odniesienia] --> B[Linia dzialania i jednostki]
 B --> C[Moment z przyjetym znakiem]
 C --> D[Suma momentow]
 D --> E[Sprawdz warunki i ograniczenia]
~~~

Opis alternatywny: wybór osi, identyfikacja geometrii i jednostek poprzedzają rachunek. Na końcu sprawdzamy ograniczenia modelu.

## 3.3.3. Przypadek kliniczny, dokumentacja i samoocena

Fikcyjna karta ortopedyczna wskazuje, że osoba zgłasza trudność w codziennej czynności. Prowadzący przedstawia dwie abstrakcyjne belki, ale nie proponuje żadnej zmiany dźwigni w rzeczywistym ciele. Uczestnik odróżnia problem funkcjonalny od dydaktycznego rachunku. Pozostawia przyczynę trudności do właściwej oceny.

| Karta | Modelowy problem | Kierunek rozwiązania |
|---|---|---|
| DS1 | Ramię 20 cm wpisano do wzoru jako 20 m. | Przelicz na 0,20 m. |
| DS2 | Odległość do punktu przyłożenia utożsamiono z prostopadłym ramieniem przy dowolnym kącie. | Ustal d = r sin α. |
| DS3 | Zerowy wypadkowy moment uznano za brak wszystkich sił. | Rozróżnij momenty i siły. |
| DS4 | Dwa obliczenia wykonano względem innych osi bez oznaczenia. | Zachowaj układ odniesienia. |
| DS5 | Wynik abstrakcyjnej belki przedstawiono jako rzeczywiste obciążenie stawu. | Odróżnij model od danych klinicznych. |
| DS6 | Fikcyjna karta dotyczy nagłego ciężkiego pogorszenia po urazie. | W sytuacji faktycznego zagrożenia natychmiast wezwać 112/999, nie wykonywać prób siłowych. |

Ocena obejmuje 12 punktów za karty, cztery za poprawny rachunek, cztery za uzasadnienie granic modelu. Żaden wynik nie stanowi potwierdzenia kwalifikacji do badania. Nie wyznaczamy zaleceń treningowych ani obciążeń dla ludzi.

## Źródła

1. OpenStax. [University Physics Volume 1, 10.6 Torque](https://openstax.org/books/university-physics-volume-1/pages/10-6-torque), EN.
2. OpenStax. [Anatomy and Physiology 2e, 11.1 Lever systems](https://openstax.org/books/anatomy-and-physiology-2e/pages/11-1-interactions-of-skeletal-muscles-their-fascicle-arrangement-and-their-lever-systems), EN, podręcznik CC BY-NC-SA 4.0, odsyłacz bez reprodukcji.
3. OpenStax. [University Physics Volume 1, 12.1 Conditions for Static Equilibrium](https://openstax.org/books/university-physics-volume-1/pages/12-1-conditions-for-static-equilibrium), EN.

Odczyt 28.12.2026. Źródła jako odsyłacze, rycina i przykłady własne. Cel 2500–3500 słów, niezależna recenzja i renderowanie Moodle otwarte.
