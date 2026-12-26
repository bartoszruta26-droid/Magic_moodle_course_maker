# 15.1 – Praktyka formująca: skala logarytmiczna w opisie środowiska akustycznego

## 🎯 Cel i granica ćwiczenia

Materiał samodzielny związany z [15.1: praktycznym audytem ekspozycji](../15_1_higiena_medyczna_i_zdrowie_srodowiskowe.md) w drugim semestrze czteroletniego kursu. Dźwięk jest zjawiskiem środowiskowym, którego liczby można opisywać na różne sposoby. Ten warsztat wyjaśnia, dlaczego poziom logarytmiczny i wielkość fizyczna nie podlegają tym samym operacjom arytmetycznym. Nie zawiera oceny realnej ekspozycji, pomiarów, progów dopuszczalności, procedur, porad medycznych ani zaleceń dotyczących pomieszczeń. Wszystkie liczby dotyczą fikcyjnych papierowych znaczników o abstrakcyjnej jednostce odniesienia. Nie wytwarzamy i nie odtwarzamy dźwięku, nie korzystamy z głośników ani urządzeń pomiarowych.

Po wykonaniu ćwiczeń rozróżnisz:
- natężenie jako wielkość liniową, poziom jako logarytm stosunku, amplitudę jako inną wielkość;
- addytywny model niezależnych wkładów i sytuację, kiedy dodawanie poziomów byłoby nieuprawnione;
- średnią arytmetyczną zapisanych poziomów i poziom odpowiadający średniej wielkości liniowej;
- całkowitą ilość umownych znaczników energii w czasie i średnią na przedział;
- skutki zmiany odniesienia i ograniczenia wynikające z brakujących pól.

Przygotuj kartkę, skorzystaj z podanych przybliżeń i wykonuj wyłącznie rachunki na papierze. Czas przewidziany na pracę około 50–70 minut, w zależności od tempa. Nie musisz używać kalkulatora, wszystkie kluczowe wyniki można wyrazić symbolicznie.

## 📐 Teoria: co naprawdę zapisano?

Natężenie fali akustycznej jest wielkością fizyczną związaną z przepływem energii przez jednostkę powierzchni. W fizyce poziom natężenia dźwięku wyraża się przez logarytm dziesiętny stosunku danego natężenia do przyjętego natężenia odniesienia. Skala logarytmiczna pozwala zwięźle zapisywać duże różnice między wartościami. Liczba na skali poziomu nie jest jednak bezpośrednio ilością energii, mocą źródła, amplitudą ciśnienia ani odczuwanym wrażeniem głośności. Oceniając pojęcie w izolacji od liczb, warto najpierw ustalić, jaka wielkość fizyczna znajduje się przed logarytmem i do jakiej wielkości odniesienia porównujemy wyrażenie.

Na potrzeby ćwiczenia definiujemy sztuczny odpowiednik poziomu:
 
**L = 10 log₁₀(r), gdzie r = M / M₀.**

M oznacza wartość abstrakcyjnego znacznika, a M₀ jego umówiony papierowy wzorzec. Wartość r jest bezwymiarowym ilorazem. Używamy tej samej zasady matematycznej co przy logarytmicznym poziomie wielkości energetycznej, lecz wyniki w tym materiale są symbolami ćwiczebnymi, nie rzeczywistymi odczytami dB, dBA ani dBC. Nie mają zastosowania do oceny ludzi, pomieszczeń, urządzeń lub zgodności z wymaganiami dotyczącymi hałasu. W naszym świecie kart M₀ wynosi 1 żeton na pole; jeżeli zadanie zmienia odniesienie, informuje o tym jawnie.

| r | L w umownej skali | interpretacja |
|---:|---:|---|
| 0,1 | −10 | jedna dziesiąta wartości odniesienia |
| 1 | 0 | wartość równa odniesieniu |
| 2 | około 3,01 | podwojony iloraz |
| 4 | około 6,02 | czterokrotny iloraz |
| 10 | 10 | dziesięć razy wzorzec |
| 100 | 20 | sto razy wzorzec |

Wartość poziomu równa zero nie oznacza zerowej wielkości liniowej. Gdy r wynosi jeden, logarytm wynosi zero. Natomiast logarytm z równego zero ilorazu nie ma skończonej wartości. Ujemny poziom oznacza dodatnią wielkość poniżej przyjętego wzorca, a nie ujemną energię. W tabeli rozróżniamy też równe odstępy na skali od równych różnic w ilości żetonów. Wzrost umownego L z 0 do 10 odpowiada pomnożeniu r przez dziesięć. Taki sam wzrost z 10 do 20 także mnoży r przez dziesięć, choć przyrost liniowy jest inny.

Przyjmijmy teraz dwa niezależne, addytywne wkłady M1 i M2, zapisane w osobnych woreczkach. W modelu z tym samym odniesieniem całkowity iloraz jest sumą ich ilorazów. Najpierw należy przejść do skali liniowej, dodać wartości, po czym ewentualnie powrócić do zapisu logarytmicznego. Dodanie dwóch logarytmów odpowiada mnożeniu ich argumentów, a nie dodawaniu wkładów. W fizyce rzeczywistej pola falowe bywają skorelowane, występują interferencje, inne wielkości są uśredniane oraz zależą od miejsca. Dlatego reguła z woreczkami nie jest ogólną instrukcją sumowania wszystkich dźwięków. Przyjmuje jawny warunek addytywności już zdefiniowanych wkładów. Nie próbujemy badać, kiedy warunek jest spełniony w realnym otoczeniu.

Druga istotna różnica dotyczy amplitudy. Dla prostego modelu o niezmienionych innych współczynnikach wielkość energetyczna może być proporcjonalna do kwadratu amplitudy. Na papierze jeśli M = A², to wzrost A z 1 do 2 zmienia M z 1 do 4, nie z 1 do 2. Z tego powodu dla ilorazu amplitud, gdy spełnione są odpowiednie założenia fizyczne, zapis poziomu z czynnikiem 20 może być równoważny zapisowi poziomu ilorazu energii z czynnikiem 10. Czynników 10 i 20 nie wolno zamieniać dowolnie. Są wynikiem rodzaju wielkości i przyjętego modelu, nie sposobem dopasowania liczb do oczekiwań. Nie wyciągamy z tego modelu wniosków o percepcji dźwięku.

Wreszcie średnia w czasie. Jeśli jedna karta ma liniowe M równe 1 przez dwa odcinki czasu, druga M równe 4 przez jeden, suma umownych znaczników wynosi 1×2+4×1=6 żetonoodcinków. Średnia liniowa wynosi 6/3=2 żetony. Dopiero jej logarytmiczny odpowiednik daje około 3,01. Średnia arytmetyczna poziomów odpowiednio ważona czasem jest inną funkcją; odpowiednikiem w skali liniowej jest średnia geometryczna, nie arytmetyczna. Wniosek nie dotyczy dozwolonego czasu ekspozycji ani faktycznego ryzyka. Jest ćwiczeniem rozpoznawania, na jakiej skali wykonano operację i co oznacza wynik.

## 🖼️ Mapa pojęć

![A ilorazy 1, 10, 100; B dwa niezależne wkłady sumują się w skali liniowej; C amplituda 2 daje kwadrat 4; D trzy odcinki czasu z wagami](15_1_praktyka_skala_akustyczna.svg)

```mermaid
flowchart TD
 A["🔎 Rodzaj wielkości i wzorzec"] --> B["📊 Iloraz liniowy r"]
 B --> C["➕ Suma lub ważona średnia w modelu"]
 C --> D["📈 Poziom logarytmiczny L"]
 D --> E["📝 Nazwa, zakres i założenia wyniku"]
```

Alternatywa tekstowa: najpierw identyfikujemy wielkość oraz wspólny wzorzec, przekształcamy dane do postaci liniowej, wykonujemy właściwe działanie, a potem zapisujemy poziom z określonym zakresem. Model nie udziela instrukcji dotyczących rzeczywistej ekspozycji.

## ✅ Przykład rozwiązany: zbiór fikcyjnych kafelków

Trzy zamknięte koperty K1, K2, K3 zawierają odpowiednio zapisane wartości: r1 = 1, r2 = 4, r3 = 4. Przypisano im kolejno 1, 2 i 1 umowne odcinki czasu. Wersja A dokumentu ma nazwy poziomów 0, 6,02 i 6,02. Opis „średnia około 4,52” powstał w wyniku ważenia poziomów czasem. Czy to jest poziom średniej liniowej?

Rozwiązanie: określamy całkowitą liczbę odcinków 1+2+1=4. Suma liniowa ważona czasem wynosi 1×1+4×2+4×1=13. Średnia liniowa 13/4=3,25. Jej poziom to 10 log₁₀(3,25), około 5,12, a nie 4,52. Waga drugiego kafelka jest dwukrotna. Prosta średnia trzech zapisanych poziomów wyniosłaby około 4,01, co również jest odmiennym wynikiem. Nie ma sprzeczności: powstały trzy różne funkcje danych, każda ma inny sens. Pierwszą liczbę 4,52 można nazywać ważoną średnią poziomów, ale nie poziomem ważonej średniej liniowej. Drugą, 5,12, nazywamy poziomem średniej liniowej znaczników w **modelu czterech odcinków**. Zapis 13 ma jednostkę żetonoodcinka, nie poziomu. 
Gdyby jedna koperta była niedostępna, nie wolno zakładać, że ma wartość zero ani kopiować poprzedniego kafelka w miejsce brakującej wartości. Można obliczyć wynik dla widocznych odcinków, pod warunkiem jawnego ograniczenia zakresu. Prawidłowe streszczenie jest więc nie tylko rachunkiem, ale i opisem operacji.

## 🧪 Stacja A — dwa sposoby przedstawienia wielkości

| karta | r | L |
|---|---:|---:|
| A1 | 1 | 0 |
| A2 | 10 | 10 |
| A3 | 100 | 20 |
| A4 | 0,1 | −10 |

1. Ustal, ile razy większy jest iloraz A3 od A2, a A2 od A1. Porównaj różnice L. Wskaż podobieństwo obu ilorazów mimo odmiennych różnic w żetonach.
2. Uporządkuj A1–A4 według wartości liniowej i ponownie według L. Wyjaśnij, dlaczego porządek pozostaje ten sam dla dodatnich argumentów logarytmu.
3. Zinterpretuj ujemny zapis A4 oraz poziom 0 na A1. Czy którakolwiek karta ma ujemne M albo M równe zero? Odpowiedz na podstawie r, nie intuicji językowej.
4. Redaktorka planszy zmienia wzorzec M₀ z jednego na dziesięć żetonów, nie zmieniając rzeczywistych żetonów w modelu. Wyznacz nowe ilorazy i nowe poziomy dla czterech kart. Czy ich względny porządek się zmienił?
5. Ustal, czy różnica poziomów A3−A2 zmienia się po tej zmianie wzorca. Czy podobnie zachowuje się różnica poziomów, gdy tylko jedna karta otrzyma nową jednostkę odniesienia, a drugiej nie przeliczono?
6. Zapisz opis kart A2 i A3, który zawiera iloraz, poziom oraz wzorzec. Uzasadnij, dlaczego sama informacja „wzrosło o 10” jest za krótka, jeśli nie wiadomo, w jakiej postaci wyrażono zmianę.

## 🧪 Stacja B — kiedy suma nie jest sumą logarytmów

Wszystkie koperty są abstrakcyjne i niezależne w modelu addytywnym. Mają wspólne M₀ = 1.

| koperta | r | L |
|---|---:|---:|
| B1 | 1 | 0 |
| B2 | 1 | 0 |
| B3 | 2 | 3,01 |
| B4 | 8 | 9,03 |

1. Połącz B1 i B2 jako dwa odrębne wkłady. Podaj sumę r i poziom sumy. Porównaj z prostą sumą zapisanych L.
2. Połącz B3 i B4. Oblicz sumę r, poziom sumy oraz sumę L. Ustal, jaki liniowy wynik odpowiadałby sumie L bez wcześniejszego przeliczenia.
3. Zamiast B2 archiwista włączył kopię B1 oznaczoną B1bis. Obie odnoszą się do tego samego wkładu. Jaki jest wynik liniowy bez podwójnego liczenia? Dlaczego kopia nie staje się automatycznie nowym wkładem?
4. Rozważ dwie poprawne karty o r równym 2 i 4. W osobnym modelu podano także, że występuje nieznany człon oddziaływania S. Czy z tych dwóch kart można bez dodatkowych założeń wyznaczyć r całkowite? Oddziel hipotetyczny model S=0 od S nieznanego.
5. Ułóż dwa zestawy różnych dodatnich wkładów o tej samej sumie r równej 10. Porównaj poziom łączny, a następnie sumę samych poziomów. Uzasadnij, co jest wspólne, a co zależy od podziału.
6. Przygotuj krótką etykietę „poziom sumy dwóch niezależnych wkładów” oraz etykietę „suma zapisanych poziomów”. Pod każdą umieść inną funkcję matematyczną i warunki, które muszą być jawne.

## 🧪 Stacja C — amplituda i kwadrat

| karta | A, stosunek amplitudy | M, proporcjonalne do A² |
|---|---:|---:|
| C1 | 1 | 1 |
| C2 | 2 | 4 |
| C3 | 3 | 9 |
| C4 | 10 | 100 |

1. Wyznacz iloraz M(C2)/M(C1) oraz A(C2)/A(C1). Wytłumacz różnicę w jednym zdaniu bez odwołania do słyszalności.
2. Oblicz poziom M dla C2 używając 10 log₁₀(4). Porównaj z 20 log₁₀(2). Uzasadnij równość algebraicznie.
3. Uczeń użył 10 log₁₀(2) dla amplitudy C2 i otrzymał około 3,01. Wyjaśnij, jakiego ilorazu ten wynik jest poziomem oraz dlaczego dla kwadratu amplitudy daje inny rezultat.
4. Porównaj C3 i C4. Zapisz ich iloraz amplitud, iloraz kwadratów i równoważną różnicę poziomów symbolicznie, bez konieczności przybliżania logarytmu.
5. W innym modelu M = k·A², przy czym k dla dwóch kart jest różne i nieznane. Czy identyczna amplituda gwarantuje identyczny M? Zaproponuj dwa abstrakcyjne przykłady z tym samym A i różnym k.
6. Stwórz tabelę trzech nazw: stosunek amplitud, stosunek kwadratów, poziom wielkości energetycznej. Zapisz ich jednostki umowne lub brak jednostki, zależność oraz ograniczenie. Nie interpretuj ich jako siły wrażenia zmysłowego.

## 🧪 Stacja D — czas, suma i średnia

| kafelek | czas w odcinkach | r |
|---|---:|---:|
| D1 | 1 | 1 |
| D2 | 3 | 4 |
| D3 | 2 | 10 |

1. Ustal liczbę wszystkich odcinków, sumę r×czas i ważoną średnią liniową. Zapisz poziom odpowiadający średniej symbolicznie.
2. Wyznacz średnią arytmetyczną poziomów ważoną czasem, używając przybliżeń z teorii. Czy jest równa poziomowi średniej liniowej? Objaśnij, która funkcja jest wykonywana najpierw.
3. Przestaw kolejność kafelków bez zmiany ich wartości i czasu. Czy suma i średnia się zmienią? Czy nowa kolejność jest tą samą historią zdarzeń?
4. W kopii widoczna jest tylko wartość D1 i D2, lecz wiadomo, że D3 trwał dwa odcinki. Wyznacz średnią liniową dla czterech odcinków widocznych, a następnie wskaż, dlaczego nie wolno jej nazywać średnią dla wszystkich sześciu.
5. Inna wersja wyświetla wszystkie wartości r, ale pominęła czasy. Wyznacz nieważoną średnią trzech wartości. Porównaj z wynikiem pełnego modelu. Jakiej informacji nie można odtworzyć z samej listy poziomów?
6. Przygotuj dwie etykiety archiwalne: wynik pełnego modelu i wynik okna widocznego. Każda ma podawać funkcję, rozważaną liczbę odcinków, wzorzec i warunki. Dodaj osobną informację, że nie opisują one rzeczywistej ekspozycji ani jej bezpieczeństwa.

## 🔄 Materiały powtórkowe

[Klucz i rubryka samooceny](15_1_praktyka_skala_akustyczna_klucz.md), [12 pytań samosprawdzenia](15_1_praktyka_skala_akustyczna_samosprawdzenie.gift) oraz [pakiet H5P](../h5p/15_1_praktyka_skala_akustyczna.h5p) są odrębnymi materiałami nieocenianymi. H5P zawiera cztery hotspoty, cztery kolejno dostępne plansze, autorski czterokadrowy GIF po 1,8 sekundy na kadr bez zapętlenia oraz trzy pytania z feedbackiem. Dostępny tekst odtwarza wszystkie pojęcia bez ruchu, dźwięku i koloru. Pakiet sprawdzono statycznie, bez importowania lub renderowania w Moodle.

## 📚 Źródła i materiały audiowizualne

- [OpenStax, Fizyka dla szkół wyższych, tom 1, 17.3 Natężenie dźwięku](https://openstax.org/books/fizyka-dla-szk%C3%B3%C5%82-wy%C5%BCszych-tom-1/pages/17-3-natezenie-dzwieku), polska wersja podręcznika Rice University: definicja poziomu i relacji z amplitudą.
- [OpenStax, University Physics, 17.3 Sound Intensity](https://openstax.org/books/university-physics-volume-1/pages/17-3-sound-intensity), EN, akademickie źródło fizyki. Nie stosujemy przytaczanych w podręczniku rzeczywistych przykładów poziomów ani kryteriów.
- [Decibel Scale](https://www.youtube.com/watch?v=_p-WyPg1sbU), Khan Academy/David SantoPietro, 01.07.2014, EN, USA, wyjaśnienie skali logarytmicznej.
- [Sound intensity / Sound intensity level](https://www.youtube.com/watch?v=JiCcNwy8PVs), University Physics, dr Nisar Ahmad, 08.09.2022, EN według metadanych, Pakistan, wykład pojęciowy.
- [Sound Intensity and DeciBels](https://www.youtube.com/watch?v=pCf28cxq6Wg), The Physics Classroom, 14.11.2023, EN, USA, przykłady pojęcia natężenia i skali poziomu.

Źródła fizyczne są podstawą parafrazy i własnych rachunków, nie źródłem zaleceń dla osoby lub miejsca. Materiały multimedialne zweryfikowano na poziomie publicznych metadanych; nie odtwarzano ich, nie potwierdzono licencji na reprodukcję i niczego z nich nie pobrano. Są linkami do samodzielnej nauki, nie wymogiem odtwarzania dźwięku. Wszystkie grafiki pakietu są oryginalnymi diagramami bez nagrań.
