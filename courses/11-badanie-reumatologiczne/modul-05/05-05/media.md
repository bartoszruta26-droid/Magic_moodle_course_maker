# 5.5. Schober, Ott i ruchomość

[Spis kursu](../../course.md) · [Odcinek piersiowy](../../5_2_odcinek_piersiowy.md) · [Odcinek lędźwiowy](../../5_3_odcinek_ledzwiowy.md) · [Stawy krzyżowo-biodrowe](../05-04/media.md)

## Zacznij od decyzji

W poprzednim wpisie widnieje „Schober 15 cm”. Dzisiaj odległość między znakami w skłonie wynosi 14,2 cm. Czy sprawność się pogorszyła? Zanim przeczytasz rozwiązanie, wypisz brakujące dane i rozwiąż [zadanie H5P](ruchomosc.h5p).

[Plansza porównawcza SVG](badanie.svg) · [Wersja edytowalna draw.io XML](badanie.drawio.xml) · [Źródło Mermaid](decyzja.mmd)

![Dwie metody pomiaru z przykładowymi obliczeniami opisanymi poniżej](badanie.svg)

## Warsztat w parach

Przeznacz 15 minut. Przygotuj stabilne krzesło, nierozciągliwą taśmę z podziałką milimetrową i zmywalny marker do skóry. Jedna osoba wyjaśnia ruch i mierzy, druga kontroluje zapis. Przy braku zgody na odsłonięcie pleców pracujcie na danych z planszy. Nie wykorzystujcie zdjęć badanych.

**Najpierw bezpieczeństwo.** Zapytaj o uraz, nowy ból różniący się od zwykłego, osłabienie nóg, zaburzenia czucia krocza i kontroli pęcherza. U osoby z zesztywnieniem kręgosłupa nowy silny ból po nawet niewielkim upadku wymaga pilnego wykluczenia złamania. Nie sprawdzaj wtedy zakresu. Przy podejrzeniu zespołu ogona końskiego potrzebna jest natychmiastowa pomoc szpitalna. Uzyskaj zgodę, zapewnij asekurację i przerwij próbę przy pogorszeniu objawów lub utracie równowagi. Ruch jest czynny, bez docisku.

### Stanowisko 1. Zmodyfikowany Schober według ASAS

1. W swobodnej pozycji stojącej odszukaj oba kolce biodrowe tylne górne. Oznacz przecięcie linii łączącej je z linią środkową pleców. Zaznacz drugi punkt 10 cm powyżej. Jeżeli nie potrafisz ustalić punktów, poproś o weryfikację zamiast zgadywać.
2. Poproś o możliwie pełny, bezpieczny skłon do przodu. Kontroluj ustawienie kolan i stóp. Prowadź taśmę po powierzchni pleców między tymi samymi znakami, bez przesuwania skóry. Po odczycie zapewnij spokojny powrót.
3. Odejmij długość początkową od końcowej. Po odpoczynku powtórz próbę przy tych samych oznaczeniach. Zachowaj oba odczyty i podaj większy prawidłowy przyrost z dokładnością do 0,1 cm. Jeśli drugi ruch przerwano z bólu, opisz powód i liczbę ukończonych prób.
4. W symulacji 13,8 i 14,2 cm dają przyrosty 3,8 i 4,2 cm. Do karty wpisz **4,2 cm**. Nie uśredniaj wyników i nie odejmuj jednego skłonu od drugiego.

### Stanowisko 2. Próba Otta w wariancie opisanym przez autorów badania z 2010 r.

1. W rozluźnionym siadzie ze stabilnie podpartymi stopami wyznacz wyrostek kolczysty C7. Przy wątpliwości co do poziomu poproś prowadzącego o kontrolę. Odmierz wzdłuż linii środkowej 30 cm w dół.
2. Zmierz odległość przy czynnym zgięciu, wróć do siadu wyjściowego i sprawdź pozycję. Jeśli wyprost jest bezpieczny, wykonaj osobny odczyt w wyproście. Unikaj odrywania miednicy oraz zastępowania ruchu tułowia samym ruchem szyi.
3. Przyjmij konwencję „odczyt końcowy minus wyjściowy”. Zgięcie 32,5 cm daje **+2,5 cm**, wyprost 29,0 cm daje **−1,0 cm**. Znak minus oznacza skrócenie mierzonego odcinka. Nie przenoś tu reguły wyboru większej wartości z próby Schobera.

### Omówienie wyników

Taśma mierzy zmianę odległości po powierzchni skóry. Wynik zależy także od jej przesuwalności, ustawienia badanego, dokładności zaznaczeń i tolerancji bólu. Centymetrów nie przeliczaj na stopnie ruchu konkretnych kręgów. Sama mała zmiana nie ustala przyczyny ograniczenia ani aktywności zapalenia. Dane na planszy są fikcyjne i nie są progami diagnostycznymi.

| Sytuacja | Wniosek i następny krok |
|---|---|
| Dawne „15 cm” bez opisu | Nie wiadomo, czy to baza innego wariantu, długość końcowa czy przyrost. Odszukaj protokół lub rozpocznij nową serię. |
| Większy skłon, ale silniejszy ból przy ubieraniu | Zapisz oba wyniki. Zapytaj o poranną sztywność, leki, porę pomiaru i czynności dnia codziennego. |
| Znak przesunął się podczas próby | Odrzuć technicznie niewiarygodny odczyt. Powtórz tylko po odtworzeniu punktów i za zgodą. |
| Brak bezpiecznej możliwości wyprostu | Wpisz „nie wykonano” i przyczynę. Zero oznaczałoby pomiar bez zmiany długości. |

**Sprawdzenie umiejętności.** Przekaż partnerowi kartę bez ustnego komentarza. Przyznaj po jednym punkcie za opis zgody i bezpieczeństwa, jednoznaczny wariant, pozycję i punkty anatomiczne, odczyty z jednostkami oraz interpretację z ograniczeniami. Jeśli partner nie potrafi odtworzyć badania, uzupełnij brakujący element. Zignorowanie objawów alarmowych wymaga powtórzenia ćwiczenia niezależnie od punktacji.

```mermaid
flowchart TD
 A["Wywiad i zgoda"] --> B{"Podejrzenie złamania lub nowego ciężkiego deficytu?"}
 B -->|Tak| C["Przerwij i uruchom pilną pomoc"]
 B -->|Nie| D{"Bezpieczny ruch i rozpoznawalne punkty?"}
 D -->|Nie| E["Zapisz przyczynę odstąpienia"]
 D -->|Tak| F{"Który odcinek?"}
 F -->|Lędźwiowy| G["ASAS: lepszy przyrost z dwóch prób"]
 F -->|Piersiowy| H["Ott: zgięcie i wyprost oddzielnie"]
 G --> I{"Ta sama metoda co poprzednio?"}
 H --> I
 I -->|Tak| J["Porównaj także ból i funkcję"]
 I -->|Nie| K["Ustal nowy punkt odniesienia"]
```

## Źródła i prawa do materiałów

Zewnętrzne ilustracje, filmy i teksty pozostają u wydawców. Brak potwierdzonej licencji otwartej oznacza tu wykorzystanie wyłącznie odsyłacza.

| Materiał | Zadanie i warunki |
|---|---|
| [PL, World Physiotherapy – plakaty dotyczące bólu dolnego odcinka kręgosłupa](https://world.physio/toolkit/world-pt-day-2024-posters-polish) | Wybierz komunikat o ruchu i osobno zapisz warunek bezpieczeństwa. Wydawca umożliwia pobranie plakatów i zabrania ich modyfikacji. |
| [EN, ASAS – podręcznik, ramka 33](https://www.asas-group.org/wp-content/uploads/2020/07/ASAS-handbook.pdf#page=37) | Porównaj znaczniki z fotografiami i sprawdź regułę dwóch prób. Tylko link. |
| [EN, BMC Musculoskeletal Disorders – procedura Otta, rycina 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2903509/) | Odszukaj opis pozycji wyjściowej. Badanie techniki nie wyznacza kryteriów rozpoznania axSpA. Tylko link, bez reprodukcji ryciny. |
| [EN, Stanford Medicine 25 – badanie lędźwi](https://stanfordmedicine25.stanford.edu/the25/BackExam.html) | Odróżnij próbę wywołującą objaw korzeniowy od pomiaru odległości. Materiał uniwersytecki, tylko link. |
| [EN, American College of Rheumatology – osiowa spondyloartropatia](https://rheumatology.org/patients/spondyloarthritis) | Wyjaśnij, dlaczego zbieramy wywiad także przy zachowanej ruchomości. Materiał towarzystwa, tylko link. |
| [EN, ASAS–EULAR – zalecenia 2022](https://ard.bmj.com/content/early/2022/10/21/ard-2022-223296) | Przeanalizuj zmianę przebiegu choroby i ryzyko złamania. Tylko link. |

## Kontrola techniczna

Pakiet zawiera jedno pytanie z czterema odpowiedziami i indywidualnym komentarzem. Wymaga biblioteki H5P.MultiChoice 1.16 w systemie docelowym. Zweryfikowano archiwum ZIP, strukturę obu plików JSON i pojedynczy klucz. Nie testowano odtwarzacza LMS. Przed wykorzystaniem ocenianym sprawdź import, losowanie, komentarze, wynik 0/1 i 1/1 oraz ponowienie próby.
