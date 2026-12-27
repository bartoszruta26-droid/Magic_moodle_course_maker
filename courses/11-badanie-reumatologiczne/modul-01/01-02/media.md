# 1.2. Anatomia i fizjologia narządu ruchu — od skurczu do ruchu palca

[Spis kursu](../../course.md) · [Powrót do badania ręki w 1.1](../../1_1_cele_zakres_metodologia.md)

**Cel na 12 minut.** Uczestnik wskazuje trzy poziomy stawów palca wskazującego, wyjaśnia rolę ścięgna, chrząstki i mazi oraz rozróżnia rozwijanie napięcia od widocznego ruchu.

## 1. Odczytaj schemat od lewej do prawej

![Kość śródręcza, trzy paliczki i przebieg ścięgna zginacza głębokiego](palec.svg)

Zacznij od II kości śródręcza. Jej połączenie z paliczkiem bliższym to staw śródręczno-paliczkowy (MCP). Między paliczkiem bliższym a środkowym znajduje się staw międzypaliczkowy bliższy (PIP), a pomiędzy środkowym i dalszym staw międzypaliczkowy dalszy (DIP). Ten układ dotyczy palców II–V. Kciuk ma tylko dwa paliczki.

Na rysunku turkusowe kreski wskazują lokalizację stawów. Pomarańczowa linia przedstawia jedno wybrane ścięgno. Pominięto m.in. pozostałe ścięgna, troczki i torebki stawowe. Przerwy między kośćmi celowo powiększono.

| Element | Funkcja | Pytanie do grupy |
|---|---|---|
| Mięsień i ścięgno | Mięsień rozwija siłę, ścięgno przenosi ją na kość. | Gdzie kończy się pomarańczowa linia? |
| Chrząstka stawowa i maź | Ułatwiają ślizg powierzchni stawowych przy małym tarciu. | Dlaczego gładka powierzchnia sama nie wprawia palca w ruch? |
| Błona maziowa | Wyścieła wewnętrzną powierzchnię torebki poza chrząstką i uczestniczy w wytwarzaniu mazi. | Co odróżnia błonę od płynu w jamie stawu? |
| Więzadła poboczne | Ograniczają nadmierne odchylenia boczne. | Która struktura stabilizuje staw, a która przekazuje siłę z mięśnia? |

## 2. Przewiduj ruch

Ścięgno zginacza głębokiego palców przechodzi po dłoniowej stronie osi DIP i przyczepia się do podstawy paliczka dalszego. Jego napięcie wytwarza moment zginający. Przy swobodnym ruchu koniec palca zgina się. Gdy przeciwny moment równoważy moment zginający w spoczynku, kąt może pozostać stały mimo napięcia.

[Edytowalny schemat ruchu w draw.io](palec.drawio.xml) · [Źródło Mermaid](palec.mmd)

```mermaid
flowchart TD
 A["Skurcz zginacza głębokiego palców"] --> B["Napięcie ścięgna po stronie dłoniowej"]
 B --> C["Pociąganie podstawy paliczka dalszego"]
 C --> D{"Czy ruch jest swobodny?"}
 D -->|Tak| E["Zgięcie w stawie DIP"]
 D -->|Opór równoważy moment siły| F["Napięcie bez zmiany kąta stawu"]
```

**Obserwacja w parach.** Osoba bez dolegliwości opiera przedramię na stole i powoli, bez oporu, zgina oraz prostuje palec wskazujący. Obserwator wskazuje na ilustracji, gdzie zmienia się kąt między paliczkiem środkowym i dalszym. Zamieńcie role. Przy bólu, świeżym urazie lub ograniczeniach pooperacyjnych korzystajcie wyłącznie z grafiki. Nie blokujcie stawów i nie wymuszajcie ruchu.

**Przypadek fikcyjny.** Marta utrzymuje lekki papierowy kubek. Palce przez chwilę nie zmieniają położenia. Czy z tego wynika, że mięśnie przestały pracować? Nie. Stały kąt jest zgodny z równowagą momentów sił. Z samej obserwacji nie da się ustalić siły pojedynczego mięśnia. Po urazie nagła utrata czynnego zgięcia końca palca wymaga pilnej oceny lekarskiej. Nie rozpoznawaj zerwania ścięgna wyłącznie na podstawie tej demonstracji.

## 3. Sprawdź rozumienie

[Pobierz ćwiczenie H5P](palec.h5p). Jedno pytanie jednokrotnego wyboru, cztery odpowiedzi z komentarzami. Po wyborze poproś o wskazanie przyczepu na schemacie i wyjaśnienie, skąd bierze się moment siły. Klucz dla prowadzącego — ścięgno zginacza głębokiego palców.

**Status techniczny.** Pakiet treści wymaga H5P.MultiChoice 1.16 wraz z zależnościami na serwerze. Sprawdzono integralność ZIP, oba dokumenty JSON, zgodność nazwy biblioteki, jeden klucz i cztery komentarze. Nie wykonano importu ani testu odtwarzacza. Przed użyciem ocenianym sprawdź losowanie, komentarz po błędzie, wynik 0/1, ponowienie i wynik 1/1. Grafika jest osobnym materiałem. Pytanie można rozwiązać bez niej.

## Źródła i prawa do materiałów

| Materiał | Pochodzenie i zadanie | Zakres użycia |
|---|---|---|
| [Kości dłoni człowieka](https://commons.wikimedia.org/wiki/File:Human_hand_bones_simple_PL.svg) | PL, Mariana Ruiz Villarreal i fullofstars. Porównaj liczbę paliczków kciuka i wskaziciela. | Karta grafiki wskazuje domenę publiczną. |
| [OpenStax, Synovial Joints, 9.4](https://openstax.org/books/anatomy-and-physiology-2e/pages/9-4-synovial-joints) | EN, Rice University. Odszukaj chrząstkę i błonę maziową na przekroju stawu. | Odnośnik do wydawcy. Nie przejęto ilustracji ani ich licencji. |
| [Stanford Medicine 25, The Hand Examination](https://med.stanford.edu/content/sm/stanfordmedicine25/the25/hand.html) | EN, Stanford University. Porównaj obserwację całej pięści z oceną pojedynczego stawu. | Tylko odnośnik, nie potwierdzono otwartej licencji na reprodukcję. |
| [Jersey Finger, PDF](https://www.assh.org/handcareprod/servlet/servlet.FileDownload?file=00P0a00000obXL3EAM) | EN, American Society for Surgery of the Hand. Wskaż, jak uszkodzenie przyczepu zmienia czynne zginanie. | Tylko odnośnik do towarzystwa, bez zgody na kopiowanie w ramach tego zestawu. |

Własne schematy i pytanie nie zawierają kopii zewnętrznych grafik ani filmów. Pole licencji H5P pozostaje nieokreślone (U).
