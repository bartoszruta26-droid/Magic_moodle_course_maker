# 8.10. Dwie kopie, jedna wspólna przeszkoda – ćwiczenie formujące 🗂️

Powiązanie z tematem 8.10 kursu pulmonologii ogranicza się do rozumienia pojęcia redundancji i granic wnioskowania o dostępności. Wszystkie przykłady to hipotetyczne papierowe katalogi wystawy. Nie dotyczą sprzętu ratunkowego, urządzeń medycznych, infrastruktury technicznej, żadnej procedury ratunkowej, osób, wyników, diagnostyki lub leczenia. Litery oznaczają tylko umowne karty i abstrakcyjne warunki w zadaniu. Nie używamy modeli do projektowania, testowania lub oceny rzeczywistych urządzeń ani systemów. Praca jest nieoceniana i samodzielna.

## Cel
Rozróżnisz liczbę kopii od liczby odrębnych podstaw ich dostępności, wyjaśnisz wspólną przyczynę niedostępności, sprawdzisz założenie o niezależności zdarzeń w pełnej tabeli umownych przypadków i ograniczysz wniosek do zakresu modelu. Nie chodzi o liczbę rezerw do wykorzystania ani o planowanie zasobów. Skupiamy się na tym, że jedna przeszkoda może dotyczyć dwóch zapisów jednocześnie, mimo że każdy istnieje jako odrębna kartka. 

Wszystkie stacje można rozwiązać czytając opisy i zapisując odpowiedzi. Nie przeprowadzaj żadnego rzeczywistego testu ani doświadczenia. W każdym zadaniu zacznij od zdefiniowania, co w danej tabeli oznacza symbol N (niedostępny). Następnie zapisz przypadki obu kart, wspólny warunek i granicę informacji. Po wykonaniu stacji odczytaj [klucz](8_10_praktyka_kopie_i_wspolna_przeszkoda_klucz.md). [Samosprawdzenie](8_10_praktyka_kopie_i_wspolna_przeszkoda_samosprawdzenie.md) jest dobrowolne, bez punktów i limitu czasu.

## Teoria: kopie, zdarzenia i niezależność
W fikcyjnym archiwum istnieją dwie karty zawierające ten sam umowny tekst, A i B. W zadaniu uznajemy tekst za dostępny, jeżeli co najmniej jedna z kart spełnia określony warunek odczytu. Symbol D oznacza, że według przyjętej reguły kartę można odczytać; N, że nie można. Nie zależy to od umiejętności jakiejś osoby: status jest w całości dany w opisie abstrakcyjnego przypadku. Zdarzenie N dla obu kart jednocześnie jest przecięciem dwóch zdarzeń, nie prostą sumą wszystkich przypadków N.

W matematyce zdarzenia A i B są niezależne, jeśli prawdopodobieństwo ich wspólnego wystąpienia jest iloczynem prawdopodobieństw każdego z osobna. Z samej liczby egzemplarzy ani z tego, że mają osobne identyfikatory, niezależność nie wynika. W modelach, które ją zakładają, można liczyć wspólne zdarzenie przez iloczyn. NIST, w ogólnym omówieniu modelu równoległego, wskazuje właśnie niezależność jako założenie modelu. W naszym czysto papierowym zadaniu podobna zależność służy wyłącznie do porównania tablic umownych stanów, nie do obliczania bezpieczeństwa rzeczywistych systemów.

Jeżeli obie kopie zależą od tego samego warunku W, a W przestaje obowiązywać w niektórych fikcyjnych przypadkach, może to prowadzić do jednoczesnej niedostępności obu kart. Zjawisko nazywamy wspólną przyczyną. Dodatkowa kartka nadal istnieje jako egzemplarz, lecz w odniesieniu do W nie tworzy odrębnej podstawy dostępności. Trzeba odróżnić wspólną przyczynę od zwykłego odnotowania dwóch przypadków N w tym samym wierszu. Współwystąpienie nie pozwala ustalić przyczyny, chyba że podano ją jawnie w opisie modelu. Nie utożsamiamy też braku znanej wspólnej przyczyny z dowodem niezależności.

Przypadki D i N zapisujemy zawsze dla tej samej wersji katalogu, tego samego umownego warunku i tej samej jednostki opisu. Jeśli A i B mają po dwa przypadki N, nie wiemy jeszcze, czy są to te same dwa przypadki. Dopiero pełne przyporządkowanie pozwala policzyć wspólne niedostępności. Używamy równego ważenia wyłącznie wtedy, gdy treść zadania stwierdza, że cztery albo osiem hipotetycznych wierszy są jednakowo ważnymi możliwościami. Nie są to zaobserwowane częstości ani empiryczna estymacja ryzyka.

## Przykład rozwiązany
Dwie hipotetyczne wersje katalogu M i N opisano w czterech jednakowo ważnych wierszach:

| Przypadek | M: A | M: B | N: A | N: B |
|---|---|---|---|---|
| 1 | D | D | D | D |
| 2 | D | N | D | D |
| 3 | N | D | N | N |
| 4 | N | N | N | N |

W obu modelach każda z dwóch kart jest niedostępna w dwóch spośród czterech przypadków. W M wspólne N występuje raz, czyli 1/4 w umownym równoważnym modelu; przy dostępności co najmniej jednej karty mamy trzy wiersze z D. W N wspólne N występuje dwa razy, czyli 2/4; dwa wiersze zawierają co najmniej jedno D. Iloczyn marginalnych udziałów 1/2 × 1/2 wynosi 1/4. Pasuje do M, ale nie do N. W M tabela jest zgodna z niezależnością tych dwóch konkretnych zdarzeń N przy równych wagach. W N zdarzenia są zależne, gdyż zawsze współwystępują w przedstawionej tabeli. Jeżeli dodatkowa legenda mówi, że oba N wynikają z tego samego warunku W, można nazwać go wspólną przyczyną. Bez takiej legendy sama tabela nie ujawnia mechanizmu.

![Mapa kopii, wspólnego warunku, modeli i wniosku](8_10_praktyka_kopie_i_wspolna_przeszkoda.svg)

[H5P: cztery karty rozumowania](../h5p/8_10_praktyka_kopie_i_wspolna_przeszkoda.h5p) przewiduje odkrywanie tabel i etapów oraz pytania z wyjaśnieniem. Alternatywa tekstowa: dwie kopie, następnie ewentualny wspólny warunek; osobne zestawienie pełnej tabeli; porównanie wspólnych N z iloczynem marginalnych udziałów. Wnioski wyłącznie o fikcyjnej tablicy. Nie potwierdzono renderu w Moodle, nie trzeba korzystać z animacji.

```mermaid
flowchart TD
 A["Dwie karty w papierowym modelu"] --> B["Osobne warunki D/N"]
 B --> C["Pełne przyporządkowanie stanów"]
 C --> D["Policz wspólne N"]
 D --> E["Porównaj z iloczynem przy przyjętych równych wagach"]
 E --> F["Sprawdź, czy podano wspólną przyczynę"]
 F --> G["Wniosek wyłącznie w granicach tabeli"]
```

Alternatywa: najpierw liczba kart, potem zakres warunku, następnie tablica wspólnych stanów, porównanie matematyczne i osobne pytanie o przyczynę. Nie jest to drzewo usterek ani schemat realnego wyposażenia.

## Stacje praktyczne

### 1. Dwie niezależne i dwie całkiem zależne tablice
W czterech równoważnych przypadkach katalog A ma stany D, D, N, N. Wersja B1 ma stany D, N, D, N; wersja B2 ma stany D, D, N, N. Zestaw obie tabele z katalogiem A. Policz odrębnie udziały N dla każdej karty i ich wspólnych N. Zapisz udział przypadków, w których dostępna jest co najmniej jedna karta. Porównaj wyniki dla B1 i B2 z iloczynem udziałów.

Czy można na podstawie samych marginesów odróżnić B1 od B2? W którym wariancie konkretna tablica spełnia matematyczną równość wymaganą dla niezależności obu zdarzeń? Nie przypisuj przyczyny w wariancie B2, ponieważ jej nie podano. Wymyśl dwie odrębne fikcyjne legendy, które mogłyby prowadzić do tego samego współwystąpienia, na przykład wspólny warunek W i regułę, według której zapis B naśladuje status A. Rozdziel opis danych i interpretację ich źródła.

### 2. Jawny wspólny warunek
Obie kartki potrzebują wspólnej strony legendy L do odczytania swoich symboli. W umownym katalogu dostarczono pięć przypadków bez wag: 
- I: L dostępna, A i B kompletne.
- II: L dostępna, A pusta, B kompletna.
- III: L niedostępna, obie karty kompletne.
- IV: L dostępna, A kompletna, B pusta.
- V: L niedostępna, A pusta, B kompletna.

Przyjęta reguła mówi, że odczyt karty wymaga zarówno pełnej karty, jak i dostępności L. Przepisz dla każdej karty oddzielnie „kompletna/pusta” i „D/N”. Ustal, w których przypadkach oba N można powiązać z jednym jawnie opisanym warunkiem. Czy kompletność obu kart w III gwarantuje możliwość odczytu? Wypisz przypadek, w którym brak tylko jednej karty nie wyłącza drugiej. Nie obliczaj prawdopodobieństwa: podano listę scenariuszy bez wag, nie przestrzeń jednakowo prawdopodobnych wyników. Napisz wniosek słowny bez odnoszenia się do jakiejkolwiek rzeczywistej infrastruktury.

### 3. Zmiana liczby kopii bez zmiany wspólnego warunku
Katalog T obejmuje dwie karty A i B, które według reguły wymagają obecności strony L. Katalog T2 dodaje trzeci egzemplarz C, jednak jego zapis również opiera się na tej samej stronie. Zdefiniowano trzy przypadki: wszystkie karty kompletne i L obecna; A pusta, B oraz C kompletne i L obecna; wszystkie karty kompletne i L nieobecna. 

Wypisz wyniki dostępności tekstu w T oraz T2. Podaj, w którym przypadku trzeci egzemplarz nie zmienia statusu wspólnego warunku. Następnie skonstruuj odrębny abstrakcyjny przykład na papierze, w którym karty są niekompletne w odmiennych przypadkach, ale warunek L występuje w każdym z nich. Czy trzecia kartka automatycznie rozstrzyga wszystkie pozostałe niewiadome? Rozróżnij liczbę kopii od informacji, na której opiera się każda kopia. Nie proponuj sposobów poprawy rzeczywistego bezpieczeństwa, analizuj tylko hipotetyczną regułę dostępności dokumentu.

### 4. Inne liczby, podobny problem
W ośmiu jednakowo ważnych wierszach A jest N w przypadkach 1 i 2. B jest N w przypadkach 1, 2, 3 i 4. Policz udziały N i udział wspólnych N. Porównaj z iloczynem. Zmień teraz wyłącznie pozycje B: N w przypadkach 3, 4, 5 i 6, pozostałe D. Czy marginesy uległy zmianie? Czy wspólne N się zmieniły? Opracuj trzeci wariant B, w którym przy niezmienionych marginesach tablica spełnia właściwą równość matematyczną dla niezależności. Podaj wszystkie cztery liczności kategorii DD, DN, ND, NN.

Wyjaśnij, dlaczego mówienie „B ma więcej stanów N niż A, więc wspólna niedostępność jest większa” jest zbyt mocne w porównaniu dowolnych takich tablic. Wspólne zdarzenie zależy od powiązania wierszy, nie tylko od marginalnych liczb. Zanotuj, że podane wiersze są czysto umowne i nie wynikają z obserwacji.

### 5. Wspólna przyczyna czy współwystąpienie?
Z katalogu U zachowano dwa scenariusze z NN oraz jeden z DD. Nie ma informacji o innych możliwościach ani o wadze każdego scenariusza. Karta komentarza twierdzi, że dwa scenariusze NN dowodzą wspólnej przyczyny. Karta druga stwierdza, że oddzielne etykiety A i B dowodzą niezależności. Oceń oba komentarze.

Podaj minimalne dodatkowe informacje, które pozwoliłyby ustalić, czy wspólny warunek był obecny w modelu. Oddziel informacje o założeniach reguły od pełności zbioru przypadków. Zaproponuj dwa różne pełne opisy scenariuszy, oba zgodne z tymi trzema zachowanymi wierszami: w jednym podany jest wspólny warunek, w drugim odrębne reguły, które w tych dwóch przypadkach dają ten sam status. Nie szacuj udziałów z niepełnej listy. Zapisz ograniczony raport, w którym współwystąpienie nie staje się automatycznie twierdzeniem przyczynowym.

### 6. Zależność od definicji dostępności
Dwie kartki R zawierają tekst o dwóch fikcyjnych obiektach. W wariancie W1 warunek D oznacza „kartka istnieje i zawiera oba zdania”. W wariancie W2 oznacza „kartka zawiera oba zdania i da się zinterpretować wspólne skróty według legendy”. Każda kartka ma oba zdania we wszystkich trzech scenariuszach; w jednym scenariuszu nie ma legendy, która jest potrzebna obu kartkom, w dwóch pozostałych legenda jest obecna. 

Porównaj tabelę stanów W1 i W2. Czy zmiana definicji zmienia liczbę egzemplarzy? Czy zmienia udokumentowane wspólne N? Wypisz informacje, bez których nie wolno przenosić wyniku z W1 do W2. Przygotuj krótką notatkę określającą warunek D, liczbę znanych scenariuszy, wspólne N i granicę wniosku. Zwróć uwagę, że nie analizujemy rzeczywistej sytuacji ratunkowej i nie formułujemy zaleceń technicznych. Nie zamieniaj definicji dostępności na twierdzenie o tym, że tekst jest prawidłowy: jego poprawność merytoryczna nie była sprawdzana.

## Źródła
- [NIST/SEMATECH e-Handbook, Parallel or redundant model](https://itl.nist.gov/div898/handbook/apr/section1/apr183.htm), wyłącznie pojęcie niezależności w modelu matematycznym; nie stosujemy wskazówek do realnego wyposażenia.
- [OpenStax, Contemporary Mathematics, 7.9 Conditional Probability and the Multiplication Rule](https://openstax.org/books/contemporary-mathematics/pages/7-9-conditional-probability-and-the-multiplication-rule), EN, USA, zasady matematyczne.

Publiczne multimedia o ogólnej matematyce, bez urządzeń i kliniki; metadane sprawdzono 27.12.2026. Nie potwierdzono odtwarzania i prawa kopiowania, korzystanie nie jest konieczne.
- [Probability explained | Independent and dependent events](https://www.youtube.com/watch?v=uzkc-qNVoOk), Khan Academy, USA, EN, 03.08.2011.
- [Pravděpodobnost kombinace nezávislých jevů](https://www.youtube.com/watch?v=J_FPYRnZ7RM), KhanAcademyCzech, CZ, Czechy, 25.02.2021.
- [Sucesos incompatibles y sucesos independientes. Probabilidad](https://mediateca.educa.madrid.org/videointeractivo/oxnx55rqlysqkeff), Mediateca de EducaMadrid, Ana Belen C., Hiszpania, ES, 14.01.2021; materiał interaktywny o rozróżnieniu niezależności i rozłączności.

Własna grafika i animacja bez muzyki, materiałów chronionych i danych rzeczywistych. Nie jest to instrukcja techniczna ani medyczna.