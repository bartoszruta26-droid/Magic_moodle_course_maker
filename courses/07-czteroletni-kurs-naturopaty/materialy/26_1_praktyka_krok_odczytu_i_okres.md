# 🧩 26.1. Praktyka formująca: krok odczytu a pozorny okres powtarzania

**Czteroletni kurs naturopaty, semestr III, temat 26.1: czytanie dokumentacji kardiologicznej.** Odrębny materiał przygotowawczy wyłącznie do rozumienia, że zapis próbek nie musi zachowywać wszystkich cech cyklicznego układu. Wszystkie ciągi składają się z fikcyjnych liter na papierowej taśmie. Nie są zapisem EKG, pulsu, czasu pracy serca, parametrów urządzenia ani obserwacji człowieka. Nie testujemy aparatów, nie interpretujemy zapisów klinicznych, nie obliczamy progów, nie dobieramy ustawień rejestracji i nie uczymy procedury diagnostycznej. Materiał nieoceniany, do samodzielnej pracy na papierze.

## 🎯 Efekt uczenia się

Odróżnisz długość cyklu w pełnym ciągu symboli od długości powtórzenia w liście odczytów. Przyjmując jawnie określony początek oraz krok wybierania pól, policzysz kolejność wybranych liter i pokażesz, kiedy nieodczytane pozycje zmieniają rzeczywisty charakter pełnego wzoru. Zbudujesz dwa różne ciągi, które przy tej samej regule dają identyczne odczyty. Uzasadnisz, dlaczego zmiana początku odczytu lub kroku nie jest równoznaczna ze zmianą obiektu. Nie będziesz ustalał częstotliwości żadnego urządzenia ani wiarygodności rzeczywistego badania: ćwiczenie ma pomóc precyzyjnie czytać metadane zapisów i rozpoznawać ograniczenie samego opisu.

## 📖 Teoria: pełny ciąg, odczyt i pozorne powtórzenie

W matematyce i teorii sygnałów pojęcie próbkowania oznacza reprezentowanie pewnej wielkości przez wartości wybrane w określonych punktach. W wykładach MIT OpenCourseWare dotyczących próbkowania i aliasingu pokazano, że różne sygnały mogą prowadzić do takich samych próbek w określonych warunkach; odtworzenie wymaga dodatkowych założeń. Nie będziemy rekonstruować sygnału ciągłego, wykonywać transformacji, analizować właściwości urządzeń ani wykorzystywać reguł projektowych. Nasze taśmy są skończonymi zapisami złożonymi z liter, a umowne pozycje 0,1,2... nie oznaczają czasu rzeczywistego. Pracujemy na najprostszym modelu, który pozwala dostrzec niejednoznaczność opisu cyklicznego.

Przyjmijmy, że taśma P składa się z wzoru AB powtórzonego kilkakrotnie. Numerujemy pola od zera. Odczyt oznaczony (s,k) polega na wyborze pola początkowego s i kolejnych pól o indeksach s+k, s+2k, s+3k, aż do końca taśmy. Wartość k jest krokiem wyłącznie w liczbie pól w tej papierowej zagadce. Dla k=1 i s=0 wybieramy kolejno wszystkie pola, przy k=2 i s=0 wybieramy pola parzyste. Jeśli taśma zawiera ABABAB, wynik tego drugiego odczytu brzmi AAA, mimo że pełny wzór się zmienia. Znak w odczytanej pozycji jest prawdziwym znakiem z tej pozycji, ale lista nie pokazuje tego, co znajduje się pomiędzy nimi.

Pojęcie okresu pełnego wzoru stosujemy tylko wtedy, gdy podajemy założenie o powtarzaniu określonej sekwencji od początku. Na przykład w zadanej konstrukcji ABABABAB wzór AB ma długość dwóch pozycji i został jawnie zdefiniowany jako powtarzany. W liście odczytów A A A A mamy pozorny stały wzór. Nie znaczy to, że pełna taśma jest stała. Jeżeli powtórzenie w liście zawiera dwa elementy, mówimy o dwóch **odczytach**, nie automatycznie o dwóch polach. Odległość między początkiem dwóch powtórzeń w zapisanej liście można wskazać na oryginalnych indeksach, lecz nie wolno utożsamiać jej z najkrótszym okresem pełnego ciągu bez odrębnej informacji.

W literaturze aliasing opisuje niejednoznaczność, gdy różne wzory stają się nierozróżnialne po próbkowaniu. W naszych zadaniach używamy jedynie analogii: dwie taśmy, różne na niektórych polach, mogą mieć identyczne litery na wszystkich wybranych pozycjach. To nie jest twierdzenie o jakości rejestracji klinicznej ani zalecenie doboru kroku. Właściwe pytanie brzmi, jakie pola obejmuje konkretny opis, czy zachowano oryginalne indeksy i czy podany okres dotyczy pełnego wzoru czy odczytanej listy. Bez tej dokumentacji można pomylić ich jednostki, nawet jeśli same litery zostały skopiowane bez błędu.

Krok może także zmienić kolejność, z jaką pojawiają się symbole w cyklu odczytów. Dla powtarzanej sekwencji ABC i wybierania co dwa pola od zera otrzymamy A,C,B,A,C,B. To nie jest odwrócenie całej taśmy ani zmiana sposobu układania liter. Jest to wybór różnych pozycji w kolejnych powtórzeniach wzoru. Jeżeli ktoś na podstawie listy próbek podpisze pełną taśmę jako ACBACB, może przedstawić wzór, którego nigdy nie zapisano na sąsiednich polach. Dlatego zachowanie odstępów i pozycji jest kluczowe dla opisu.

![Cztery fazy: pełny wzór, krok, przesunięcie początku i pozorne powtórzenie](26_1_praktyka_krok_odczytu_i_okres.svg)

```mermaid
flowchart TD
 A["📝 Pełny papierowy ciąg"] --> B["Początek s i krok k"]
 B --> C["Lista indeksów"]
 C --> D["Litery wybranych pól"]
 D --> E["Powtarzanie w odczytach"]
 E --> F["Nie utożsamiaj z okresem pełnej taśmy"]
```

Alternatywa tekstowa: odczyt wybiera indeksy według reguły, z nich otrzymujemy listę liter. Powtórzenie w liście opisuje tylko wybrane pola i zależy od s oraz k. Pełnego wzoru nie odtwarzamy z samych odczytów bez dodatkowej informacji.

## 🧪 Rozwiązany przykład

| Indeks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Taśma P | A | B | A | B | A | B | A | B |

Dla (s,k)=(0,2) indeksy to 0,2,4,6, a odczyty A,A,A,A. Dla (1,2) indeksy 1,3,5,7, odczyty B,B,B,B. To ta sama taśma, różne początki odczytu. Jeżeli opisujemy jedynie wynik bez indeksów, można sądzić, że pierwsza lista pochodzi ze stałej taśmy A, druga ze stałej B. W rzeczywistości znamy pełną taśmę i wiemy, że żadna z tych konkluzji nie opisuje wszystkich pól.

Jeśli wybierzemy (0,3), mamy indeksy 0,3,6, litery A,B,A. Zmieniło się k, nie taśma. Krótka lista nie dowodzi sama w sobie, że pełny wzór ma długość określoną przez jej liczbę elementów. W zadaniu jawnie podano wzór AB. Możemy odtworzyć pozycje odczytów zgodnie z konwencją, ale nie wolno na tej podstawie ustalić prędkości żadnego procesu ani wnioskować o zaburzeniu. Kontrprzykład: taśma Q=AAAAAAAA daje w (0,2) tę samą listę A,A,A,A, choć jest odmienna od P. Taki dowód nie wymaga żadnego algorytmu ani aparatu.

## ✍️ Pięć stacji papierowych

Przepisz taśmy i ich indeksy. Przy każdym zadaniu zapisz s, k, wybrane indeksy oraz odczytane litery. Jeżeli podano skończoną taśmę, kończ przy ostatnim dostępnym polu – nie dopisuj dalszych symboli z domysłu. Jeśli zadanie mówi o zdefiniowanym powtarzającym się wzorze, możesz odwołać się do tej definicji, zachowując oddzielnie obserwowany fragment. Wszystkie indeksy są umowne. Nie stosuj tych liczb do aparatury, dane nie reprezentują rytmu serca ani innych sygnałów biologicznych.

### Stacja 1. Dwie listy z jednej taśmy

Taśma R to jawnie powtórzony blok ABABABABABAB, pozycje 0–11.

a. Zapisz odczyty (0,1), (0,2) i (1,2). W każdym podaj indeksy oraz litery. Porównaj liczbę wybranych pól z liczbą liter A i B w pełnej taśmie.

b. Opracuj dwa krótkie opisy dla (0,2) i (1,2): „lista odczytów zawiera wyłącznie ...”. Zaznacz, że zdanie nie dotyczy pełnej taśmy. Uzasadnij, dlaczego dwa pozornie przeciwne opisy mogą być prawdziwe równocześnie.

c. Oblicz odczyt (0,3), zapisz indeksy i litery. Jeśli znajdziesz powtarzający się układ dwóch liter w liście, wyraź jego długość w liczbie odczytów. Wskaż oryginalną odległość indeksów między dwoma początkami takiego układu.

d. Kolega uznaje, że po zmianie k z 2 na 3 pełna taśma zaczęła się zmieniać. Napisz korektę: co zostało zmienione, a co pozostało takie samo. Nie proponuj ustawienia dla urządzenia; odnosimy się tylko do liter.

### Stacja 2. Trójelementowy wzór i kolejność odczytów

Taśma S to jawnie zdefiniowany blok ABC powtarzany cztery razy, 0–11.

a. Oblicz listę dla (0,2). Zapisz indeksy, a potem rozdziel wynik na powtarzające się trójki. Porównaj kolejność w pełnym bloku ABC z kolejnością trójki w odczytach.

b. Wykonaj (1,2). Zaznacz pierwsze trzy litery i kolejne trzy. Czy obie listy różnią się nazwami liter, czy miejscem rozpoczęcia powtarzającego się porządku?

c. Wykonaj (0,3) i (2,3). Które litery pojawią się w tych odczytach, a których nie będzie? Wskaż, czy brak litery w liście oznacza jej brak w pełnej taśmie.

d. Napisz krótkie wyjaśnienie, dlaczego wektor kroków i początek są ważne dla odczytu cyklicznego wzoru, nawet gdy odczytane litery zostały bezbłędnie przepisane. Nie wyciągaj wniosków o rzeczywistym czasie.

### Stacja 3. Dwa różne wzory, identyczna lista

| Indeksy | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U | A | B | A | B | A | B | A | B | A | B | A | B |
| V | A | C | A | D | A | C | A | D | A | C | A | D |

a. Podaj pełne jawnie konstruowane powtarzające się bloki U i V. Oblicz odczyt (0,2) dla obu i wskaż, dlaczego identyczność list nie pozwala ustalić długości pełnego wzoru.

b. Oblicz (1,2) dla U i V. Czy te dodatkowe listy rozróżniają obie taśmy w tej konkretnej zagadce? Zapisz pełny adres przykładowego odmiennego pola i nie określaj, jaki odczyt należy prowadzić w realnej aparaturze.

c. Oblicz (0,3) dla obu. Porównaj kolejność liter i wskaż pierwszy indeks, przy którym odczyty różnią się w tym wariancie. Wyjaśnij, czemu dodatkowe dane mogą rozróżnić te dwa przykłady, lecz nie stanowią uniwersalnej gwarancji odtworzenia dowolnego ciągu.

d. Zbuduj własną taśmę W o długości 12, różniącą się od U i V, która w (0,2) również da sześć A. Zachowaj zadane parzyste pola, pozostałe wymyśl jawnie. Napisz, jaka informacja nie została zachowana w odczycie.

### Stacja 4. Powtórzenie w liście nie jest okresem taśmy

Taśma T została utworzona przez trzykrotne powtórzenie bloku AABC, 0–11. Nie mierzymy żadnego czasu; pełny blok ma cztery pozycje.

a. Oblicz (0,2): indeksy i odczyty. Wskaż, jaki wzór widzimy w liście i ile odczytów ma jedno jego powtórzenie. Uwzględnij, że taśma T miała cztery pola na blok.

b. Powtórz dla (1,2). Porównaj ułożenie liter w listach (0,2) i (1,2). Czy znajomość długości powtarzania odczytanej listy pozwala określić z osobna zawartość obu rodzajów pola?

c. Oblicz (0,4) i (2,4). Sprawdź, czy obydwie listy są stałe. Wyszczególnij indeksy, które je utworzyły. Nie utożsamiaj stałości z rzeczywistą niezmiennością taśmy.

d. Ktoś napisał „okres taśmy = 2”, ponieważ w (0,2) widzi AB. Zredaguj poprawne zdanie z rozdzieleniem okresu zdefiniowanego pełnego bloku i długości powtórzenia w liście odczytów. Podaj, ile oryginalnych pozycji dzieli początki powtórzeń AB w tym konkretnym odczycie.

### Stacja 5. Zapis bez indeksów i kontrola metadanych

Zachowano dwie listy z tej samej już zadanej taśmy ABCABCABCABC. Lista L1 to A,C,B,A,C,B; lista L2 to B,B,B,B. Do opisu L1 dołączono oznaczenie (0,2); do L2 zgubiono oznaczenie początku i kroku. W zadaniu wiemy, że dla L2 rozważane są tylko s=0,1,2 i k=2 albo 3.

a. Odtwórz indeksy L1. Czy można z samej listy liter odczytać wszystkie oryginalne pozycje przed podaniem konwencji? Wyjaśnij przyczynę.

b. Sprawdź sześć kombinacji s i k dla L2, wypisz uzyskane listy i wskaż, która pasuje do zachowanych czterech B w granicach zadania. Użyj wyłącznie podanej taśmy i wylicz pozycje, nie rekonstruuj rzeczywistych sygnałów.

c. Wyobraź sobie, że pełna taśma nie została podana, a znasz wyłącznie L2 i odzyskane indeksy. Wymyśl inną taśmę, która na tych indeksach także daje B. Czy dodatkowy podpis samodzielnie odzyskuje nieodczytane litery? Uzasadnij na konkretnym kontrprzykładzie.

d. Utwórz czteroelementową notatkę do archiwum: identyfikator taśmy i zakres, s/k, indeksy z literami, informacja o tym, czego nie odczytano. Wskaż zakres wniosku: odczytana lista ma określony układ, ale nie jest wiarygodnym pełnym opisem wszystkich nieodczytanych pól. Nie przeliczaj go na żaden parametr człowieka.

## 🌍 Otwarte źródła pojęciowe i media

- [MIT OpenCourseWare, Lecture 16: Sampling](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/), EN, wykład A. V. Oppenheima i H. Edgertona o próbkowaniu i niejednoznaczności. Używamy jedynie ogólnej idei, nie kopiujemy eksperymentów ani sygnałów.
- [MIT OpenCourseWare, Lecture 21: Sampling](https://live.ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-21-sampling/), EN, wykład Dennisa Freemana, 2011; kontekst rozróżnienia zjawiska i dyskretnego odczytu.
- [MIT OpenCourseWare, Demonstration 1: Sampling](https://www.youtube.com/watch?v=zBJMh-m9b1E), 06.12.2011, EN, publiczne metadane deklarują CC BY-NC-SA; nie pobieramy ani nie odtwarzamy nagrań, licencji do przeróbek nie potwierdzono.
- [Universitat Politècnica de València, Sampling: Nyquist Sampling Frequency](https://www.youtube.com/watch?v=eNZv07rkdIU), 28.10.2013, EN, autor Andrés Camacho García, według opisu kontekst ograniczeń odtworzenia. Nie stosujemy żadnych częstotliwości ani kryteriów urządzeń do medycyny.
- [NPTEL-NOC IITM, Sampling & Nyquist Criterion](https://www.youtube.com/watch?v=5c9YHJyCQKY), 06.05.2019, EN, Indie; publiczny opis o pojęciu aliasingu. Nie kupujemy ani nie uzyskujemy certyfikatów.

Zweryfikowano publiczne opisy i daty metadanych; nie odtworzono filmów ani nie potwierdzono licencji do kopiowania innych materiałów. Brak trafnych potwierdzonych filmów PL/CZ/RU/ZH w tym przebiegu, nie wymyślamy adresów. Nie korzystamy z rzeczywistych wykresów, nagrań, programu aparatury lub muzyki; grafiki są autorskie. Źródła techniczne są kontekstem edukacyjnym, nie wskazówkami do diagnozy. Przed wykorzystaniem wymagana recenzja dydaktyczna.

## 🔄 Własna informacja zwrotna

Przeczytaj [klucz](26_1_praktyka_krok_odczytu_i_okres_klucz.md), wykonaj [12 pytań](26_1_praktyka_krok_odczytu_i_okres_samosprawdzenie.md). Opcjonalny [H5P](../h5p/26_1_praktyka_krok_odczytu_i_okres.h5p) przedstawia cztery fazy z tekstową alternatywą. Nie został zaimportowany do Moodle, ćwiczenie nie wpływa na oceny.
