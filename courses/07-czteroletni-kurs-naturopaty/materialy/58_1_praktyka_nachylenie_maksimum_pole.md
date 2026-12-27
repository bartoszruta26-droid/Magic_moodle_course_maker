# 58.1. Praktyka formująca: sztywność, wytrzymałość i energia odkształcenia jako odrębne pojęcia

🧭 Temat programowy V semestru czteroletniego kursu: medycyna ortopedyczna, traumatologiczna i reumatologiczna, wspieranie funkcjonowania. Ten samodzielny **nieoceniany** warsztat dotyczy tylko rozumienia pojęć mechaniki materiałów poprzez całkowicie fikcyjny katalog wykresów. Nie analizujemy kości, stawów, tkanek, obrazów medycznych ani urządzeń. Nie wykonujemy żadnego testu wytrzymałości, obciążania przedmiotu lub człowieka, ćwiczenia ruchowego czy zabiegu. Wszystkie liczby są matematycznymi punktami bez jednostek fizycznych i nie mają zastosowania do realnych wartości. Przygotuj zeszyt; zarezerwuj około godziny i po własnym rozwiązaniu otwórz [klucz](58_1_praktyka_nachylenie_maksimum_pole_klucz.md) i [samotest](58_1_praktyka_nachylenie_maksimum_pole_samotest.md).

## Dlaczego „mocny” nie znaczy tego samego co „sztywny”?

W języku potocznym wiele cech materiałów określa się przymiotnikiem mocny. Mechanika rozróżnia między innymi sztywność, wytrzymałość oraz zdolność do pochłaniania energii przed zniszczeniem. W ogólnej teorii wykres naprężenie–odkształcenie zawiera różne rodzaje informacji. Nachylenie w określonym zakresie wiąże się z modułem sprężystości w przypadku liniowo sprężystym, maksymalne naprężenie z określoną miarą wytrzymałości, a całka do zniszczenia wiąże się z energią na jednostkę objętości. Właściwość całego przedmiotu nie musi być tożsama z właściwością materiału: geometria może wpływać na sztywność elementu. Zależności te są przedmiotem mechaniki materiałów oraz inżynierii, nie gotowymi regułami postępowania medycznego.

W naszym uproszczonym świecie plansz matematycznych oś pozioma to x, pionowa y. Wartości są niezależnymi liczbami z zadania. Łamaną łączącą podane punkty definiuje narrator; nie są to próbki mierzonego przebiegu, lecz pełny model odcinkowy pomiędzy wymienionymi węzłami. Dodatkowo zaznacza on umowny koniec zapisu. Nie jest to rzeczywiste zniszczenie jakiegokolwiek materiału. Jeżeli pełny model zaczyna się od (0,0), nachylenie początkowe liczymy tylko na pierwszym wskazanym odcinku. Nie wolno zastąpić go nachyleniem prostej łączącej skrajne punkty, o ile krzywa w środku od nich odbiega. W szczególności nie mówimy, że pierwsze nachylenie jest faktycznym modułem mechanicznym konkretnego materiału.

| Symbol | Pojęcie w ćwiczeniu | Co porównujemy? |
|---|---|---|
| S | początkowe nachylenie umownej krzywej | zmiana y względem zmiany x na pierwszym odcinku |
| M | maksimum y w podanym przebiegu | najwyższa wartość, niezależnie od punktu końcowego |
| P | pole pod całą zdefiniowaną łamaną | suma pól trapezów, nie tylko maksimum |
| G | granica porównania | osie, zakres, kompletność, rozróżnienie materiału i elementu |

Jeśli krzywa po maksimum opada, końcowa wartość y nie musi równać się M. W modelu każdy odcinek jest liniowy i wszystkie y są nieujemne. Pole jednego trapezu o szerokości b−a i rzędnych u oraz v wynosi (b−a)·(u+v)/2. Dla całego zapisu dodajemy pola wszystkich odcinków. To wyłącznie pole geometryczne; brak jednostek, zatem nie jest energią mechaniczną ani żadną ilością terapeutyczną. Użycie analogii do rozróżnienia energii i wytrzymałości nie oznacza, że każdy wykres o podobnym kształcie opisuje rzeczywisty proces fizyczny. Tę granicę należy jawnie zapisać.

Ważna jest też różnica między pojęciem sprężystości i samym nachyleniem. W modelu niektóre karty obejmują osobny przebieg powrotu, inne opisują wyłącznie jedną wybraną drogę. Z faktu, że pierwszy fragment jest prostoliniowy, nie wynika bez dodatkowego założenia, że po odwróceniu kierunku cała krzywa będzie odtworzona. Nie można też ze spotkania dwóch linii w tym samym końcowym punkcie automatycznie wnioskować o jednakowym przebiegu wszystkich odcinków. Właściwa lektura polega na porównywaniu właściwej cechy, a nie wspólnej etykiety lub jednego efektownego wykresu.

## Mapa pojęć

![Mapa S, M, P i G: nachylenie, maksimum, pole, porównywalność](../assets/58_1_praktyka_mapa_nachylenia.svg)

*Diagram własny. Krótki fragment początkowy, najwyższy punkt, całe pole pod łamaną i niepełny zapis ze znakiem zapytania. Wszystkie krzywe są modelami matematycznymi, bez jednostek.*

```mermaid
flowchart TD
 D["Zdefiniowane osie i pełna łamana"] --> S["S: pierwszy odcinek"]
 D --> M["M: maksimum"]
 D --> P["P: pole całkowite"]
 S --> G["G: ograniczenie porównania"]
 M --> G
 P --> G
```

Alternatywa: najpierw sprawdź osie i kompletność. Oddziel początkową zmianę y/x, najwyższy punkt oraz sumę pól trapezów. Wskaźniki mogą prowadzić do różnych uporządkowań modeli; nie wybieraj jednego „najlepszego” układu, jeśli nie określono celu porównania.

## Przykład rozwiązany 🧩

Model A: (0,0),(1,4),(2,0), koniec x=2. Model B: (0,0),(2,4),(4,0), koniec x=4. Obie kompletne łamane są trójkątami. W A pierwszy odcinek ma nachylenie S=4/1=4; w B S=4/2=2. W obu maksimum M=4. Pola A i B wynoszą odpowiednio 2·4/2=4 oraz 4·4/2=8.

Model A jest bardziej stromy na początku, ale oba modele osiągają taką samą wysokość. Model B ma większe pole dzięki dłuższemu zakresowi x. Końcowe y wynosi zero w każdym, co nie oznacza braku wcześniejszych zdarzeń ani braku pola. Kiedy ktoś opisuje A jako lepszy w każdej kategorii z powodu najwyższego nachylenia, myli trzy różne własności modelu geometrycznego. Dobre podsumowanie: „A ma wyższe S, oba mają takie samo M, B ma większe P. Porównanie dotyczy pełnych zakresów dwóch łamanych”. Nie da się na tej podstawie wybrać rzeczywistego materiału ani określić mechanicznego zachowania tkanek.

## Stacja 1. Trzy rankingi bez ogólnej wygranej

| Model | Kolejne punkty | Zakres |
|---|---|---|
| K | (0,0),(1,6),(2,0) | kompletny |
| L | (0,0),(2,6),(4,0) | kompletny |
| M | (0,0),(1,4),(3,4),(4,0) | kompletny |
| N | (0,0),(2,8),(3,0) | kompletny |

Dla każdej łamanej oblicz S, M, P. Rozpisz pola odcinkami, także gdy powtarza się ta sama wartość y. Następnie zapisz trzy osobne porządki malejące z zaznaczeniem remisów. Który model ma najwyższe nachylenie? Który najwyższe maksimum? Które pola są równe? Jeśli dwie karty mają identyczne pole, czy muszą mieć identyczny kształt i wysokość? Wybierz dwie karty i napisz krótki porównawczy komentarz bez słów „ogólnie najlepszy” albo „najmocniejszy”. Uzasadnij wybór kryteriów.

## Stacja 2. Maksimum nie zawsze jest punktem końcowym

W modelu A1 punkty wynoszą (0,0),(1,5),(2,7),(3,4),(4,2); w modelu A2 (0,0),(1,5),(2,5),(3,5),(4,2). Oba mają koniec x=4. Przepisz współrzędne i wyznacz S, M, P oraz oddzielnie y w końcowym punkcie. Czy S i y końcowe mogą być takie same przy odmiennych M i P? Kiedy redaktor pisze „modele są identyczne”, ponieważ oba kończą się na tym samym poziomie, podaj mu konkretne argumenty przeciw. Jak zmieniłaby się możliwość porównania, gdyby dostępne były tylko pierwsze i ostatnie punkty? Przyjmujemy, że nie wolno dopisywać brakujących węzłów i pełnej linii, jeśli narrator nie potwierdził przebiegu.

Zaproponuj dwa krótkie opisy: pierwszy wyłącznie dla sytuacji, kiedy znamy pełne łamane, drugi dla sytuacji, kiedy znamy jedynie punkty końcowe. Nie projektuj żadnych nowych pomiarów. Określ różnicę między konkretnym stwierdzeniem o wartości końcowej a wnioskiem o całym przebiegu.

## Stacja 3. Fragment i pełny zakres

Model R: (0,0),(1,4),(2,6),(3,2), koniec potwierdzony. Model Q: (0,0),(1,4),(2,6), dalszy zakres nieznany. Model W: (0,0),(1,3),(2,5),(3,2), koniec potwierdzony. Arkusz zawiera tylko podane informacje. Oblicz S i maksimum w widocznym zakresie każdego przebiegu. Podaj P do x=2, a dla pełnych modeli także P do x=3. Jak należy oznaczyć pełne maksimum i pełne pole Q? Czy punkt (2,6) jest potwierdzonym końcem Q? Czy identyczność pierwszych trzech punktów R i Q dowodzi identyczności pełnych wykresów? 

Redaktor nazywa Q przypadkiem o najmniejszym polu, zestawiając jego zapis do x=2 z pełnym R i W. Opracuj uczciwe porównanie fragmentu 0–2 dla wszystkich trzech modeli, a następnie osobne zestawienie pełnych pól R i W. Na końcu podaj uzasadnienie, dlaczego nie wolno wprowadzić do tabeli pełnego P dla Q jako 0 ani jako 7, mimo że obie liczby są łatwe do zapisania. Rozróżnij udokumentowane pole częściowe od pełnego pola.

## Stacja 4. Powrót to osobna informacja

Plansza V przedstawia odcinek od (0,0) do (2,6), a następnie osobny opis powrotu po tej samej linii do (0,0). Plansza Z zaczyna się tak samo, ale osobny powrót prowadzi od (2,6) do (1,0) po prostej. Oba modele są z góry zdefiniowanymi fikcyjnymi ścieżkami w płaszczyźnie. Nie interpretujemy ich jako przebiegów faktycznego obciążenia i nie obliczamy parametrów klinicznych.

Oblicz początkowe nachylenie oraz pole pod pierwszym odcinkiem obu plansz. Wyszczególnij punkty końcowe ścieżek powrotnych, a następnie pola pod tymi ścieżkami licząc ich szerokość geometryczną od mniejszego do większego x. Rozdziel pole pierwszej drogi i pole powrotu. Czy na obu planszach zachowano tę samą historię? Czy samo identyczne nachylenie pierwszej drogi wyznacza stan powrotny? Co oznacza w tym abstrakcyjnym modelu różnica punktów końcowych? Czy jej obecność jest dowodem rzeczywistego uszkodzenia? Uzasadnij, dlaczego nie można tego stwierdzić. Nie formułuj żadnych ocen sprawności ani bezpieczeństwa realnego materiału na podstawie tych kart.

## Stacja 5. Recenzja ogólnej etykiety

Przed tobą cztery twierdzenia katalogowe: „K jest najwytrzymalszy, bo ma najwyższe S”, „Q jest najsłabszy, bo pole jest najmniejsze”, „V i Z są takie same, bo pierwszy odcinek jest taki sam”, „N ma najwyższą energię, bo osiąga najwyższe M”. Korzystając z poprzednich stacji, zredaguj każde zdanie z zachowaniem konkretnej obserwacji i bez nieuprawnionego uogólnienia. Dla Q określ zakres x. Dla V i Z porównaj zarówno pierwszą, jak i drugą ścieżkę. Dla N sprawdź pełne pole z innymi kompletnymi modelami. 

Na końcu stwórz własną krótką metrykę wykresu z polami S, M, P, zakres i informacja o osobnym powrocie. Uzupełnij ją dla jednego kompletnego i jednego niepełnego zapisu. W tekście wytłumacz, co oznacza słowo „kompletny” w odniesieniu do modelu, a nie do rzeczywistego materiału. Czy dodanie spektakularnej grafiki może rozwiązać brak informacji? Podaj konkretną cechę dobrego diagramu: ma jasno wskazywać osie, zakres i granicę nieznanej części, zamiast tylko efektownie prezentować najwyższe wartości.

## Interaktywna powtórka i źródła

[H5P](../h5p/58_1_praktyka_mapa_nachylenia.h5p) przewiduje cztery odkrywane pola, cztery fazy, własną krótką animację i trzy pytania z feedbackiem. Pełny odpowiednik tekstowy to tabela S/M/P/G oraz przykład. Nie testowano renderu w Moodle.

- Penn State, [Polymers as Solids, MATSE 202](https://courses.ems.psu.edu/matse202/node/715), EN, rozróżnienie nachylenia, wytrzymałości i pola.
- Cornell University, [Strength versus Stiffness](https://courses.cit.cornell.edu/mclaskey/cee3710/stimulation3/strengthStiffness2018.html), EN, właściwość geometrycznego elementu a właściwości materiału.
- NPTEL, [Material Property Landscape, Basics of Materials Engineering](https://www.youtube.com/watch?v=RoTlt1unOMw), EN, Indie, data dzienna niepotwierdzona, publikacja około 2020 r.
- MIT OpenCourseWare, [Lecture 10 on Topic 8: Mechanical Properties](https://live.ocw.mit.edu/courses/3-071-amorphous-materials-spring-2025/resources/mit3_071s25_lec10_1080p_mp4/), EN, USA, kurs wiosna 2025, tylko kontekst pojęciowy.
- Prof. Arunasis Chakraborty, NPTEL IIT Guwahati, [Lec 2: Stress-Strain curve](https://www.youtube.com/watch?v=3ikp5i91zHk), EN, Indie, 16.07.2025, kontekst ogólnej lektury wykresów.

Metadane sprawdzono 27.12.2026; materiałów wideo nie oglądano. Nie potwierdzono swobodnej licencji wszystkich nagrań, nie kopiujemy obrazów, slajdów ani dźwięku. W tym zestawie dopasowane źródła są anglojęzyczne; nie dodajemy niezweryfikowanych linków. Nie wykorzystujemy opisanych w źródłach rzeczywistych badań ani parametrów — jedynie ogólne rozróżnienie pojęć.
