# 48.1. Zadanie oceniane: bilans symbolicznych żetonów odbicia, przejścia i zatrzymania

**Kurs czteroletni naturopaty, semestr IV, moduł 48.1:** fizykoterapia — światłolecznictwo, magnetoterapia i sonoterapia. Zgodnie z programem jest to materiał uzupełniający do odrębnej recenzji. Niniejsze zadanie dotyczy wyłącznie czytania prostych modeli pojęciowych i arytmetycznego bilansu fikcyjnych żetonów na kartce, bez urządzeń, źródeł promieniowania lub dźwięku, bez parametrów fizycznych, osób, tkanek, zabiegów, rozpoznawania, leczenia bądź oceny skuteczności. Żetony nie są jednostkami energii, dawką, częstotliwością, natężeniem ani wskazaniem do zastosowania metody. Nie można stosować tych liczb do rzeczywistych materiałów lub procedur.

## 🎯 Oczekiwane efekty uczenia się

Po rozwiązaniu zadania uczestnik potrafi odróżnić kategorię wyniku od łącznej liczebności, wskazać właściwy mianownik udziału, rozliczyć żetony po kolejnych przejściach przez fikcyjne bramki oraz zachować niepewność, jeśli brak części informacji. Potrafi wyjaśnić, że podobny udział nie oznacza podobnej liczby bezwzględnej, a brak potwierdzenia nie może zostać wpisany do dowolnej kategorii. Jest to zadanie z zakresu ogólnej umiejętności interpretowania modeli, a nie potwierdzenie zdolności do wykonywania zabiegów.

W fizyce odbicie, transmisja i absorpcja należą do odrębnych pojęć związanych z oddziaływaniem fal z materią. Publiczny materiał edukacyjny NASA o zachowaniach fal rozróżnia między innymi odbicie, przejście oraz pochłanianie. Na potrzeby zadania przyjmujemy całkowicie abstrakcyjną grę: każda karta wejściowa rozdaje papierowe żetony do trzech rozłącznych kategorii. Używamy nazw wyłącznie jako analogii do rozdzielania pojęć. Nie zakładamy, że wszystkie rzeczywiste zjawiska są rozłączne w ten sposób, nie wykonujemy pomiarów i nie przypisujemy liczb rzeczywistym obiektom. W szczególności nie sugerujemy, że jedna z kategorii jest zawsze korzystna albo niekorzystna. Ocena realnych zjawisk wymagałaby niezależnych wiadomości i kompetencji, których to ćwiczenie nie zastępuje.

### Słownik modelu: W / O / P / Z

- **W** — liczba żetonów wejściowych, jedna sztuka to jeden znacznik planszy.
- **O** — żetony przypisane przez regułę gry do kategorii „odbicie”.
- **P** — żetony przypisane przez regułę gry do kategorii „przejście”.
- **Z** — żetony przypisane przez regułę gry do kategorii „zatrzymanie”.

Dla w pełni rozliczonej pojedynczej bramki, zgodnie z umową gry, W = O + P + Z. Bramka nie tworzy ani nie usuwa żetonów; kategorie się nie nakładają. Jeżeli część żetonów jest nierozpoznana w zapisie, dodajemy oznaczenie **N** jako „nierozliczone”. Wtedy W = O + P + Z + N w modelu, w którym wszystkie żetony nadal istnieją, lecz nie wszystkie mają potwierdzony przydział. N nie jest czwartym zjawiskiem fizycznym. To opis brakującej informacji o tym, gdzie znajdują się żetony.

Udział dla danej kategorii jednej bramki obliczamy dzieląc jej liczebność przez W tej bramki. Gdy porównujemy wyjście z całego cyklu z pierwotną liczbą, używamy jako mianownika pierwotnego W. Te dwie denominacje odpowiadają na różne pytania. Nie sprowadzamy różnicy do błędu arytmetycznego: jeśli prawidłowo nazwano mianownik i zachowano spójność, oba ilorazy mogą być poprawne.

[Mapa W/O/P/Z](mapa_bilansu.svg) przedstawia cztery pojęcia. [H5P](mapa_bilansu.h5p) to cztery punkty do odkrywania, cztery fazy, krótka jednokrotna animacja i trzy pytania próbne z informacją zwrotną. Alternatywa tekstowa: słownik i przykład poniżej. H5P nie jest elementem ocenianym, nie wymaga uruchomienia do rozwiązania zadania, nie był importowany do Moodle.

```mermaid
flowchart TD
  W["W: żetony wejściowe"] --> O["O: odbicie w grze"]
  W --> P["P: przejście w grze"]
  W --> Z["Z: zatrzymanie w grze"]
  P --> W2["W2: podstawa kolejnej bramki"]
  W2 --> O2["O2"]
  W2 --> P2["P2: końcowe przejście"]
  W2 --> Z2["Z2"]
```

Alternatywa: W dzieli się na trzy rozłączne części O/P/Z. Jedynie część P trafia do kolejnej bramki i staje się jej wejściem. Końcowy bilans uwzględnia części wyłączone na wcześniejszym etapie oraz wszystkie końcowe części, bez powtórnego liczenia wejścia drugiej bramki.

## 📝 Przykład rozwiązany (nieoceniany)

W planszy szkolnej A w pierwszym etapie uczestniczy 12 żetonów. Trafiają do O=3, P=6, Z=3. Każdy z liczników dotyczy kart, nie fizycznego zjawiska. W modelu zachowano 12=3+6+3. Przejście stanowi 6/12, czyli 50% pierwszego wejścia. Druga bramka otrzymuje właśnie 6 żetonów, rozdzielonych na O2=1, P2=4, Z2=1. Jej przejście wynosi 4/6, około 66,7%. Przejście końcowe względem pierwotnego wejścia to 4/12, około 33,3%. Obie wartości 66,7% i 33,3% opisują ten sam licznik, ale odnoszą go do odmiennych grup.

Bilans całego cyklu: pierwsze odbicie 3, zatrzymanie 3, drugie odbicie 1, zatrzymanie 1, końcowe przejście 4; suma 12. Nie dodajemy po raz drugi sześciu żetonów P, bo to te same znaczniki, które weszły do drugiej bramki. Jeżeli ktoś poda 18 jako wynik bilansu całkowitego, policzył wejście etapu drugiego ponownie.

## 📋 Pięć zadań ocenianych

Proponowany czas pracy 60–80 min, forma indywidualna lub pisemna odpowiedź dostępna bez grafiki. Przy każdym zadaniu pokaż rachunek, zapisz mianownik, nazwij odrębnie brak informacji i wyraźnie ogranicz wnioski do gry. Prowadzący ma oddzielny klucz. Maksymalnie 20 pkt, po 4 pkt za każde zadanie. Proponowane zaliczenie 16/20 wymaga wcześniejszego zatwierdzenia przez prowadzącego; nie jest to próg kliniczny ani obowiązująca decyzja o ocenianiu w Moodle.

### Zadanie 1. Równa kategoria — inna skala

| Karta | W | O | P | Z |
|---|---:|---:|---:|---:|
| A1 | 20 | 5 | 10 | 5 |
| A2 | 40 | 10 | 20 | 10 |
| A3 | 30 | 6 | 15 | 9 |
| A4 | 20 | 4 | 9 | 7 |

Dla każdej karty sprawdź bilans i oblicz trzy udziały procentowe. Ułóż porządek kart według liczby P, a następnie według udziału P; zachowaj remisy. Czy A1 i A2 mają takie same liczebności? Czy mają identyczne udziały? Porównaj A1 i A3, które również udzielają pewnej odpowiedzi na pytanie o P. Wskaż jedną parę kart, która ma jednakowy udział P, ale nie jednakowy udział Z.

Na końcu zapisz zdanie, które poprawi nadużycie „większy udział P dowodzi większej liczby P”. Użyj danych z tabeli, a jeśli nie znajdujesz bezpośrednio odwróconej kolejności, wyjaśnij warunek dotyczący mianownika lub zbuduj dodatkową kartę o liczbach całkowitych zgodnych z regułą. Nie wyciągaj wniosków o żadnym rzeczywistym materiale.

### Zadanie 2. Kolejne bramki i dwa mianowniki

Plansza B rozpoczyna się od 24 żetonów. Pierwsza bramka kieruje 6 do O1, 12 do P1 i 6 do Z1. Druga bramka otrzymuje tylko 12 żetonów P1 i dzieli je na O2=3, P2=6, Z2=3. Trzecia bramka otrzymuje tylko 6 żetonów P2 i dzieli je na O3=1, P3=4, Z3=1.

Policz udział przejścia na każdym etapie oraz udział P3 względem początkowych 24 znaczników. Sporządź końcowy bilans obejmujący O i Z na każdym etapie oraz P3. Następnie oblicz sumę samych O i sumę samych Z dla całego przebiegu, przy zachowaniu modelowej zasady rozłączności.

Jedna osoba chce przedstawić udział końcowy jako średnią trzech etapowych procentów. Wyjaśnij, dlaczego byłoby to inne pytanie. Pokaż poprawną zależność między trzema udziałami etapowymi a udziałem końcowym. Nie podawaj żadnych rzeczywistych wartości fizycznych, parametrów urządzeń lub reguł dobierania czegokolwiek dla osoby.

### Zadanie 3. Częściowo udokumentowane karty

| Karta | W | O potwierdzone | P potwierdzone | Z potwierdzone |
|---|---:|---:|---:|---:|
| C1 | 20 | 6 | 7 | 4 |
| C2 | 24 | 6 | 9 | 9 |
| C3 | 16 | 5 | nieznane | 3 |

Zgodnie z regułami każdy żeton nadal istnieje i trafia dokładnie do jednej kategorii. Dla C1 i C2 oblicz liczbę nieprzypisanych w zapisie N. Dla C1 ustal najmniejszą i największą możliwą rzeczywistą liczebność P, jeśli trzy nierozliczone żetony mogą należeć do dowolnej kategorii. Oblicz odpowiadające udziały. W C3 wartości O i Z są jedynie potwierdzonymi minimami, nie pełnymi liczebnościami kategorii; wyznacz możliwy zakres P. Wyjaśnij, dlaczego nie wolno automatycznie przypisać wszystkich nierozliczonych znaczników do P.

Zapisz jedno zdanie o tym, co dodatkowe potwierdzenie może zmienić w dokumentacji, nawet jeżeli żetony nie przemieściły się na planszy. Nie przedstawiaj zakresu jako konkretnej odczytanej liczby.

### Zadanie 4. Dwa zbiory o różnych rozmiarach

W planszy D zestaw D1 ma W=10, O=2, P=5, Z=3. Zestaw D2 ma W=30, O=6, P=9, Z=15. Żetony zbiorów są rozłączne i każda sztuka ma jednakową wagę w tym modelu. Połącz oba zbiory w jeden bilans, oblicz wszystkie trzy udziały i porównaj łączny udział P z prostą średnią udziałów P w dwóch zbiorach.

Określ, który wynik odpowiada udziałowi wszystkich żetonów P w połączonym zbiorze, a który średniemu udziałowi dwóch zestawów traktowanych jednakowo. Wyjaśnij, dlaczego nie należy przedstawiać ich jako tej samej miary. Wskaż sposób, w jaki można opisać porównanie bez sugerowania preferencji jednej z kategorii. 

### Zadanie 5. Karty z niezgodną sumą

W katalogu E są cztery karty. E1 podaje W=15, O=4, P=6, Z=5. E2 podaje W=15, O=4, P=8, Z=5. E3 podaje W=15, O=4, P=4, Z=5. E4 podaje W=15, O=5, P=5, Z=5. Nie ma informacji, że żetony zdublowano lub zniknęły. W modelu wyjścia powinny być rozłączne.

Sprawdź każdą sumę, wskaż karty zgodne, kartę z nadwyżką i kartę z niedoborem zapisów. Dla E2 zaproponuj dwa alternatywne wyjaśnienia niespójności, bez samodzielnej zmiany zapisanych liczb. Dla E3 wskaż minimalną liczbę żetonów bez potwierdzonego przypisania przy założeniu poprawności odczytanych danych. Jeśli ktoś usunie E2 i E3 z raportu, a potem poda „100% zgodnych kart”, opisz zmianę mianownika.

Napisz krótką notatkę do autorów papierowego katalogu, wskazując, które dane wymagają sprawdzenia. Rozróżnij sprostowanie zapisu od zmiany rzeczywistej reguły planszy. Podaj, czego nie wiemy oraz czego nie można wywnioskować o związkach z rzeczywistymi zjawiskami na podstawie tych kart.

## 📚 Źródła i multimedia

- NASA Science, [Wave Behaviors](https://science.nasa.gov/ems/03_behaviors/), EN, edukacyjne definicje zjawisk falowych. Wyłącznie kontekst, nie źródło liczb w zadaniu.
- OpenStax, [The Properties of Light, §2.1](https://openstax.org/books/microbiology/pages/2-1-the-properties-of-light), EN, pojęcia odbicia, przejścia i pochłaniania.
- Fizyka od Podstaw, [The phenomenon of reflection and dispersion of light](https://www.youtube.com/watch?v=gV_hvE0EfbA), film PL/tytuł dostępny w metadanych EN, 2019 według publicznej metadanej. Oglądanie opcjonalne, wyłącznie ogólna fizyka.
- [Reflection, Refraction, Absorption and Transmission of Waves — GCSE Physics](https://www.youtube.com/watch?v=Ja6mFCz2Vvc), film EN, 2019 według metadanej; autor nie potwierdzony w dostępnym opisie. Nie wykonujemy doświadczeń.
- University of Illinois, Project NEURON, [What are color and light?](https://neuron.illinois.edu/videos/video-what-are-color-and-light-light-video-part-1.html), film EN, data nie podana, publiczna strona z linkiem i napisami.
- TU Delft OpenCourseWare, [Refraction and Dispersion, 6.3.1](https://ocw.tudelft.nl/course-lectures/refraction-and-dispersion/), film EN; strona kursu deklaruje CC BY-NC-SA 4.0, tłumaczone napisy mogą być dostępne. Nie pobieramy ani nie osadzamy filmu.

Publiczne adresy i opisy sprawdzono 27.12.2026; nie potwierdzono odtwarzania i praw do ponownego rozpowszechniania konkretnych kopii. Żadnych nagrań nie kopiowano. Autorskie tabele, grafika i animacja odnoszą się wyłącznie do fikcyjnej gry. Materiał wymaga odrębnej recenzji dydaktycznej i nie stanowi uprawnienia zawodowego.
