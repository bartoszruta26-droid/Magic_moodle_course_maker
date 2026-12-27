# 7.7 🧩 Praktyka formująca: rozmiar i odpowiednik aerodynamiczny — odrębne pojęcia

**Powiązanie programowe:** [7.7 Choroby zawodowe i środowiskowe płuc](../7_7_choroby_zawodowe_i_srodowiskowe_pluc.md). Samodzielne, nieoceniane ćwiczenie podstaw pojęciowych rozumienia opisów cząstek. Odróżniamy geometryczny rozmiar od zastępczej wielkości określonej przez warunki równoważności. Nie opisujemy narażenia, nie oceniamy jego skutków i nie formułujemy zaleceń.

Wszystkie liczby odnoszą się do fikcyjnych symboli na papierowych kartach. Nie są średnicami rzeczywistych cząstek, gęstościami substancji, stężeniami, prędkościami opadania ani parametrami ekspozycji. Nie generujemy żadnego aerozolu, nie wykonujemy doświadczeń, nie korzystamy z aparatury i nie wyprowadzamy żadnych progów zdrowotnych, rozpoznania czy wskazówek postępowania. Uczymy się czytać regułę odpowiednika bez utożsamiania go z cechą oryginalnego obiektu.

## 1. Teoria: co oznacza odpowiednik?

W opisie aerozoli rzeczywisty obiekt może mieć nieregularny kształt, inny rozkład masy, a także inne właściwości aerodynamiczne niż idealna kula o tym samym rozmiarze. Aby umożliwić porównywanie takich obiektów na określonej osi, wprowadzono pojęcie średnicy równoważnej. Kryterium równoważności może mieć różny charakter. Średnica równoważna objętościowo odnosi się do objętości, zaś średnica aerodynamiczna odnosi się do określonego zachowania obiektu w środowisku przepływowym. Dokumenty NIOSH i EPA opisują tę ostatnią przez odniesienie do kuli o ustalonej gęstości, której końcowa prędkość opadania jest taka sama jak dla badanego obiektu. Nie każda cecha porównywanego obiektu jest identyczna z cechą kuli.

To różnica między nazwaniem wielkości zastępczej a zmierzeniem geometrycznego rozmiaru. Dwa obiekty o różnych rozmiarach, gęstościach i kształtach mogą odpowiadać tej samej wielkości aerodynamicznej. Z kolei dwa obiekty o zgodnej średnicy geometrycznej mogą mieć różne odpowiedniki aerodynamiczne, ponieważ inne cechy wpływają na zachowanie. Równoważność jest zawsze określona względem wybranego kryterium, nie całej charakterystyki materiału. Równa średnica aerodynamiczna nie dowodzi identyczności składu, masy lub kształtu i nie daje podstaw do klasyfikacji ryzyka.

W rzeczywistej fizyce powiązania między różnymi rodzajami średnic zależą od założeń modelu, np. rodzaju opisu kształtu i warunków ruchu. Nie przedstawiamy tutaj wzorów służących do wykonywania pomiarów albo wyliczania rzeczywistych ekspozycji. Posłużymy się wyłącznie uproszczoną, wymyśloną zależnością algebraiczną między bezwymiarowymi liczbami, aby pokazać, dlaczego odpowiednik może być jednakowy dla wielu obiektów. Nie wolno używać fikcyjnego wzoru do przeliczania rzeczywistych danych o cząstkach.

### 1.1 Model papierowy

Każda karta ma trzy dodatnie liczby: d, r oraz k. Dla wygody zapamiętania idei można traktować d jako symbol rozmiaru, r jako umowną wagę cechy gęstości i k jako umowną wagę cechy oporu. Wartości są wyłącznie liczbami w grze, bez wymiaru i jednostki fizycznej. Definiujemy odpowiednik E:

**E = d · √(r/k).**

To arbitralna definicja dydaktyczna inspirowana zależnością między cechami w opisie odpowiednika; nie jest ogólnym wzorem na rzeczywistą średnicę aerodynamiczną. Nie obejmuje złożonych zjawisk, poprawek związanych z rzeczywistym środowiskiem ani właściwej definicji średnicy geometrycznej dla niekulistych obiektów. W tych zadaniach d,r,k są jawnie podane, nie należy ich ustalać metodą fizyczną.

Dla k=1 i r=1 otrzymujemy E=d. Przy r=4 i k=1 otrzymujemy E=2d. Przy r=1 i k=4 otrzymujemy E=d/2. Dzięki temu łatwo zobaczyć, że E nie musi być równe d, a także że zmiana r lub k może odwrócić kolejność E dwóch kart względem kolejności ich d. Nie wymaga to myślenia o prawdziwych materiałach, wystarczy przestrzegać podanej funkcji.

Kwadrat E wynosi d²r/k. Jeżeli znamy E i d, możemy wyznaczyć r/k, ale nie zawsze r i k oddzielnie. Jeśli znamy E i r/k, możemy obliczyć d. To dwa różne pytania o identyfikowalność. Równość E dwóch kart nie wyznacza ich pełnych cech, podobnie jak równość jednego rodzaju średnicy nie oznacza tego samego obiektu.

| Pole | Znaczenie w grze | Warunek |
|---|---|---|
| d | kod rozmiaru | dodatnia liczba bezwymiarowa |
| r | kod cechy gęstości | dodatnia liczba bezwymiarowa |
| k | kod cechy oporu | dodatnia liczba bezwymiarowa |
| E | odpowiednik według jawnej funkcji | nie jest pełnym opisem karty |
| ? | nieznana wartość | nie podstawiamy domyślnego 0 lub 1 |

### 1.2 Porównanie różnych sposobów opisu

W rzeczywistej literaturze środowiskowej można trafić na opis rozmiaru geometrycznego, aerodynamicznego, optycznego czy objętościowego. Przed porównaniem liczby z innego źródła trzeba ustalić, jaka definicja została użyta. Nie zawsze istnieje prosty przelicznik; niektóre wielkości zależą od dodatkowych własności obiektu i warunków. W zadaniach porównujemy wyłącznie fikcyjne alternatywne reguły F i E. Nie używamy żadnej z nich jako przelicznika rzeczywistych pomiarów.

Powtarzalny błąd polega na porównywaniu samych liczb, gdy opisano je różnymi nazwami. W fikcyjnym modelu d=4, E=4 są liczbami równymi, ale każde pole oznacza inny aspekt karty. Nie wolno skasować nazwy kolumny. Inny błąd polega na przyjmowaniu k=1 za standardowy brakujący wpis. Wartość k=1 jest znanym założeniem; brak k to stan niewiedzy. Jeżeli k nie ustalono, nie wpisujemy jednego bez odpowiedniej przesłanki.

![Cztery fazy: zgodny d i różny E, różny d i zgodny E, wpływ r/k oraz zbiór możliwości przy brakującym r lub k.](7_7_praktyka_rozmiar_i_odpowiednik.svg)

```mermaid
flowchart TD
    A["🧩 Trzy pola karty: d, r, k"] --> B["Reguła E"]
    B --> C["Porównanie odpowiedników"]
    C --> D["Równość E nie jest równością kart"]
    A --> F["Brak pola"]
    F --> G["Zapis warunku albo nierozstrzygnięte"]
```

Alternatywa: najpierw ustalamy kompletność trzech pól i właściwą definicję. Porównujemy wynik E, lecz nie utożsamiamy jego równości z identycznością wszystkich cech. W razie braku danych zachowujemy zakres możliwości.

## 2. Rozwiązany przykład W

Karta W1: d=4, r=4, k=1. Karta W2: d=8, r=1, k=1. Karta W3: d=8, r=1, k=4.

W1: E=4·√4=8. W2: E=8·√1=8. W3: E=8·√(1/4)=4. W1 i W2 mają zgodny E, mimo że d i r są różne. W2 i W3 mają identyczne d i r, ale różne k, dlatego odpowiednik różni się dwukrotnie. Gdybyśmy sortowali karty tylko według d, W1 miałaby najniższą wartość, podczas gdy W3 miałaby tę samą wysoką wartość d co W2. Według E W1/W2 pozostają w tej samej klasie, W3 ma niższy wynik.

W dodatkowym eksporcie podano E=8 i d=4. Obliczamy r/k=(8/4)²=4. Mogą to być r=4,k=1, r=8,k=2 lub r=16,k=4. Nie istnieje jeden konieczny wybór z tej listy. Gdy dodatkowo podano k=2, r jest wyznaczone jako 8. Jeśli jednak nie znamy k, pozostawiamy odpowiedź w postaci stosunku. To przykład sytuacji, w której pewien aspekt informacji jest identyfikowalny, lecz pełny opis pozostaje nierozstrzygnięty. Wszystkie wnioski odnoszą się wyłącznie do funkcji umownej.

## 3. ✍️ Stacje samodzielne

Zapisz odpowiedzi przed otwarciem klucza. Możesz korzystać z kalkulatora do pierwiastków. Zadania wykonujemy wyłącznie na papierze albo w tabeli z fikcyjnymi liczbami. Nie wykonujemy żadnych doświadczeń fizycznych.

### A. Różne cechy i równe odpowiedniki

| Karta | d | r | k |
|---|---:|---:|---:|
| A1 | 3 | 1 | 1 |
| A2 | 3 | 4 | 1 |
| A3 | 6 | 1 | 1 |
| A4 | 6 | 1 | 4 |
| A5 | 4 | 9 | 4 |
| A6 | 8 | 1 | 4 |

1. Oblicz E dla każdej karty, zachowując pośredni stosunek r/k.
2. Ustal wszystkie klasy kart o identycznym E. Zapisz, które pola tych kart różnią się.
3. Porównaj A1 i A2: co pozostaje identyczne, a co się zmieniło? Wyjaśnij zmianę E bez przypisywania liczbom jednostek fizycznych.
4. Porównaj A2 i A6 według d oraz E. Czy ich kolejność jest taka sama? Podaj konkretną relację.
5. Zaproponuj kartę z d=2 o E=6, wybierając dodatnie r i k. Następnie zaproponuj drugi zestaw r,k dający ten sam odpowiednik.
6. Napisz notatkę, która odróżnia „dwie karty w jednej klasie E” od „dwie identyczne karty”. Podaj przykład z tabeli, a nie ogólną definicję.

### B. Zmiana cechy i skala odpowiednika

W1 z poprzedniego przykładu ma d=4,r=4,k=1. Cztery inne wersje W1 otrzymano przez zmianę wartości d, r lub k:

| Wersja | d | r | k |
|---|---:|---:|---:|
| B1 | 8 | 4 | 1 |
| B2 | 4 | 16 | 1 |
| B3 | 4 | 4 | 4 |
| B4 | 4 | 16 | 4 |
| B5 | 2 | 16 | 1 |

1. Oblicz E w każdej wersji i porównaj z bazową kartą W1.
2. Wskaż dwie różne zmiany cech, które dały dwukrotnie większe E. Nie nazywaj ich identycznymi zmianami fizycznymi.
3. Wykaż w B4, dlaczego równoczesna zmiana r i k może dawać ten sam odpowiednik. Podaj stosunek przed zmianą i po niej.
4. Porównaj B5 z W1: jak zmiana d i r współdziała w rachunku?
5. Wyprowadź warunek, jaka musi być zmiana stosunku r/k przy zachowaniu d, jeżeli E ma się podwoić. Zapisz działanie na obu stronach definicji.
6. Podaj dwa abstrakcyjne kontrprzykłady dla zdań „dwukrotne zwiększenie r podwaja E” i „zmiana d zawsze oznacza zmianę E”. Użyj danych tabeli albo stwórz własną dodatnią kartę.

### C. Dwie definicje zastępczej liczby

Archiwum X zapisuje E według podanej funkcji. Archiwum Y stosuje inną, zupełnie umowną definicję F=d/k. Nie jest to definicja innego rzeczywistego rodzaju średnicy. Ma pomóc odróżniać nieporównywalne konwencje. Oba archiwa używają słowa „odpowiednik” w nagłówku.

| Karta | d | r | k |
|---|---:|---:|---:|
| C1 | 4 | 1 | 1 |
| C2 | 4 | 4 | 1 |
| C3 | 8 | 1 | 4 |
| C4 | 8 | 4 | 4 |

1. Oblicz E i F dla wszystkich kart.
2. Znajdź karty, które mają zgodny F, ale różny E. Wyjaśnij dlaczego.
3. Znajdź karty o zgodnym E, ale różnym F. Określ, które dodatkowe własności różnią te karty.
4. W raporcie archiwum X i Y widnieje „odpowiednik 4”. Podaj dwa możliwe opisy z tabeli, które mają tę wartość według różnych definicji. Dlaczego identyczna liczba nie ustala kryterium?
5. Zaproponuj poprawione nagłówki kolumn oraz krótką metadanych notatkę o regułach. Nie wymieniaj żadnych realnych metod pomiarowych.
6. Sprawdź, czy znajomość E i F bez informacji o d,r,k może jednoznacznie ustalić trzy pola. Odpowiedź uzasadnij jednym przekształceniem algebraicznym lub dwiema różnymi kartami dającymi zgodną parę E,F.

### D. Niepełne informacje i identyfikowalność

| Karta | d | r | k | E |
|---|---:|---:|---:|---:|
| D1 | 4 | ? | 1 | 8 |
| D2 | ? | 9 | 1 | 6 |
| D3 | 6 | 4 | ? | 6 |
| D4 | 3 | ? | ? | 6 |
| D5 | ? | ? | ? | 6 |

1. Uzupełnij brakujące pole D1 oraz sprawdź wynik przez ponowne podstawienie.
2. Uzupełnij D2. Powiedz, dlaczego wybieramy dodatni pierwiastek w ramach definicji.
3. Uzupełnij D3 i oblicz stosunek r/k.
4. Dla D4 wykaż, co można ustalić (stosunek), a czego nie (pojedyncze wartości r i k). Podaj dwa różne możliwe zestawy.
5. Dla D5 przygotuj dwie pełne karty o różnych d,r,k, które dają E=6. Wskaż, czy można ustalić r/k na podstawie samego E.
6. Zapisz w raporcie trzy kategorie: pola wyznaczone, ograniczenia i pola niewyznaczalne. Wyjaśnij, dlaczego nie wolno przenosić wyniku z modelu na rzeczywisty aerozol.

## 4. 🎞️ Infografika i materiały uzupełniające

[Interaktywny H5P](../h5p/7_7_praktyka_rozmiar_i_odpowiednik.h5p) zawiera mapę z czterema hotspotami, cztery ręcznie przeglądane fazy, autorski GIF po 1,8 sekundy na klatkę i trzy pytania wraz z feedbackiem. Pełny odpowiednik tekstowy dostępny jest bez oglądania animacji. Sprawdzono strukturę pliku statycznie, nie zaimportowano go do Moodle ani nie potwierdzono renderu.

- NIOSH, [Manual of Analytical Methods, 5th ed.](https://www.cdc.gov/niosh/nmam/pdf/NMAM_5thEd_EBook-508-final.pdf#page=119), rozdział BA, 2017, EN; wyłącznie definicja średnicy aerodynamicznej, bez wykorzystania procedur pobierania próbek.
- US EPA, [Air Quality Criteria for Particulate Matter](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100M2WM.TXT), EN; znaczenie definicji aerodynamicznej oraz odmiennych sposobów opisu rozmiaru. Nie przywołujemy żadnych rzeczywistych wartości granicznych.
- John M. Cimbala, Penn State, USA, [Air Pollution Lesson 10E: Equivalent Diameter](https://www.youtube.com/watch?v=z1kCHkzS0jI), 13.03.2023, EN; materiał dodatkowy dotyczący różnicy pojęć, nie stosujemy przedstawianych obliczeń do realnych przypadków.
- John M. Cimbala, [Air Pollution Lesson 09C: Particle Concentrations, Part 1](https://www.youtube.com/watch?v=ZMxFGpwOah4), około 2023, EN; terminologia opisów cząstek, bez wykonywania przeliczeń ekspozycji.
- American Association for Aerosol Research, wykład Jingkun Jiang, Tsinghua University, Chiny, [Measuring size distributions of atmospheric aerosols using natural air ions](https://www.youtube.com/watch?v=c04rx65QJe4), 05.04.2024, EN; przegląd kontekstu naukowego, wyłącznie odsyłacz dla zainteresowanych terminologią. Nie wykorzystujemy procedur technicznych z materiału.

Zweryfikowano publiczne tytuły i opisy, nie odtwarzano nagrań, nie potwierdzono praw do reprodukcji ani dostępności napisów. Nie pobrano żadnych treści multimedialnych. Grafika i animacja w ćwiczeniu są autorskie. Wszystkie zadania można rozwiązać bez dostępu do filmu. Przejdź do [klucza](7_7_praktyka_rozmiar_i_odpowiednik_klucz.md) i [12 pytań samosprawdzenia](7_7_praktyka_rozmiar_i_odpowiednik_samosprawdzenie.gift). Nie jest to bank oceniania. Wymaga recenzji dydaktycznej przed wykorzystaniem.
