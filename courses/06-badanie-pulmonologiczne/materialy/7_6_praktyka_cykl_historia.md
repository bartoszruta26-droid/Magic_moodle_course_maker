# 7.6. Pracownia formująca: cykl i stan zależny od historii

**Kurs:** badanie pulmonologiczne, moduł 7, temat 7.6, zaburzenia oddychania podczas snu. Materiał uzupełniający do samodzielnej pracy na papierze, nieoceniany.

> 🛡️ Ćwiczenie nie dotyczy badania ludzi. Wszystkie karty, fazy i stany pochodzą z wymyślonej gry redakcyjnej o katalogowaniu zdjęć krajobrazów. Nie są godzinami snu, wartościami fizjologicznymi, pomiarami ani normami. Nie zmieniaj na podstawie ćwiczenia zachowania człowieka, rytmu snu, leczenia ani postępowania diagnostycznego. Nie zapisuj danych uczestników ani ich doświadczeń zdrowotnych. Materiał wymaga recenzji dydaktycznej przed wykorzystaniem w kursie.

## 1. Cel i zakres pojęcia

W opisie zjawisk, które powtarzają się cyklicznie, ważne jest rozróżnienie między położeniem w cyklu a stanem zależnym od dotychczasowej historii. Można na przykład wiedzieć, że w katalogu rozpoczyna się kolejna faza publikacji, ale nie wiedzieć jeszcze, ile materiałów pozostaje do uporządkowania. Obie informacje odnoszą się do tego samego dnia pracy, lecz nie opisują tego samego. W fizjologii snu analogiczne rozróżnienie ma znaczenie teoretyczne: klasyczny model dwóch procesów oddziela komponent okołodobowy od komponentu homeostatycznego. W tekście naukowym mogą one występować jednocześnie, oddziaływać na siebie i mieć odmienne uwarunkowania.

Nie próbujemy tu odwzorować tych procesów liczbowo. Materiał jest ćwiczeniem rozumowania o dwóch zmiennych i o granicach uproszczonego modelu. Po zakończeniu potrafisz wskazać, który element opisu reprezentuje położenie w uporządkowanym cyklu, który przedstawia stan zależny od historii, a który jest dopiero wynikiem zdefiniowanej konwencji gry. Potrafisz także wyjaśnić, dlaczego identyczna faza nie wystarcza do ustalenia identycznego stanu, i dlaczego ten sam stan nie mówi, w jakim miejscu cyklu się znajdujemy.

### 1.1. Dwie różne osie

W przeglądach dotyczących regulacji snu proces C jest związany z organizacją czasową, a proces S z historią czuwania i snu. To rozróżnienie stanowi podstawę klasycznego modelu, nie wyczerpuje jednak całej biologii snu. Jego elementów nie można utożsamiać z pojedynczym objawem, wynikiem testu ani rozpoznaniem zaburzenia. Przegląd [Sleep Physiology, National Academies, 2006](https://www.ncbi.nlm.nih.gov/books/NBK19956/) przedstawia teoretyczny model; publikacja [Understanding Sleep Regulation in Normal and Pathological Conditions, and Why It Matters](https://pmc.ncbi.nlm.nih.gov/articles/PMC10473105/) z 2023 r. pokazuje szerszy kontekst mechanizmów neuronalnych i granice wiedzy. W ćwiczeniu posługujemy się autonomicznie zdefiniowanymi symbolami, nie wartościami z tych prac.

| Pole | Znaczenie w grze | Czego nie oznacza |
|---|---|---|
| F | faza kalendarza wystawy: A, B, C albo D | faza biologiczna człowieka |
| H | historia kolejki redakcyjnej: pusta, otwarta, pełna | stan zdrowia lub poziom zmęczenia |
| R | reguła przypisania decyzji redakcyjnej | kliniczne kryterium jakiegokolwiek działania |
| W | wynik zastosowania reguły do kompletu danych | prognoza zachowania człowieka |

F zmienia się zgodnie z umowną kolejnością A→B→C→D→A, niezależnie od historii kart. H opisuje kolejkę obrazów jeszcze nieoznaczonych: może pozostać taka sama w kolejnych fazach. R jest jawnie ustaloną tabelą w grze. W może się zmienić, kiedy zmieni się R, nawet bez zmiany F albo H. Wyniku W nie wolno używać jako zastępczego pomiaru F lub H. Jeżeli obie informacje są nieznane, sam W może odpowiadać kilku możliwym parom.

### 1.2. Praktyczne czytanie zapisu

W fikcyjnej redakcji A oznacza stronę o lesie, B stronę o górach, C stronę o jeziorze, D stronę o wybrzeżu. Jest to cykliczna kolejność tematyczna. Kolejka ilustracji ma trzy opisane stany H: pusta (P), otwarta (O) i pełna (K). Są to etykiety, nie uporządkowane wielkości liczbowe. Dwie różne kolejki mogą mieć ten sam stan H. Zapis „B/O” wskazuje temat górski i kolejkę otwartą. Nie oznacza, że w każdym cyklu B kolejka będzie otwarta.

Reguła R1 ma trzy rodzaje oznaczeń redakcyjnych: T = temat, J = kolejka, U = oba. Przy H=P zawsze T; przy H=O i F=A/B zawsze J; przy H=O i F=C/D zawsze U; przy H=K zawsze J. Reguła R2 pozostawia te same przypadki poza F=C, H=O, gdzie używa J. Reguły nie opisują pracy rzeczywistej biblioteki ani nie są instrukcją jej organizacji; służą wyłącznie do nauki rozdzielenia zmiennych.

## 2. Rozwiązany przykład

| Karta | F | H | R | W |
|---|---|---|---|---|
| X1 | B | P | R1 | ? |
| X2 | B | O | R1 | ? |
| X3 | D | O | R1 | ? |
| X4 | C | O | R2 | ? |

X1 otrzymuje T, ponieważ pustej kolejce w R1 zawsze odpowiada znak T. X2 otrzymuje J, choć faza pozostaje identyczna: zmieniła się H. X3 otrzymuje U, choć stan kolejki jest taki sam jak na X2: zmieniła się faza z B na D. X4 otrzymuje J w R2. Gdyby R1 obowiązywała dla X4, wynik byłby U. Nie oznacza to, że zmieniła się kolejka kart lub że cykl zaczął przebiegać inaczej. Zmieniła się konwencja oznaczenia.

Zauważ, że X2 i X4 mają ten sam W, ale różnią się fazą i wersją reguły. Zdanie „wyrównano oba stany” byłoby niepoprawne. Poprawne zdanie brzmi: według podanych reguł dwa różne zapisy otrzymały identyczny znak redakcyjny. Aby wyjaśnić, skąd pochodzi tożsamość końcowego znaku, trzeba zachować obie pary i identyfikatory reguł.

![Autorska mapa pojęć: cztery pola F, H, R, W, cykl jest osobnym kołem, kolejka osobnym szeregiem, reguła tabelą, wynik etykietą](../assets/7_6_praktyka_mapa_cyklu_historii.svg)

```mermaid
flowchart TD
 F["F: faza w cyklu"] --> R["R: jawna konwencja gry"]
 H["H: historia kolejki"] --> R
 R --> W["W: etykieta wyniku"]
 W --> Q["Sprawdź, czy odwrotny wniosek jest jednoznaczny"]
```

Alternatywa: najpierw ustal fazę F i historię H niezależnie od siebie. Dopiero wtedy zastosuj podaną regułę R. Wynik W nie zawsze pozwala odtworzyć jedną konkretną parę F/H. Diagram autorski, nie odwzorowuje fizjologii.

## 3. Pięć niezależnych stanowisk papierowych

Przygotuj pustą kartkę, zapisz cztery nagłówki F, H, R i W. Nie są potrzebne żadne urządzenia, aplikacje pomiarowe ani obserwacje osób. Na każdej stacji wykonaj pełne zadanie przed przejściem do osobnego klucza. Poprawki zapisuj innym kolorem lub znakiem „korekta”, nie wymazując pierwszej odpowiedzi; chodzi o zobaczenie, która część rozumowania była niepełna.

### Stacja A. Ta sama faza, różne historie

Katalogi L i M mają następujące wpisy:

| Zapis | F | H |
|---|---|---|
| L1 | A | O |
| L2 | B | O |
| L3 | C | O |
| L4 | D | P |
| L5 | A | P |
| M1 | A | K |
| M2 | B | K |
| M3 | C | O |
| M4 | D | O |
| M5 | A | O |

1. Uzupełnij kolumnę W według R1 dla wszystkich kart. Zaznacz przykłady tej samej fazy i różnych H.
2. Znajdź parę, w której zarówno F, jak i H są zgodne, oraz parę o zgodnym H, lecz innym F. Porównaj ich W.
3. Porównaj L1 i L5, a następnie M1 i M5. Co dokładnie wróciło do tego samego stanu? Co nie wróciło? Napisz dwa zdania zamiast jednego ogólnego stwierdzenia.
4. Redaktor opisuje L5 słowami „wszystko wróciło do wartości początkowej”. Popraw tę wypowiedź, podając identyfikatory i konkretne pola. Zapisz również, czego nie wiadomo o kartach między L4 i L5.

### Stacja B. Dwie wersje konwencji

| Karta | F | H | W zapisane |
|---|---|---|---|
| N1 | C | O | U |
| N2 | C | O | J |
| N3 | D | O | U |
| N4 | A | K | J |
| N5 | D | P | T |

Katalog opisuje N1 jako R1 i N2 jako R2, dla N3–N5 brakuje identyfikatora wersji.
1. Wyjaśnij zgodność N1 i N2 z obydwiema regułami. Czy ich różne W świadczą o zmianie F lub H?
2. Dla każdej z pozostałych kart zapisz zbiór możliwych wersji R. Wskaż, czy da się ustalić jedną.
3. Karta N6 ma F=C i H=O, ale W=U. Karta N7 ma te same F i H, ale W=T. Załóż, że obowiązywać może tylko jedna z dwóch znanych reguł. Wypisz wszystkie możliwości i zaznacz brak zgodności, jeśli występuje.
4. Napisz krótki wniosek, w którym odróżnisz błąd w zapisie wersji od niemożności ustalenia wersji oraz od braku pasującej reguły. Nie poprawiaj karty automatycznie na podstawie domysłu.

### Stacja C. Od etykiety do przyczynowego opisu

Redaktor proponuje rozpoznawanie fazy wystawy na podstawie znaków T, J i U. Znalazł pięć kart: P1=T, P2=J, P3=U, P4=J, P5=U. Wszystkie zapisano według R1, a pola F/H nie zostały zachowane. Odtwórz zbiór par zgodnych z każdym znakiem, nie wybierając dowolnej jednej.

Następnie karta P6 ujawnia F=D, W=J. Poszukaj wszystkich H zgodnych z R1. Karta P7 podaje H=O, W=J. Poszukaj wszystkich F. Na koniec P8 podaje F=C, W=J, ale nie wiadomo, czy R1 czy R2; wskaż co najmniej dwa wyjaśnienia. Przedstaw wnioski w postaci osobnych zbiorów, z krótkim komentarzem o warunku wersji.

Wybierz dwie karty z tabeli, które mają ten sam W. Napisz, dlaczego wspólny znak nie uprawnia do stwierdzenia wspólnej historii. Wskaż dodatkowe pole, które najbardziej ograniczyłoby możliwości w każdym wybranym przypadku.

### Stacja D. Następstwo i historia

Poniższe wpisy pochodzą z papierowego modelu katalogu. Zapisano je kolejno, lecz między Z2 a Z3 brakuje jednej karty.

| Zapis | F | H | R |
|---|---|---|---|
| Z1 | A | P | R1 |
| Z2 | B | O | R1 |
| brak | ? | ? | R1 |
| Z3 | D | K | R1 |
| Z4 | A | O | R1 |
| Z5 | B | P | R2 |

Przyjmij, że każda kolejna karta odpowiada dokładnie jednej kolejnej fazie cyklu. H nie ma określonej reguły przejścia: w każdym kolejnym wpisie może przyjąć dowolną z trzech etykiet. Uzupełnij tylko to, co wynika z założeń. Dla brakującej karty wyznacz możliwe W. Porównaj Z1 i Z4 oraz Z2 i Z5. Czy zamknięcie cyklu oznacza odtworzenie całej historii, lub odwrotnie? W osobnej kolumnie wpisz „ustalone”, „możliwe” lub „nieustalone” dla swoich wniosków.

Zastanów się, jak zmieniłby się wniosek o fazie brakującej karty, gdyby nie było pewności, że między Z2 a Z3 brakuje dokładnie jednej karty. Nie obliczaj harmonogramu żadnej aktywności człowieka; odnosimy się wyłącznie do modelu redakcyjnego.

### Stacja E. Recenzja infografiki, nie obserwacji

W wymyślonej broszurze wystawy zapisano:
- „Faza B powoduje kolejkę otwartą.”
- „Kiedy H jest pełna, cykl zatrzymuje się.”
- „W równa się wynikowi obiektywnego badania.”
- „Zmiana U na J dowodzi zmiany historii kolejki.”
- „Po powrocie do A odtworzono poprzedni stan całego katalogu.”

Przy każdym zdaniu napisz, co jest nieuprawnione, zaproponuj poprawkę i podaj kontrprzykład z wcześniejszych tabel. Jeżeli kontrprzykład wymaga dopisania jednej fikcyjnej karty, podaj jej pola i zaznacz, że jest to nowy przykład, nie odzyskany zapis.

Na zakończenie stwórz cztery zdania do nowej broszury: o cyklu, historii, regule i wyniku. Dodaj ograniczenie analogii: dlaczego model gry nie jest modelem ilościowym biologii snu i dlaczego nie wolno z niego wyciągać zaleceń ani rozpoznania. Twoja wypowiedź ma być zrozumiała także dla osoby, która nie widzi kolorów na mapie.

## 4. Materiały multimedialne i źródła

Poniższe publiczne odsyłacze służą krytycznej lekturze pojęciowej. Zweryfikowano tytuły i opisy publiczne, nie oglądano pełnych nagrań. Nie kopiowano materiałów ani nie potwierdzono licencji pozwalającej na ich przedruk. Dostęp i napisy zależą od platformy.

| Materiał | Autor/instytucja, data i język | Zakres użycia |
|---|---|---|
| [Dynamic Interplay of Circadian Rhythms and Sleep on Health](https://videocast.nih.gov/watch/d0dd5be0-d5db-11f0-9cf9-12c45c580ad9) | Phyllis C. Zee, NIH WALS, 3.04.2024, EN, USA | publiczny wykład naukowy, kontekst dwóch procesów, link bez kopiowania |
| [Sleep homeostasis and the circadian clock](https://www.youtube.com/watch?v=hSVRjslM5qU) | Tom DeBoer, Leiden University Medical Centre; kanał Translational Sensory & Circadian Neurosci Unit, 5.05.2024, EN, Europa | seminarium, model pojęciowy, link bez kopiowania |
| [Pon ritmo (circadiano) a tu vida](https://www.youtube.com/watch?v=FdrCgxISt7g) | María de los Ángeles Rol de Lama, UMUDivulga, Universidad de Murcia, 1.03.2021, ES | popularyzacja zegara biologicznego, wyłącznie pojęcia, nie porady |

Źródła tekstowe: National Academies, Sleep Physiology (2006); przegląd Understanding Sleep Regulation in Normal and Pathological Conditions, and Why It Matters (2023), odsyłacze w sekcji 1.1. Odczyt pojęć porównawczych nie oznacza zatwierdzenia schematu biologicznego stworzonego samodzielnie ani uprawnienia do praktyki klinicznej.

## 5. Interakcja H5P

[Mapa interaktywna F/H/R/W](../h5p/7_6_praktyka_mapa_cyklu_historii.h5p) to robocza paczka plików do późniejszej recenzji i importu; nie jest uruchomiona w Moodle. Cztery punkty mapy ujawniają objaśnienia, cztery slajdy przedstawiają kolejne pola, animacja GIF raz podświetla je kolejno, trzy pytania przekazują informację zwrotną. Wersja tekstowa powyżej nie wymaga animacji ani obsługi myszy. Po samodzielnej pracy przejdź do [klucza](7_6_praktyka_cykl_historia_klucz.md) i [samotestu](7_6_praktyka_cykl_historia_samotest.md).