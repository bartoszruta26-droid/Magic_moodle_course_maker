# 12.2 — Klucz i informacja zwrotna: mapa kategorii i tożsamość obiektu

Rozwiązania dotyczą wyłącznie fikcyjnych materiałów bibliotecznych. To pomoc do samodzielnej nauki, nie bank egzaminacyjny, system oceniania ani instrukcja klasyfikowania rzeczywistych danych medycznych. Porównaj sposób dochodzenia do wyniku więcej niż sam wynik. Tam, gdzie zadanie pozostawia wybór, inne rozwiązania są dopuszczalne przy jawnym uzasadnieniu.

## Stanowisko 1 — Trzy różne jednostki

Z tabeli odczytujemy K11, K12, K13, K14 i K15, czyli pięć tożsamości. Wierszy jest siedem: dwa w A, trzy w B i dwa w C. Tytuły są trzy: Kształty, Mapy, Strzałki. K11 występuje dwa razy, ale pozostaje jedną kartą. Mapy to tytuł dwóch różnych kart, K13 oraz K15. Gdybyśmy połączyli wszystkie równe tytuły, uzyskalibyśmy trzy grupy tekstowe zamiast pięciu materiałów. Utracilibyśmy rozróżnienie między K11 a K12 i między K13 a K15; taki wniosek nie jest tylko błędem arytmetycznym, lecz błędem jednostki i tożsamości.

Przykładowa etykieta: „Siedem odsyłaczy prowadzi do pięciu zidentyfikowanych kart opisanych trzema różnymi tytułami”. Warto zachować słowo „zidentyfikowanych”, ponieważ w rozszerzeniu zadania mamy ósmy wiersz z brakującym ID. Nie należy go samodzielnie łączyć z K14: współdzielenie tytułu nie stanowi dowodu, że to ten sam egzemplarz. Możliwe jest, że odsyłacz prowadzi do znanej karty K14 albo do innej karty o tym samym tytule. Jeśli zakładamy, że każdy wiersz opisuje istniejącą kartę, a brak dotyczy tylko jej ID, suma różnych kart wynosi co najmniej pięć i najwyżej sześć. Liczba odsyłaczy nadal jest precyzyjnie osiem. Można wprowadzić osobny status „ID nieustalone” i poprosić o potwierdzenie zamiast wykreślać wiersz.

Jeśli policzyłeś trzy karty, wróć do pierwszych dwóch wierszy: mają identyczny tekst, ale różne ID. Jeśli policzyłeś siedem, przyjrzyj się wierszom 1 i 3. Zasada, której potrzebujesz, nie zależy od języka tytułów ani kolejności działów.

## Stanowisko 2 — Poziom ma znaczenie

| Węzeł | dzieci bezpośrednie |
|---|---|
| Q | A, B |
| A | M |
| M | K21 |
| B | K21, K22 |

Od Q do K21 istnieją dwie ścieżki: Q→A→M→K21, długość 3; Q→B→K21, długość 2. A jest przodkiem K21, ale nie jest jego bezpośrednim rodzicem. B jest zarówno bezpośrednim rodzicem, jak i przodkiem. Jedynymi kartami w nieograniczonym zbiorze potomków Q są K21 oraz K22; K21 wystąpi w takim zbiorze dokładnie jeden raz. Jeżeli pytamy o dzieci Q, odpowiedź brzmi A i B, ponieważ nie ma żadnej strzałki wychodzącej bezpośrednio z Q do karty. Nie sumujemy liczby ścieżek jako liczby obiektów.

Przy dodaniu K21→Q powstają dwie zamknięte drogi Q→B→K21→Q oraz Q→A→M→K21→Q. To sprzeczne z umową naszej planszy, która wymaga grafu bez cykli. Odpowiedź nie powinna polegać na powtarzaniu przejścia w nieskończoność ani uznaniu wielokrotnej wizyty za nowe karty. Można zaznaczyć nową relację jako wymagającą objaśnienia i zachować dotychczasowe dane. Nie mamy od autora informacji o przyczynie jej dodania.

Dodatkowa refleksja: dla modelu z inną konwencją strzałki wskazywałyby pojęcie szersze, nie węższe. W takiej sytuacji rysunek wyglądałby odwrócony, lecz przy odpowiednim odczycie relacje znaczeniowe pozostałyby takie same. Sprawdź legendę przed wnioskowaniem o rodzicu czy potomku.

## Stanowisko 3 — Trzy zbiory

Wpisów jest 4+3+3=10. Różnych ID jest siedem, K31–K37. Przecięcie A i B to K32,K34, czyli dwa; A/C to K34, jeden; B/C to K34, jeden. Wspólna część wszystkich trzech to K34, jeden. Zatem 10−2−1−1+1=7. Wyraz dodany na końcu przywraca K34: w sumie początkowej liczyliśmy go trzy razy, następnie odjęliśmy trzy przecięcia, pozostawiając zero. Chcemy policzyć jeden raz, więc dodajemy raz.

Można rozwiązać zadanie bez wzoru: zapisujemy K31,K32,K33,K34 z A, potem z B dopisujemy K35 (K32 i K34 już były), a z C dopisujemy K36,K37 (K34 już był). Powstaje siedem ID. Oba rozwiązania muszą dać to samo, ponieważ odnoszą się do tej samej definicji zakresu. Jeśli jednego nie da się prześledzić, drugie jest niezależnym sposobem sprawdzenia rachunku, nie nowym źródłem danych.

Podpis: „Dziesięć odsyłaczy odpowiada siedmiu różnym kartom; karta K34 jest dostępna z trzech działów”. Gdy ktoś przygotowuje miejsce na dziesięć drukowanych odsyłaczy, liczba dziesięć nadal jest potrzebna. Gdy przygotowuje siedem unikalnych materiałów, potrzeba siedmiu różnych zestawów. Powtórzenie nie jest samo w sobie błędem katalogu, błędem jest mylenie pytania, na które odpowiada liczebność.

## Stanowisko 4 — Dwa widoki, jedna populacja kart

| dział | L1 | suma | L2 | suma |
|---|---|---:|---|---:|
| A | K31,K32,K33 | 3 | K31,K33 | 2 |
| B | K35 | 1 | K32,K34,K35 | 3 |
| C | K34,K36,K37 | 3 | K36,K37 | 2 |
| wszystkie | K31–K37 | 7 | K31–K37 | 7 |

W L2 zmieniły swój wybrany rodzic K32 oraz K34. K32 w L1 było pod A, w L2 pod B; K34 było pod C, następnie pod B. Spadek liczebności A i C o jeden nie jest utratą egzemplarzy, ponieważ identyfikatory nadal istnieją. B zwiększyło liczbę wyświetlanych kart o dwa bez zmiany pełnego katalogu. Zależnie od celu można przyjąć regułę pierwszego dopuszczalnego działu według ustalonego porządku A, B, C albo kolejność C, B, A; oba widoki są rozłączne, jeżeli każda karta ma przynajmniej jedno przypisanie. Należy udokumentować regułę oddzielnie od źródła i nie utożsamiać jej z dowolnym standardem zewnętrznym.

Poradziłbym osobie łączącej widoki, by najpierw ustaliła, czy liczy odsyłacze, czy unikalne ID. Suma 7+7=14 opisuje dwa zestawienia po siedem pozycji, a nie czternaście kart. Unia ID L1 i L2 to nadal siedem. Natomiast po odtworzeniu całego katalogu źródłowego liczba relacji jest większa niż siedem i nie odzyskamy ich wszystkich wyłącznie z L1. Na przykład K34 pod A nie występuje ani w L1, ani w L2, choć relacja źródłowa istnieje. To konkretny dowód, że nawet dwa wybrane widoki nie gwarantują rekonstrukcji pełnej sieci.

## Stanowisko 5 — Komunikat możliwy do audytu

Pełne znane źródło ma dziesięć odsyłaczy do siedmiu kart. Niepełny wydruk po pominięciu wiersza K37 ma dziewięć odsyłaczy do sześciu zidentyfikowanych kart. Różnica dotyczy kompletności wydruku, nie dowodzi usunięcia karty z katalogu. Dodatkowa kreska nie odpowiada w sposób jednoznaczny ani nowemu materiałowi, ani odsyłaczowi. Nie możemy jej doliczyć, dopóki nie ustalimy, co reprezentuje. Osoba widząca wyłącznie wydruk zna dziewięć wpisów z ID; nie może wiedzieć, czy katalog źródłowy obejmuje dokładnie siedem kart, bez porównania z pełnym źródłem.

Przykład komunikatu: „Pełna tabela zawiera 10 przypisań i siedem unikalnych ID. W niepełnym wydruku obecnych jest dziewięć przypisań do sześciu ID; brak K37 jest potwierdzony porównaniem z tabelą. Dodatkowa kreska pozostaje nieopisana i nie jest uwzględniona w żadnym z podsumowań”. Pytanie do autora: „Co oznacza kreska obok K34 i czy jest przypisana do konkretnego wiersza lub identyfikatora?”. Nie sugeruj w pytaniu, że autor dodał nową kartę lub popełnił błąd. Odpowiedź może wskazywać np. znak kontrolny, nie nową relację.

Przykład własnego modelu: A→X1, A→X2, B→X2, B→X3, C→X3, C→X4. Widok pierwszy wybiera X2 pod A i X3 pod B; drugi X2 pod B i X3 pod C. Wszystkie cztery obiekty zachowane, sześć relacji w źródle. Sprawdź własną planszę, czy każda karta ma co najmniej jedno przypisanie, czy obie linearizacje wybierają tylko istniejące relacje i czy żadna karta nie została policzona podwójnie w jednym rozłącznym widoku.

## 📝 Rubryka samodzielnego namysłu (bez punktów i ocen)

| Umiejętność | Jeszcze potrzebuję ćwiczenia | Potrafię samodzielnie |
|---|---|---|
| Tożsamość | używam tytułu zamiast ID | rozróżniam liczbę napisów, wpisów i kart |
| Hierarchia | mylę dziecko z potomkiem | odczytuję relację bezpośrednią i ścieżkę |
| Łączenie | sumuję grupy nakładające się | kontroluję unikalne ID i przecięcia |
| Widok | zakładam, że spadek działu oznacza utratę | sprawdzam zakres i regułę wyboru |
| Niepewność | uzupełniam niewiadome domysłem | zostawiam nieustalone ID i opisuję źródło |

Wybierz jeden wiersz wymagający pracy i wróć do odpowiedniego stanowiska, następnie spróbuj opisać metodę własnymi słowami. Jeśli potrafisz uzasadnić wynik bez rysunku i odtworzyć go na papierze, porównaj z [samotestem](12_2_praktyka_galezie_tozsamosc_samotest.md). Nie przenoś żadnego z tych fikcyjnych symboli ani reguł wyboru do rzeczywistej klasyfikacji klinicznej; ćwiczenie kończy się na logice relacji i dokumentowaniu granic informacji.
