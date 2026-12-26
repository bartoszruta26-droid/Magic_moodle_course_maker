# 3.6 | 🔎 Próbka, okres i pozorny rytm: papierowe laboratorium obserwacji sygnału

**Ćwiczenie formujące, bez oceniania.** Powiązanie z [tematem 3.6](../3_6_osluchiwanie_pluc.md). Wszystkie szeregi liczb, wykresy i historie są wymyślonymi modelami matematycznymi. Nie przedstawiają zapisów oddechu, nagrań pacjentów ani parametrów aparatury. Nie jest to instrukcja badania, doboru częstotliwości urządzenia, rozpoznawania dźwięków chorobowych czy interpretacji klinicznej. Pracujemy na kartce, bez odtwarzania dźwięku. Nie potrzebujesz żadnych danych osobowych.

## Cel i organizacja

Po ćwiczeniu potrafisz rozpoznać, kiedy obserwowane powtarzanie się symboli wynika z właściwości zapisanych próbek, a kiedy wolno mówić o właściwości konkretnego matematycznego modelu źródła. Rozróżniasz okres w oryginalnym szeregu od odstępu między pobranymi elementami oraz od okresu w nowym szeregu. Zapisujesz metadane przekształcenia, rozpoznajesz niejednoznaczność i nie przypisujesz jej przyczyny na podstawie samego wykresu. 

Potrzebujesz czterech kolorów lub czterech rodzajów kreskowania, linijki, papieru w kratkę. Kolor jest opcjonalny; przy każdym wyborze zapisuj literę. Pracuj bez zegarka i bez mierzenia czegokolwiek na człowieku. Najpierw przeczytaj przykład, następnie rozwiąż cztery stacje. Osobny [klucz](3_6_praktyka_probka_i_okres_klucz.md) otwórz po własnym rozwiązaniu. [Samosprawdzenie](3_6_praktyka_probka_i_okres_samosprawdzenie.gift) stanowi odrębny zestaw, nie bank egzaminacyjny. 

## Teoria potrzebna do wykonania zadań

Wyobraź sobie bardzo długą taśmę z zaznaczonymi pozycjami całkowitymi. W każdym miejscu znajduje się liczba. Właściwością naszej taśmy jest powtarzalność: jeżeli przesunięcie o pewną liczbę miejsc zachowuje wszystkie wartości, to jest ono okresem. Najmniejszy dodatni taki odstęp nazywamy okresem podstawowym. Dwie kolejne równe liczby nie dowodzą okresowości; potrzebne jest założenie o całej taśmie albo wykazanie zgodności w dostępnym fragmencie, z jawnym zastrzeżeniem, że poza nim zachowanie pozostaje nieznane.

**Pobranie próbki** w tej grze oznacza odsłonięcie jednej kratki. Możemy pobrać kratki po kolei albo co kilka pozycji. Odstęp pobierania nie jest okresem źródła. Jeżeli wybieramy co trzecią kratkę, kolejne wyniki dzieli jedna pozycja w *nowej* tabeli, a trzy pozycje w *starej*. Zamiana tych osi bez opisu zmienia znaczenie wyliczonego okresu. To prosta ilustracja idei dyskretyzacji. W fizyce sygnałów pojęcie próbkowania ma szerszy sens; tutaj nie wyciągamy z modelu zaleceń technicznych dla rzeczywistej aparatury.

Zjawisko aliasingu oznacza, że różne przebiegi mogą mieć identyczne reprezentacje po wybraniu tych samych punktów. Nie wynika z tego, że jedna konkretna reprezentacja zawsze odpowiada dwóm źródłom; może być wiele dopuszczalnych. Również znajomość dwóch możliwych taśm nie jest dowodem, że lista możliwości jest zamknięta. Rozpoznanie ograniczenia jest inną kompetencją niż odzyskanie brakujących danych. Nie dopisujemy wartości pomiędzy próbkami jako faktów.

Warto rozróżnić trzy typy osi. Numer pozycji oryginału jest identyfikatorem kratki. Numer próbki jest identyfikatorem pozycji w nowym zestawieniu. Jednostka osi czasu istnieje dopiero po określeniu mapowania pozycji na czas. W zadaniach nie ma rzeczywistych sekund, herców ani jednostek medycznych. Porównania odnosimy do umownych miejsc taśmy. 

Warto także rozdzielić wysokość wartości od powtarzania. Szereg o wartościach 0, 3, 0, 3 ma taki sam okres jak szereg 0, 9, 0, 9, ale inne wartości. W innym szeregu 9 może pojawić się tylko raz, więc wysoka wartość nie uzasadnia wniosku o częstości powtórzeń. Nie przeliczamy liczby pojedynczych dodatnich wartości na liczbę cykli. W tabeli ze znanym okresem dopiero zgodność pełnego wzorca przesunięcia potwierdza okres.

| Pojęcie | Pytanie do kartki | Granica wniosku |
|---|---|---|
| Oryginał | Jaki wzorzec zdefiniowano? | Nie zakładaj nieskończonego powtarzania, gdy opis podaje tylko fragment |
| Próbki | Które pozycje rzeczywiście odsłonięto? | Brak próbki nie oznacza zera |
| Reprezentacja | W jakiej kolejności zapisano próbki? | Linia łącząca punkty to dodatkowe założenie |
| Okres | Ile miejsc przesuwa cały wzorzec na tej osi? | Nie mieszaj pozycji taśmy z numerem próbki |
| Model źródła | Które hipotetyczne taśmy są zgodne? | Zgodność nie jest identyfikacją jednego źródła |

![Cztery etapy: dwa odrębne wzory, wybór wspólnych kratek, nierozróżnialny wynik oraz drugi zbiór kratek, który rozdziela wzory](3_6_praktyka_probka_i_okres.svg)

```mermaid
flowchart LR
 A["Dwie hipotetyczne taśmy"] --> B["Wybór pozycji"]
 B --> C["Jedna tabela próbek"]
 C --> D["Porównanie możliwych opisów"]
 D --> E["Granica wniosku i brak informacji"]
```
Alternatywa tekstowa: dwie różne hipotetyczne taśmy podlegają temu samemu wyborowi pozycji. Wynik może być identyczny. Zapisujemy zakres obserwacji, a nie odgadniętą przyczynę.

## Rozwiązany przykład

Mamy taśmy R i S, z definicji powtarzające czteroelementowe motywy. R: [2, 0, 5, 0]. S: [2, 7, 5, 7]. Odsłonięto tylko miejsca 0, 2, 4, 6, 8, 10. Dla każdej taśmy zapis zawiera [2, 5, 2, 5, 2, 5]. W oryginałach nie ma okresu 2, gdyż pozycje 0 i 2 różnią się. Okres podstawowy wynosi 4. W tabeli próbek najmniejszy dodatni odstęp powtórzeń wynosi 2 numery w nowej osi; odpowiada 4 pozycjom taśmy. Samo odczytanie próbek nie pozwala określić wartości nieparzystych; R i S są zgodne z tym samym wynikiem.

Ktoś zapisał na marginesie: „wzorzec to wyłącznie 2 i 5, wszystkie pozostałe wartości są zerami”. Pierwsza część dotyczy tabeli, druga jest nieuprawniona. Poprawiona notatka brzmi: „Na sześciu odsłoniętych pozycjach parzystych otrzymano naprzemiennie 2 i 5. Pozycje nieparzyste nie były odsłonięte. Z wyniku nie można wybrać między modelami R i S”. Gdy pojawia się druga karta obejmująca pozycje 1 i 3, można rozróżnić te dwa zdefiniowane modele. Nie oznacza to identyfikacji jakiegokolwiek rzeczywistego źródła.

## Stacja A — dwa źródła, jeden zapis

Zdefiniowane są trzy modele powtarzające motywy długości sześć.

| Pozycja w motywie | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| A | 1 | 4 | 2 | 4 | 3 | 4 |
| B | 1 | 9 | 2 | 9 | 3 | 9 |
| C | 1 | 4 | 8 | 4 | 3 | 4 |

1. Rozpisz każdy model do pozycji 17. Oznacz pionową kreską granicę motywu oraz podpisz rzeczywiste numery. Nie licz granicy jako dodatkowej wartości.
2. Odsłoń w swoim modelu pozycje 0, 2, 4, 6, 8, 10. Zapisz tabelę z osobnym numerem próbki 0–5, numerem taśmy i wartością. Porównaj wszystkie trzy szeregi i zaznacz dokładnie miejsce pierwszej rozbieżności.
3. Dla A i B wyznacz okres w nowej osi oraz odpowiadający mu odstęp oryginału. Wyjaśnij, dlaczego samo pojawienie się trójki nie jest oznaką okresu trzy na oryginalnej osi.
4. Zbuduj czwarty model D zgodny z próbkami A, ale różny również od B. Użyj innych wartości na co najmniej dwóch nieparzystych pozycjach. Czy liczba dopuszczalnych modeli ogranicza się do czterech?
5. Karta E zawiera wyłącznie jeden wybrany element z pozycji 1, równy 4. Zapisz, które z A–C nadal pasują do obu kart. Zaznacz różnicę między „odrzucony spośród trzech” i „dowiedziony jedyny”.
6. Przygotuj trzyzdaniową notatkę dla osoby, która widzi tylko kartę pierwszą i nie zna wartości z pozycji nieparzystych. Użyj słów „obserwacja” i „hipoteza”, nie używaj słowa „potwierdza” bez zakresu.

## Stacja B — odstęp i faza wyboru

Taśma T ma okres podstawowy 8, wzorzec [0, 1, 2, 3, 4, 5, 6, 7]. Pobranie karty oznacza wybór pozycji startowej oraz stałego odstępu.

| Karta | Początek | Odstęp | Liczba próbek |
|---|---:|---:|---:|
| P | 0 | 2 | 8 |
| Q | 1 | 2 | 8 |
| R | 0 | 3 | 8 |
| S | 0 | 4 | 8 |

1. Zapisz osiem pozycji i osiem wartości każdej karty. Nie obcinaj numerów oryginału do 0–7: to wartości motywu wyznaczamy z reszty, nie identyfikatory pozycji.
2. Wskaż najmniejszy dodatni okres każdej nowej sekwencji przy kontynuowaniu tej samej reguły. Oblicz odpowiadający odstęp oryginału. Pamiętaj, że odstęp będący wielokrotnością okresu może zachowywać wszystkie wartości, ale nie musi być najmniejszym.
3. Porównaj zakres wartości P i Q; czy równa długość okresu w nowej osi oznacza zgodność próbek? Wyjaśnij, jak rozpoznasz zmianę początku bez zmiany odstępu.
4. R obejmuje wszystkie osiem wartości, ale w innej kolejności niż T. Ułóż dwie kolumny „kolejność odczytu” i „kolejność w motywie”. Dlaczego sortowanie wyników według wartości usuwa informację o kolejności?
5. S ma dwie wartości. Znajdź podzbiór pozycji P dający ten sam zapis co S. Zaznacz na kartce, czy są to nowe niezależne informacje, czy ponowny wybór już odsłoniętych punktów.
6. Zredaguj krótkie porównanie czterech kart bez słowa „lepsza”. Opisz konkretnie: pokrycie wartości motywu, kolejność i relację osi. Wymień jedno pytanie, na które nie można odpowiedzieć na podstawie samej liczby próbek.

## Stacja C — brak, łączenie i interpolacja

Pracownia kartonowa podała tabelę M. Nie zdefiniowano żadnego pełnego modelu powtarzalności.

| Pozycja | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---|---:|---|---:|---|---:|---|---:|
| Odsłonięte | 0 | ? | 4 | ? | 0 | ? | 4 | ? | 0 |

1. Przepisz tabelę do dziewięciu pól. Oznacz niewiadome symbolem ?, a znane zera cyfrą. Wyjaśnij, dlaczego pięć znanych wartości nie jest dziewięcioma pomiarami.
2. Narysuj interpretację L, w której odcinki proste łączą znane punkty. Podaj cztery wartości pośrednie. Narysuj interpretację K, w której na każdym odcinku utrzymuje się poprzednia wartość aż do następnego punktu. Podaj wartości pośrednie K.
3. Zaproponuj trzecią możliwą tabelę U z wartością 10 na pozycji 1 i pozostałymi niewiadomymi wypełnionymi dowolnie. Sprawdź wszystkie pięć znanych punktów. Czy wyższa wartość modelu U przy znanych danych daje sprzeczność?
4. Policz średnią pięciu znanych wartości oraz średnią wszystkich dziewięciu wartości dla L, K i własnego U. Nie traktuj różnicy jako błędu pomiaru: wskaż, od czego pochodzą dodatkowe liczby.
5. Ktoś połączył dwa katalogi zawierające ten sam identyfikator karty M. Jedna kopia ma pięć punktów, druga dziewięć po interpolacji L. Jak opisać liczbę zdarzeń źródłowych, znanych pól i pól modelowych? Zaproponuj zwięzłe metadane.
6. Zapisz notatkę o „powtarzalności co cztery pozycje”. Jakiej informacji brakuje, aby rozstrzygnąć powtarzalność pełnego pierwowzoru? Rozróżnij zgodność z założeniem podczas sprawdzania dostępnych punktów od dowodu na wszystkie miejsca.

## Stacja D — spór o podpis i odbiór danych

Na wystawie papierowych modeli tablica przedstawia sześć punktów. Pierwsza kolumna jest numerem próbki; druga, numerem oryginału.

| Numer próbki | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Numer oryginału | 2 | 5 | 8 | 11 | 14 | 17 |
| Wartość | 6 | 1 | 6 | 1 | 6 | 1 |

1. Opracuj dwa poprawne podpisy, jeden dla osi numerów próbek, drugi dla osi pozycji oryginału. Podaj odstęp zachowania obserwowanego naprzemiennego wzoru na obu osiach.
2. Wymyśl model o okresie 6 zgodny ze wszystkimi punktami. Następnie model o okresie 12 zgodny z nimi, lecz różniący się na nieodsłoniętych pozycjach. Nie przypisuj modelom cech rzeczywistych obiektów.
3. Dołączono drugą kartę z trzema pozycjami 2, 8, 14 i wartościami 6, 6, 6. Czy to trzy dodatkowe różne pozycje? Czy ten zapis rozróżnia modele z poprzedniego zadania?
4. Tablica otrzymała podpis: „Zidentyfikowano jedyne możliwe źródło o okresie 2”. Popraw go tak, aby jasno oddzielić zakres danych, oś oraz hipotezy. Nie ograniczaj się do słowa „niepewność”: nazwij, co jest nieznane.
5. Ułóż jedno pytanie informacyjne do autora tablicy, które nie wymaga pomiaru: np. o definicję osi, regułę wyboru lub istnienie niewidocznego kontekstu. Wyjaśnij, jak odpowiedź zmieni opis tablicy.
6. Zredaguj krótką wersję dostępną dla osoby niewidzącej diagramu. Podaj kolejność punktów i znaczenie symbolu, wskaż dwa zgodne modele, a na końcu granicę wniosku. Zadbaj, by sam kolor nie był nośnikiem informacji.

## 🎬 Interaktywna mapa i literatura

[Pakiet H5P](../h5p/3_6_praktyka_probka_i_okres.h5p) przedstawia cztery kroki wyboru i porównania abstrakcyjnych taśm; hotspoty, cztery nawigowane plansze, oryginalna czteroklatkowa animacja oraz trzy pytania z feedbackiem. Alternatywa tekstowa dostępna w pakiecie oraz powyżej. Pakiet jest szkicem GitHub, statyczna walidacja nie oznacza potwierdzonego renderu Moodle.

* MIT, Signals and Systems, [Lecture 16: Sampling](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/), 2011, angielski, USA. Wykład i demonstracja o reprezentacji oraz aliasingu.
* MIT, [Lecture 17: Interpolation](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-17-interpolation/), 2011, angielski, USA. Materiał do porównania modeli rekonstrukcji.
* MIT, [Demonstration 2: Sampling, Aliasing, and Frequency Response](https://ocw.mit.edu/courses/res-6-008-digital-signal-processing-spring-2011/resources/demonstration-2-sampling-aliasing-and-frequency-response-part-2/), 2011, angielski, USA. Publiczny materiał akademicki.
* NPTEL, [Sampling & Nyquist Criterion, Part 1](https://www.youtube.com/watch?v=5c9YHJyCQKY), 2019, angielski, Indie, publiczny wykład o próbkowaniu i aliasingu. Nie jest instrukcją aparatury medycznej.
* Universitat Politècnica de València, [Muestreo y Reconstrucción de Señales](https://personales.upv.es/asala/videos/myzoh.html), hiszpański, Hiszpania, data niepotwierdzona; opis akademickiego wideo o modelach rekonstrukcji.
* OpenStax, [College Physics 2e, 17.2](https://openstax.org/books/college-physics-2e/pages/17-2-speed-of-sound-frequency-and-wavelength), 2022, angielski. Podstawowe rozróżnienie wielkości fizycznych.

Sprawdzono publiczne metadane i opisy materiałów, nie odtwarzano filmów. Linki prowadzą do wydawców; nie skopiowano nagrań, ilustracji ani dźwięków. Licencje poszczególnych zasobów należy sprawdzić przed ponownym użyciem. W tej lekcji własna grafika i animacja nie wykorzystują materiałów źródłowych.

Po stacjach zapisz, które twierdzenie umiałeś obronić bez tabeli pełnej i co zmieniło się po odsłonięciu dodatkowej informacji. Nie przenoś wyliczeń modelu na badania kliniczne.
