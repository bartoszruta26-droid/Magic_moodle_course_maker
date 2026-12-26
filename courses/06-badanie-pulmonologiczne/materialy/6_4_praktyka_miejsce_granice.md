# 6.4. Praktyka formująca: miejsce, granice obszaru i legenda mapy statystycznej

**Kurs badania pulmonologicznego, moduł 6 – studia przypadków, 6.4 (epidemiologia gruźlicy).** Ćwiczenie samodzielne, nieoceniane, dotyczące wyłącznie czytania znaczenia map i tabel. Wszystkie obszary, kwadraty, karty, liczby i okresy są całkowicie fikcyjne. Znaczniki symbolizują papierowe żetony z gry przestrzennej, a nie osoby, przypadki, zachorowania, testy, ogniska czy źródła zakażenia. Nie ma elementów rzeczywistej geografii, współrzędnych, danych klinicznych, oceny ryzyka ani wskazówek prowadzenia działań wobec ludzi. Nie jest to instrukcja diagnostyczna, epidemiologiczna czy terapeutyczna.

🎯 **Cel:** potrafisz rozróżnić miejsce przypisane obiektowi a miejsce odbioru zapisu o obiekcie, jednostkę przestrzenną a poziom jej agregacji, zmianę obszaru a zmianę liczby znaczników, wartość liczbową a przedział legendy. Umiesz napisać jednoznaczne objaśnienie dwóch map statystycznych, zamiast wnioskować o zmianach z samej różnicy zabarwienia.

Przygotuj kartkę w kratkę, ołówek i tabelę. Nie potrzebujesz programu mapowego, połączeń z rejestrami czy danych osobowych. [Klucz do samodzielnego sprawdzenia](6_4_praktyka_miejsce_granice_klucz.md), [samotest](6_4_praktyka_miejsce_granice_samotest.md), [H5P](../h5p/6_4_praktyka_mapa_granic.h5p) to równoważne opcje nauki. Interaktywna mapa ma cztery punkty odkrywania, cztery fazy, animację jednorazową i trzy pytania wraz z informacją zwrotną. Wszystkie zadania można rozwiązać wyłącznie na podstawie tekstu, bez oglądania animacji i bez rozpoznawania samego koloru. Pakiet sprawdzono statycznie, nie zaimportowano do Moodle.

## 1. Dlaczego mapa pokazuje określony opis, a nie samą rzeczywistość

Raport WHO *Global Tuberculosis Report 2026* prezentuje różne rodzaje informacji na poziomach krajowym, regionalnym i globalnym. Europejskie Centrum ds. Zapobiegania i Kontroli Chorób (ECDC) opisuje własne narzędzia prezentacji danych tabelarycznych i mapowych. To oficjalne źródła przydatne do rozpoznania, że znaczenie statystyki zależy m.in. od jej definicji, zakresu i metadanych. W tym zestawie nie wykorzystujemy liczbowych danych tych raportów ani nie odtwarzamy metod analizy sytuacji zakaźnej. Zamiast tego ćwiczymy pojęcia statystyki przestrzennej na neutralnych kartkach.

Eurostat w systemie NUTS wyróżnia poziomy jednostek regionalnych, a dostępne klasyfikacje mają określone wersje i daty obowiązywania. Wskazuje to ważną zasadę: identyczna nazwa jednostki w dwóch zestawieniach nie gwarantuje, że jej granica jest identyczna. W papierowej grze możemy przesunąć granicę grupującą sześć kwadratów bez przesunięcia któregokolwiek żetonu. Wtedy liczby na mapie zmienią się, choć same żetony nie zmieniły położenia. Uczestnik powinien umieć rozpoznać taką zmianę bez przypisywania przyczyn, które nie wynikają z modelu.

GUS opisuje kartogram jako metodę przedstawiającą intensywność zjawiska w przyjętych polach odniesienia. W ćwiczeniu możemy użyć mapy punktowej, na której każdy żeton jest narysowany oddzielnie, lub schematu zagregowanego, w którym każde pole ma jedną liczbę. Prowadząc lekcję, trzeba rozróżnić bezwzględną liczbę żetonów od klasy przypisanej według jawnej legendy. Zabarwienie pola może być skutkiem innej klasyfikacji, a nie zmiany samej liczby.

Zapisz cztery cechy: **M** – która oś miejsca, **G** – jaka granica przestrzenna, **P** – jaki poziom prezentacji (żeton, pole, grupa), **L** – jaka legenda i jednostka. Jeżeli w tabeli brakuje informacji o jednym z tych elementów, nie dopisuj go samodzielnie. W grze symbol „?” oznacza brak podstawy. Pole z potwierdzonym zerem żetonów jest inne niż pole, którego nie zliczono. Ogólny komunikat powinien też zawierać wersję danych i okres modelowy, lecz nie należy z niego formułować żadnych twierdzeń dotyczących zdrowia.

![Autorska mapa M/G/P/L, miejsce żetonu i odbioru karty, granice pionowe i poziome, poziom prezentacji i legenda](../assets/6_4_praktyka_mapa_granic.svg)

```mermaid
flowchart TD
 M["📍 M: miejsce według określonej definicji"] --> G["G: wersja granicy pól"]
 G --> P["P: poziom agregacji"]
 P --> L["🗺 L: jednostka, klasy, brak danych"]
 L --> W["Wniosek tylko w zdefiniowanym modelu"]
```

Alternatywa: najpierw sprawdź, co oznacza miejsce, następnie zapisz wersję granicy i poziom agregacji. Odczytaj legendę wraz z jednostką i sposobem oznaczenia braków. Dopiero wtedy porównaj liczby. Nie stosuj diagramu do lokalizacji ludzi ani zdarzeń zdrowotnych.

## 2. Przykład rozwiązany 🧩

Plansza składa się z czterech kwadratów: A i B u góry, C i D u dołu. A zawiera trzy żetony, B jeden, C dwa, D cztery. Razem jest dziesięć. W wersji granic G1 grupa lewa obejmuje A+C (5), prawa B+D (5). W G2 grupa górna obejmuje A+B (4), dolna C+D (6). Żaden żeton nie zmienił kwadratu; zmieniono jedynie sposób agregacji. Nie można twierdzić, że „lewa grupa straciła jeden żeton”, bo grupa górna nie jest tym samym obszarem co lewa. Jeżeli obie mapy mają dwie grupy, a suma jest dziesięć, nie znaczy to, że ich grupy odpowiadają sobie jeden do jednego.

Drugie porównanie dotyczy legendy. Wersja L1 ma klasę I dla 0–2, II dla 3–4, III dla 5–6 żetonów. W L2 klasa I obejmuje 0–1, II 2–3, III 4–6. Pole C ma dwa żetony i w L1 należy do I, w L2 do II. Wciąż ma dwa żetony, lecz zmieniono granicę przedziału. Tak samo pole D zmienia klasę z II na III, choć jego liczba wynosi cztery. Te przedziały są wyłącznie arbitralnymi klasami gry papierowej. Nie są progami medycznymi, wartościami populacyjnymi ani zasadami interpretacji danych zdrowotnych.

## 3. Zadania do samodzielnego rozwiązania

### Zadanie 1. Dwie osie miejsca (10 minut)

Sześć kartek opisuje jednorazowy odbiór papierowego żetonu w biurze gry. Każdy identyfikator występuje dokładnie raz. Pole żetonu oznacza jego ustalone miejsce na planszy, a pole odbioru – miejsce umieszczenia papierowego opisu w przegródce. Nie reprezentują realnych lokalizacji.

| Żeton | Pole żetonu | Pole odbioru opisu |
|---|---|---|
| J1 | A | B |
| J2 | A | B |
| J3 | B | B |
| J4 | C | A |
| J5 | D | A |
| J6 | D | D |

Ułóż dwa zestawienia dla A, B, C, D. Najpierw rozdziel żetony według ich pól na planszy, następnie rozdziel opisy według miejsca odbioru. Oblicz liczbę znaczników w każdym polu w obu zestawieniach, a potem liczbę identyfikatorów, których pole żetonu jest takie samo jak pole odbioru. Wyjaśnij różnicę między B na pierwszej mapie a B na drugiej. Gdy ktoś bez opisania osi mówi „w B są trzy”, zaproponuj dwa pytania doprecyzowujące. Narysuj kierunkowe połączenia między polami tylko w obrębie fikcyjnego stołu; nie zamieniaj ich na trasę osób lub rzeczywistych ruchów. W podsumowaniu zachowaj sumę sześciu i rozróżnij ją od liczby opisów w konkretnej przegródce.

### Zadanie 2. Granice dwóch podziałów (12 minut)

Plansza ma sześć kwadratów. Rozmieść zapis A B C w górnym rzędzie i D E F w dolnym. Liczby żetonów: A=2, B=5, C=1, D=4, E=2, F=6. W G1 zgrupuj kolumny: U=A+D, V=B+E, W=C+F. W G2 przyjęto inne, rozłączne pola: X=A+B+C oraz Y=D+E+F. Ustal liczby dla każdej grupy. Sprawdź, czy obie mapy zachowują łączną liczbę żetonów. Podaj, które kwadraty pokrywają się między U i X, a które nie. Następnie zaprojektuj trzeci podział G3: J=A+B+D+E, K=C+F. Zaznacz, że K ma identyczny zakres co W, natomiast J nie odpowiada żadnemu pojedynczemu polu G1. Napisz, które pary można porównać jako te same jednostki przestrzenne, a które wymagają przeliczenia na wspólną podstawę. Nie stosuj samowolnego podziału wartości dużego pola po połowie, jeśli nie masz pierwotnych wartości małych kwadratów.

### Zadanie 3. Legenda zamiast domysłów (10 minut)

Na tej samej sześciopolowej planszy z zadania 2 pozostają te same liczby. Legenda L1: I=0–2, II=3–4, III=5–6. Legenda L2: I=0–1, II=2–3, III=4–6. Wypisz klasy A–F według obu wersji. Podaj identyfikatory, których klasa się zmieniła mimo identycznej liczby żetonów, oraz identyfikatory o klasie zachowanej. Weź następnie dwie karty przedstawiające pole B: jedna ma liczbę pięć, druga sześć, obie należą do klasy III według L1. Czy identyczna klasa potwierdza identyczną liczbę? Napisz uczciwe objaśnienie, przeznaczone dla osoby nieznającej legendy. Dodaj tekstowe oznaczenia I/II/III zamiast polegać wyłącznie na kolorze. Wszystkie granice klas są fikcyjnymi konwencjami prezentacji żetonów, nie klinicznymi progami.

### Zadanie 4. Poziom prezentacji i niedostępne dane (12 minut)

W pierwszym zestawieniu Z1 małe pola G,H,I,J mają odpowiednio 0, ?, 3, 5 żetonów. U tworzy G+H, V tworzy I+J. W drugim zestawieniu Z2 dostępne są tylko sumy: U=4, V=8, bez dodatkowego podziału wewnątrz U i V. Przyjmij fikcyjnie, że Z1 i Z2 dotyczą tego samego okresu i tych samych pól. Wypisz, które wartości są potwierdzone w Z1. Podaj sumę tylko znanych wartości oraz pełną sumę z Z2. Czy można wnioskować o H, jeśli mamy zgodność okresu, granic i definicji, a zapis U=4 jest prawdziwy? Wyjaśnij, na czym polega wyprowadzenie arytmetyczne, odróżniając je od bezpośrednio odczytanej wartości. Co jeśli Z2 dotyczy innego okresu? Przygotuj tabelę z osobnymi oznaczeniami 0, ?, „obliczone z zgodnej sumy”. Nie uzupełniaj danych rzeczywistych i nie proponuj rekonstrukcji brakujących informacji o ludziach.

### Zadanie 5. Metadane w podpisie dwóch plansz (12 minut)

Dwa fikcyjne plakaty pokazują po sześć pól. Plakat R opisano „miejsce, 10”, ale wiemy tylko, że mapuje pola odbioru kart, a granica ma wersję G1; tekst legendy zaginął. Plakat S zatytułowano „miejsce, 10”, lecz opisuje miejsce żetonu, wersję granicy G2, agregację pól i legendę L2. Ustal, które pola M/G/P/L są potwierdzone w każdym plakacie. Napisz, czy da się bezpośrednio porównać ich rozkład. Następnie stwórz dwa poprawione podpisy z dostępnymi faktami, braki oznacz wprost. Zaproponuj w grze uzyskanie wspólnej, tekstowej tabeli na poziomie małych pól według tej samej osi miejsca i ustalonego okresu. Nie nakazuj zbierania nowych danych, tylko określ, jakie metadane musiałyby być zgodne w hipotetycznie porównywalnym zestawieniu. Na koniec opisz, dlaczego żaden z plakatów nie pozwala interpretować występowania choroby ani skuteczności działań medycznych. To wyłącznie kompetencja czytania znaczenia mapy.

## 4. Źródła i materiały multimedialne

- [WHO, Global Tuberculosis Report 2026](https://www.who.int/teams/global-programme-on-tuberculosis-and-lung-health/tb-reports/global-tuberculosis-report-2026), 12.11.2026, EN, różne poziomy danych; wyłącznie kontekst metadanych.
- [ECDC, Surveillance and updates for tuberculosis](https://www.ecdc.europa.eu/en/tuberculosis/surveillance), EN, publikacje instytucjonalne; [Eurostat, Overview NUTS](https://ec.europa.eu/eurostat/web/nuts/), EN, klasyfikacja jednostek przestrzennych, wersje 2024 i 2027. Nie użyto ich map ani danych.
- [GUS, Kartogram – słownik pojęć stosowanych w statystyce publicznej](https://stat.gov.pl/metainformacje/slownik-pojec/pojecia-stosowane-w-statystyce-publicznej/4696%2Cpojecie.html), PL, pojęcie intensywności w polu odniesienia, odsyłacz do opracowania 2017.
- [Eurostat, Webinar | How to make maps using Eurostat data](https://www.youtube.com/watch?v=jUfpdN30maY), 2024 (przybliżony rok z metadanych), EN, omówienie map statystycznych; nie uruchamiamy narzędzi ani nie pobieramy danych.
- [Eurostat, Regions in Europe — 2025 edition](https://www.youtube.com/watch?v=2PXMNsYaVgQ), 2025, EN, prezentacja regionalnych wizualizacji.
- [Eurostat, Regions and cities in the EU: 3 online videos](https://ec.europa.eu/eurostat/web/products-eurostat-news/-/WDN-20181002-1), 2.10.2018, EN, materiały o jednostkach NUTS i wizualizacjach, kontekst historyczny.

Metadane i opisy sprawdzono 26.12.2026, lecz nie odtworzono nagrań ani nie potwierdzono licencji do kopiowania, napisów ani dostępności odtwarzacza. Nie skopiowano map, nagrań, muzyki czy fragmentów danych. Diagram i animacja są autorskimi ilustracjami gry, a nie odwzorowaniem terenu. Recenzja dydaktyczna i techniczna w Moodle pozostają konieczne.
