# 4.9. Praktyka samodzielna: licznik, pole i lokalny rozkład żetonów

**Moduł 4 – diagnostyka czynnościowa układu oddechowego, temat 4.9 – ocena siły mięśni oddechowych.** Program zawiera dwa różne pojęcia: siłę i ciśnienie. W tym niezależnym, nieocenianym materiale ćwiczymy wyłącznie powiązany problem matematyczny: iloraz liczby elementów i wielkości obszaru, odróżnienie opisu lokalnego od wspólnego oraz właściwych wag. Nie wykonujemy żadnej czynności klinicznej.

⚠️ **Granice:** wszystkie żetony to wymyślone znaki na kartce, bez masy, siły, ciśnienia, materiału fizycznego ani oddziaływania na cokolwiek. Plansze nie przedstawiają ciała człowieka, sprzętu, układu oddechowego, pomiaru, próbki ani modelu narządu. Nie używamy obciążników, nie prowadzimy ćwiczeń oddechowych, pomiarów, doświadczeń, diagnostyki lub oceny ryzyka. Żadne zadanie nie daje prawa do interpretowania rzeczywistej wartości, wyznaczania progów lub planowania postępowania. Dozwolone jednostki są wyłącznie umowne: symbol oraz kratka planszy. Czas przewidywany: 75–90 minut, z dowolnymi przerwami; bez oceny i presji czasu.

## 1. Fundament matematyczny 📚

W opisie zjawisk przyrodniczych wielkość całkowita i wielkość odnosząca się do jednostki powierzchni nie są tym samym. W podręczniku [OpenStax University Physics, 14.1 Fluids, Density, and Pressure](https://openstax.org/books/university-physics-volume-1/pages/14-1-fluids-density-and-pressure) pokazano, że w sensie fizycznym ciśnienie jest związane z siłą normalną przypadającą na pole. To jedynie ogólne odniesienie terminologiczne do tematu 4.9. Nie stosujemy tego wzoru do ciała, aparatury lub realnych danych. Uczymy się na prostszej, neutralnej analogii: na kartce rozłożone są umowne żetony, a ich łączna liczba może być taka sama w dwóch planszach różniących się rozłożeniem. Można je policzyć i wyrazić iloraz liczby do liczby kratek bez przypisywania im jakichkolwiek właściwości fizycznych.

Drugie pojęcie to średnia ważona. [OpenStax Principles of Finance, 13.1 Measures of Center](https://openstax.org/books/principles-finance/pages/13-1-measures-of-center) przedstawia metodę obliczania średniej przy uwzględnianiu różnej wagi poszczególnych wartości. Tu wykorzystujemy ją tylko w matematyce planszy. Gdy regiony mają różną liczbę kratek, zwykła średnia dwóch ilorazów nie musi dawać tego samego wyniku co iloraz łącznej liczby żetonów i łącznej liczby kratek. Zwykła średnia odpowiada równemu traktowaniu regionów, średnia z wagą pola odpowiada traktowaniu każdej kratki równorzędnie. Nie ma jednej uniwersalnej poprawnej średniej dla każdego pytania. Wybór miary zależy od tego, co ustalono jako przedmiot opisu.

🎯 Po materiale potrafisz:

- obliczyć liczbę żetonów i iloraz żetonów na umowną kratkę;
- odróżnić lokalny iloraz w regionie od ilorazu dla całej planszy;
- wykazać, że identyczna liczba całkowita i identyczne pole nie gwarantują identycznego rozłożenia;
- stosować średnią ważoną polem z właściwym mianownikiem;
- rozróżnić nieobjęty obszar i obszar objęty, ale pozbawiony żetonów;
- wyjaśnić skutki łączenia regionów: zsumowanie liczników i pól nie zachowuje szczegółów rozkładu.

### L, P, I i M — cztery pola

| Pole | Znaczenie | Jednostka modelu |
|---|---|---|
| L | liczba żetonów w regionie | symbol |
| P | pole regionu, liczba kratek | kratka |
| I | iloraz L/P | symbol na kratkę |
| M | opis wybranego obszaru i jego pokrycia | identyfikatory regionów i ich pola |

Żetony mogą występować w jednej kratce w liczbie większej niż jeden; zaznaczamy je jedynie liczbowymi etykietami na kartce. W ćwiczeniach regiony są rozłączne, wszystkie kratki mają to samo umowne pole. P = 0 nie oznacza pola z zerowym ilorazem, lecz brak obszaru pozwalającego na takie dzielenie. Przy P > 0 i L = 0 iloraz jest równy zero. Brak danych o L nie jest tym samym co L = 0. 

![L – dwanaście znaków, P – sześć kratek, I – lokalne ilorazy 4 i 1, M – dwa regiony o odmiennym polu.](../assets/4_9_praktyka_mapa_zroznicowania.svg)

*Rycina 1. Własny schemat dydaktyczny żetonów i kratek, nie model ciśnienia ani aparatury. W polu M rysunek pokazuje jeden z możliwych układów kratek o podanych sumach regionalnych, nie potwierdzony układ pojedynczych kratek.*

```mermaid
flowchart LR
 L["🔢 L: żetony w regionie"] --> I["I = L/P: symbol na kratkę"]
 P["▦ P: kratki regionu"] --> I
 M["🗺️ M: granica obszaru"] --> L
 M --> P
 I --> A["Ilorazy lokalne"]
 L --> G["Sprawdź sumę liczników"]
 P --> G
 G --> W["Iloraz dla połączonego obszaru"]
 A --> R["📝 Nazwij różnicę w opisie"]
 W --> R
```

**Tekstowa alternatywa:** Wybieramy granicę regionu, liczymy żetony i kratki, wyznaczamy ich iloraz. Dla połączenia osobnych regionów sumujemy liczniki i pola. Lokalnych ilorazów nie sumuje się bez właściwych wag. Zachowujemy opis lokalny, ponieważ łączna wartość nie ujawnia szczegółów rozłożenia.

## 2. Rozwiązany przykład

Dwanaście fikcyjnych żetonów przyporządkowano do dwóch regionów na kartce. Region A ma dwie kratki, region B cztery. W wariancie V1 osiem żetonów wpisano do A, cztery do B. W wariancie V2 po cztery wewnętrzne oznaczenia rozdzielono inaczej, tak że A ma cztery, a B osiem. Nie ma tu żadnego rzeczywistego nacisku ani obciążenia.

| Wariant | L A | P A | I A | L B | P B | I B |
|---|---:|---:|---:|---:|---:|---:|
| V1 | 8 | 2 | 4 | 4 | 4 | 1 |
| V2 | 4 | 2 | 2 | 8 | 4 | 2 |

W V1 łącznie mamy 12 żetonów i 6 kratek. Iloraz wspólny wynosi 12/6 = 2. Średnia dwóch lokalnych ilorazów przy jednakowej wadze regionów wynosi (4+1)/2 = 2,5. Średnia ważona polami: (2×4 + 4×1)/(2+4) = 12/6 = 2. Wagi 2 i 4 są liczbami kratek, a nie oceną wartości regionu. W V2 suma żetonów nadal wynosi 12, pole 6 i iloraz wspólny 2. Tu oba lokalne ilorazy wynoszą 2. Zatem V1 i V2 dają identyczny opis na poziomie całej kartki, ale różnią się lokalnym rozkładem.

Nie znamy wartości w poszczególnych kratkach. Na przykład V1 w A może oznaczać cztery żetony w każdej z dwóch kratek albo osiem w pierwszej i zero w drugiej. Obydwie konfiguracje dają I A = 4, mimo odmiennego układu. Lokalny iloraz regionu jest uśrednieniem w granicy tego regionu, nie stwierdzeniem, że każda jego kratka ma tyle samo żetonów. W V2 identyczne dwa ilorazy regionów nie dowodzą też identycznego układu wszystkich sześciu kratek. Tego poziomu szczegółowości nie ma w tabeli.

Teraz dopiszmy pusty region C o czterech kratkach. Jeśli jest znany i potwierdzono L C=0, wtedy opis całej nowej granicy obejmuje 12 żetonów i 10 kratek, a iloraz wynosi 1,2. Żadna wcześniejsza kratka A i B nie zmieniła zawartości; zmiana ilorazu jest skutkiem zmiany granicy. Jeśli natomiast C jest obszarem, którego liczby żetonów wcale nie ustalono, nie wolno podać 1,2 jako ilorazu całej planszy. Dla A+B znamy 12/6, a dla A+B+C nie mamy pełnego licznika. Rozróżnienie zakresu i znanej pustki chroni opis przed nadinterpretacją.

## 3. Pięć niezależnych stacji praktycznych ✍️

Wszystkie stacje są fikcyjnymi rachunkami na znakach. Wykonaj je w dowolnej kolejności po przykładzie rozwiązanym. Nie zbieramy i nie analizujemy rzeczywistych danych; nie odnosimy wyników do norm.

### Stacja A. Dwa różne pola i wagi

Fikcyjna kartka X zawiera trzy osobne regiony:

| Region | L | P |
|---|---:|---:|
| A1 | 6 | 2 |
| A2 | 6 | 6 |
| A3 | 8 | 4 |

1. Oblicz trzy lokalne I i ustal zakres ich wartości.
2. Oblicz łączną liczbę, łączne pole i iloraz dla całej kartki. Porównaj ze zwykłą średnią trzech I.
3. Zapisz sposób odtworzenia ilorazu całkowitego przez wagę pola. Wskaż, dlaczego proste zsumowanie lokalnych ilorazów nie daje łącznej liczby żetonów.
4. Zbuduj wariant o tych samych trzech polach i całkowitej liczbie żetonów, lecz wszystkich trzech ilorazach bliższych sobie niż w oryginale. Uzasadnij wybór dowolnego poprawnego wariantu.
5. Opracuj informację porównawczą: co w obu wariantach jest takie samo, a co zależy od rozmieszczenia? Nie wypowiadaj się o rzeczywistym obciążeniu ani ciśnieniu.

### Stacja B. Granularność regionu

Fikcyjna kartka Y ma dwa regiony po cztery kratki. W Y1 zapisano liczbę żetonów w każdej kratce:

| Region | Cztery kratki |
|---|---|
| B1 | 2, 2, 2, 2 |
| B2 | 8, 0, 0, 0 |

W Y2 obydwa regiony przedstawiono wyłącznie etykietą „8 żetonów w 4 kratkach”.

1. Oblicz ilorazy lokalne i wspólny dla Y1 oraz Y2.
2. Wskaż, czy możemy z Y2 wywnioskować, jak rozłożono żetony w regionie B2. Podaj dwa dalsze układy czterech wartości nieujemnych, które mają ten sam licznik.
3. Oblicz najwyższą i najniższą liczbę żetonów w kratce B1 i B2 w Y1. Czy da się je wyliczyć z samej etykiety Y2 bez dodatkowych założeń?
4. Znajdź dla jednego regionu dwa różne rozkłady, które mają identyczne sumy, maksima i minima, ale odmienne rozmieszczenie. Uzasadnij, czego nie mówi nawet znajomość tych trzech miar.
5. Napisz precyzyjny opis kopii Y2: jakie informacje zachowano, jakie utracono, a czy zachodzi udokumentowana zmiana pierwotnych znaków.

### Stacja C. Granica całego obszaru

Na kartce Z region C1 ma 10 żetonów w pięciu kratkach, C2 6 żetonów w trzech kratkach. Region C3 obejmuje cztery dodatkowe kratki. Fikcyjne warianty C3 to: W0 (wszystkie kratki puste), W1 (wpisano w sumie cztery żetony) i W? (brak danych o liczbie żetonów).

1. Oblicz iloraz wspólny C1+C2.
2. Oblicz ilorazy łącznego obszaru w W0 i W1; dla W? wskaż, co jest znane, czego brakuje.
3. W W0 zmianie ulega mianownik, choć licznik A+B pozostaje taki sam. Czy spadek ilorazu dowodzi usunięcia żetonów z obszaru C1+C2?
4. W W1 zwiększa się licznik po włączeniu nowego zakresu, a nie w trakcie obserwacji starego obszaru. Opisz różnicę pomiędzy dodatkową częścią a zmianą liczebności w granicach starej części.
5. Zapisz neutralne raporty wszystkich wariantów. Dla W? nie wpisuj zera ani nie zakładaj, że cztery kratki są puste.

### Stacja D. Tabela lokalnych opisów

Na abstrakcyjnej planszy zapisano jedynie trzy pola i ich ilorazy: D1: P=2, I=3; D2: P=5, I=2; D3: P=3, I=4. Każdy z trzech ilorazów w tym zadaniu jest dokładny, a nie przybliżony. Nie znamy rozmieszczenia wewnątrz regionów.

1. Odtwórz licznik L dla każdego regionu z podanych danych. Oblicz obie sumy oraz wspólny iloraz.
2. Porównaj z prostą średnią trzech I i wyjaśnij różnicę.
3. Nowa tabela D′ podaje takie same trzy ilorazy, ale pola 3, 5, 2 odpowiednio. Przelicz L i wspólny iloraz. Czy równe I w każdej odpowiadającej parze regionów gwarantują równą całkowitą liczbę?
4. Jeśli I dla D2 podano jako przybliżenie bez ustalonej reguły i informacji o dokładności, wskaż, dlaczego nie wolno odtwarzać jego dokładnego L jedynie przez mnożenie.
5. Opracuj zdanie, które będzie czytelne dla osoby widzącej tylko tabelę: wymień rodzaj wielkości, zakres i założenie o dokładności.

### Stacja E. Połączenie regionów a zachowanie rozkładu

Pięć rozłącznych regionów kartki ma następujące dane umowne:

| Region | P | L |
|---|---:|---:|
| E1 | 2 | 8 |
| E2 | 2 | 0 |
| E3 | 3 | 6 |
| E4 | 3 | 6 |
| E5 | 2 | 4 |

1. Policz ilorazy wszystkich regionów i wspólny iloraz kartki.
2. Połącz E1+E2 w jeden region F; E3+E4 w G; pozostaw E5 odrębnie jako H. Oblicz nowe trzy ilorazy i wspólny iloraz.
3. Wskaż, czy połączenie zachowało maksymalny i minimalny iloraz pierwotnego podziału.
4. Zaproponuj dwa różne rozkłady liczb w E1 i E2, które byłyby zgodne z nowym F, ale zmieniałyby lokalne ilorazy pierwotnej pary. Nie próbujemy odtwarzać rzeczywistej historii; to konstruowanie matematycznych kontrprzykładów.
5. Zredaguj porównawcze podsumowanie przed/po połączeniu. Nie mów, że żetony zostały wyrównane, jeśli po prostu zmieniono granice tabeli. Czy wartość F pozwala rozpoznać maksimum pojedynczej kratki? Uzasadnij.

## 4. Materiały multimedialne i H5P

[H5P: mapa lokalnych ilorazów](../h5p/4_9_praktyka_mapa_zroznicowania.h5p) obejmuje cztery punkty informacyjne, cztery etapy ilustracji, jednorazową animację czterosekundową i trzy pytania z feedback. Tekst i statyczna mapa są pełną alternatywą, również dla odbiorcy niekorzystającego z animacji. Pakiet pozostaje szkicem w repozytorium i wymaga sprawdzenia bibliotek, klawiatury, renderowania oraz importu Moodle. Nie jest elementem ocenianym.

Materiały poniżej dotyczą wyłącznie matematyki średniej ważonej. Publiczne tytuły i opisy zweryfikowano 26.12.2026, nie odtwarzano wideo ani nie potwierdzono licencji na reprodukcję; nie kopiujemy grafiki, muzyki ani dźwięku.

- [Statistics – Find the weighted mean](https://www.youtube.com/watch?v=Yl1aOD3CZbM), MySecretMathTutor, 20.10.2012, opis EN — mnożenie wartości przez wagi i dzielenie przez ich sumę.
- [Promedio Ponderado (calificaciones)](https://www.youtube.com/watch?v=3ZOM-ylqeTU), El arte de las Matemáticas (Profesor Julio Tapia), 16.08.2018, ES — obliczenie średniej ważonej w kontekście edukacyjnym.
- [Statistics:: Weighted Mean](https://www.youtube.com/watch?v=3g7tWcSzoMg), Nitin Goel, 14.04.2020, opis EN, kanał edukacji matematyki biznesowej, Indie — opis procedury matematycznej, nie instrukcja pomiarowa.

🔎 [Klucz do ćwiczeń](4_9_praktyka_licznik_pole_rozklad_klucz.md) i [samotest 12 pytań](4_9_praktyka_licznik_pole_rozklad_samotest.md). Najpierw wykonaj stacje samodzielnie. Nie zapisuj ocen ani danych osobowych.
