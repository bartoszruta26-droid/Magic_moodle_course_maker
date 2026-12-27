# 12.9 🗺️ Pracownia formująca: rozdzielczość map, przecinanie granic i zmiana jednostki przestrzennej

**Powiązanie:** moduł 12.9 – zanieczyszczenia środowiskowe i zaburzenia hormonalne. Niezależne ćwiczenie nieoceniane, bez progu zaliczenia, rozwijające umiejętność krytycznego odczytu informacji przestrzennej. Cel nie dotyczy oceny środowiska rzeczywistego ani ryzyka zdrowotnego.

> Wszystkie mapy są abstrakcyjnymi siatkami mozaiki wystawowej. Liczby oznaczają umowne żetony koloru albo kategorie figur, nie stężenia, dawki, zanieczyszczenia, narażenie człowieka, wyniki medyczne lub progi bezpieczeństwa. Nie pobieramy danych geograficznych, nie wykonujemy pomiarów, żadnych procedur ani analizy realnych miejsc. Nie interpretujemy wyniku klinicznie i nie wyprowadzamy zaleceń. 

**Czas:** 155 minut, w tym 115 minut praktyki. Materiały: czysta kartka lub dokument tekstowy, opcjonalny ołówek. Wszystkie zadania można wykonać poprzez zapis współrzędnych i tabel bez rysowania mapy.

## 🎯 Efekty samodzielnej pracy

- Rozróżnienie rastrowej komórki modelu, punktu i obszaru o granicy.
- Wyjaśnienie, dlaczego przesunięcie siatki lub zmiana sposobu agregacji wpływają na widoczność szczegółu.
- Obliczenie pola przecięcia dwóch abstrakcyjnych obszarów i odróżnienie go od liczby przecinanych komórek.
- Rozróżnienie średniej przestrzennej od etykiety oryginalnie przypisanej komórce i od przybliżenia przyjmującego jednolity rozkład.
- Wykrycie sytuacji, w której piękniejsza albo większa grafika nie dostarcza nowych danych.
- Sformułowanie etykiety mapy z zakresem, definicją wartości, regułą podziału i konkretnym ograniczeniem.

## 📘 Teoria: reprezentacja przestrzenna

Dane przestrzenne mają określone położenie, geometrię i przypisane właściwości. W podejściu wektorowym różne obiekty można reprezentować przez punkty, linie i obszary opisane granicami. Raster jest regularnym układem komórek, każdej z przypisaną wartością. Dokumentacja QGIS przedstawia rozdzielczość przestrzenną w kategoriach wielkości komórki. To ważne rozróżnienie w nauce czytania map: komórka nie jest punktem, a jej wartość nie dostarcza automatycznie informacji o wszystkich mniejszych fragmentach wewnątrz niej. W tym zadaniu pracujemy jedynie z prostą siatką na płaszczyźnie, nie z rzeczywistymi odwzorowaniami geograficznymi.

W modelu mamy trzy odmienne znaczenia wartości. Pierwsze to kategoria, na przykład wzór „kropki” lub „paski”. Nie ma sensu arytmetycznie uśredniać samych nazw tych kategorii. Możemy natomiast obliczać udział pól oznaczonych określoną kategorią. Drugie znaczenie to liczba żetonów przypisana całej komórce. Gdy połączymy rozłączne komórki, sumujemy liczby. Trzecie to wartość średnia lub umowna gęstość, odniesiona do powierzchni. Nie sumujemy jej tak, jak sumy materiału, lecz stosujemy odpowiednie wagi. Przed każdym rachunkiem sprawdzamy typ wartości, definicję jednostki i zakres obszaru.

Wyobraź sobie dwie siatki: jedna ma komórki o boku jednej jednostki rysunkowej, druga dwie jednostki. Większa komórka może zawierać cztery mniejsze, jeśli granice obu siatek są wyrównane. Jeśli przesuniemy początek którejś siatki, większa komórka może przecinać fragmenty innych mniejszych komórek. Równa nominalna powierzchnia nie pozwala wtedy uznać, że obejmuje tę samą mozaikę. W szczególności nie wystarczy wiedzieć, że dwie siatki mają ten sam rozmiar komórki, aby dowieść tożsamości ich położenia. Trzeba jeszcze znać położenie początku i kierunki osi. To ćwiczenie wprowadza te różnice na prostych prostokątach, bez korzystania z programów GIS i rzeczywistych współrzędnych.

Granica obszaru może przecinać komórkę. Wówczas mamy kilka sposobów opisu. Możemy policzyć liczbę komórek, których wnętrze przecina region, policzyć komórki w całości należące do regionu albo obliczyć rzeczywiste pole przecięcia. To odrębne wielkości. Jeżeli obszar przecina cztery komórki o powierzchni jednostkowej, jego własne pole może wynosić znacznie mniej niż cztery. Jeżeli znamy tylko liczbę żetonów w całej komórce i pole jej części objętej regionem, nie wiemy, ile żetonów znajduje się w tej części. Z proporcji pola można wyprowadzić wartość modelową wyłącznie po dodaniu założenia o idealnie jednolitej gęstości. Dla dyskretnych żetonów takie przybliżenie nie musi nawet odpowiadać możliwej całkowitej liczbie rzeczywistych znaczników w konkretnym fragmencie. W opisie należy odróżnić zakres możliwych wartości od wyniku przyjętego modelu.

W tej pracowni nie interpretujemy różnic między siatkami jako ekspozycji czy zagrożenia. Informacja przestrzenna jest wstępem do świadomego rozumienia map edukacyjnych, a nie podstawą decyzji dotyczących zdrowia.

## 🖼️ Cztery warstwy

![Autorski diagram: cztery komórki o boku jeden, granica środkowego prostokąta, udział powierzchni i powiększenie bez nowych danych.](../assets/12_9_praktyka_raster_granica_przeciecie.svg)

Tekstowy odpowiednik: w siatce 2 na 2 każdy kwadrat ma pole 1. Prostokąt od x=0,5 do 1,5 i od y=0,5 do 1,5 zajmuje pole 1, a przecina wszystkie cztery komórki, po 1/4 w każdej. Powiększenie wydruku nie dostarcza dodatkowych danych o rozkładzie wewnątrz komórki.

```mermaid
flowchart TD
 A["📐 Początek siatki i rozmiar komórki"] --> B["🧩 Typ wartości i jej jednostka"]
 B --> C["✂️ Przecięcie granicy i komórki"]
 C --> D["🔎 Agregacja lub jawne założenie"]
 D --> E["📝 Etykieta z zakresem i ograniczeniem"]
```

Alternatywa: najpierw ustal geometrię siatki, potem typ znaczenia wartości, oblicz pola przecięcia, ustal czy potrzebne jest założenie agregacyjne, a na końcu podpisz zakres wyniku.

[H5P cztery warstwy mapy](../h5p/12_9_praktyka_cztery_warstwy_rastra.h5p) zawiera mapę z punktami, cztery fazy do przewijania, opcjonalną jednokrotną animację i trzy pytania z feedbackiem. Treść tekstowa umożliwia wykonanie ćwiczenia bez animacji i bez myszy. Pakiet sprawdzony statycznie, nie w działającym Moodle.

## 🔎 Rozwiązany przykład

Mamy kwadratową planszę od 0 do 2 na obu osiach. Dzielimy ją na cztery komórki jednostkowe: A obejmuje x od 0 do 1, y od 0 do 1, B x od 1 do 2 i y od 0 do 1, C x od 0 do 1 i y od 1 do 2, D x od 1 do 2, y od 1 do 2. Granice wspólne mają pole zero. Liczby w komórkach to A=2, B=6, C=4 i D=8 żetonów (umowne znaczniki).

| Komórka | liczba żetonów | pole | udział wewnątrz regionu R |
|---|---:|---:|---:|
| A | 2 | 1 | 1/4 |
| B | 6 | 1 | 1/4 |
| C | 4 | 1 | 1/4 |
| D | 8 | 1 | 1/4 |

Region R ma x od 0,5 do 1,5 i y od 0,5 do 1,5. Pole R=1. Każda komórka przecina się z wnętrzem R na kwadracie o bokach 1/2, zatem pole przecięcia każdego wynosi 1/4. Rzeczywista liczba żetonów w R nie jest znana. Wiadomo, że w całej planszy jest 20. Można umieścić wszystkie znaczniki w częściach poza R, albo wszystkie wewnątrz R, jeżeli model nie zawiera dodatkowego ograniczenia pojemności. Oba skrajne warianty są możliwe. Modelowo przy założeniu jednolitej gęstości każdej komórki otrzymamy (2+6+4+8)/4=5 przypisanych jednostek. To wartość wynikająca z założonej reguły proporcjonalnej, nie odczyt rzeczywistego rozmieszczenia cząstek. Nie należy jej nazywać liczbą potwierdzonych obiektów w R.

Uczciwy podpis: „R obejmuje pole 1 z 4 jednostek kwadratowych planszy, przecina cztery komórki. Przy umownym równomiernym rozłożeniu liczebności w każdej komórce wartość proporcjonalna dla R wynosi 5; szczegółowego rozmieszczenia nie podano”.

## 🧩 Stacja 1 — geometria przecięcia (20 min)

Otrzymujesz siatkę 3 na 2. Współrzędne kolumn: A od 0 do 1, B od 1 do 2, C od 2 do 3. Rząd dolny 1 obejmuje y od 0 do 1, górny 2 obejmuje y od 1 do 2. Każda komórka ma pole 1. Region U obejmuje x od 0,25 do 2,25, y od 0,5 do 1,5. Ustal pole U, pole przecięć z każdą komórką oraz liczbę komórek o przecięciu dodatniego pola. Zwróć uwagę, że dotknięcie samej krawędzi nie daje dodatniego pola. Sprawdź, czy suma pól przecięć odpowiada polu U.

Zapisz w tabeli trzy odrębne wartości: liczba przeciętych komórek, pole U, liczba komórek w całości wewnątrz U. Nie zamieniaj jednej na drugą. Wymyśl obszar V o takim samym polu co U, który obejmuje w całości dwie komórki, i zapisz jego współrzędne. Porównaj liczbę przeciętych komórek U i V. Przygotuj zdanie ilustrujące, dlaczego liczba kontaktów z komórkami nie jest dobrym odpowiednikiem powierzchni, jeżeli obszary nie pokrywają się z granicami siatki.

## 🧩 Stacja 2 — liczebności i proporcjonalne oszacowanie (25 min)

Rozmieszczenia wewnątrz komórek nie znamy. Podano tylko sumy:

| rząd | A | B | C |
|---|---:|---:|---:|
| 2 | 2 | 4 | 8 |
| 1 | 6 | 10 | 2 |

Oblicz łączną liczbę żetonów w planszy. Korzystając z pól przecięć U ze stacji 1, wyznacz proporcjonalną wartość dla U przy założeniu, że każda komórka rozkłada swój licznik równomiernie. Zapisz poszczególne iloczyny: wartość komórki razy udział pola tej komórki znajdujący się wewnątrz U. Nie zaokrąglaj pojedynczych składników; suma stanowi modelowe oszacowanie.

Następnie załóż, że reguły gry pozwalają rozmieścić dowolną liczbę żetonów w każdym fragmencie komórki. Jaką najmniejszą i największą rzeczywistą liczbę symboli w U można uzyskać, pozostawiając sumy komórek niezmienione? Wyjaśnij różnicę między takim zakresem a proporcjonalną wartością. Jeżeli wybierzesz jedną konkretną liczbę odpowiadającą proporcjonalnemu obliczeniu, czy jest ona potwierdzona? Nie przedstawiaj przybliżenia jako zaobserwowanego stanu. Wymyśl dwa różne warianty rozmieszczenia żetonów w A1, które zachowują 6 w całej komórce, lecz dają odmienną liczbę w U.

## 🧩 Stacja 3 — granice przesuniętej siatki (25 min)

Na pasku od x=0 do 6, o wysokości jednej jednostki, znajduje się sześć komórek o boku 1. Ich liczby to od lewej 0, 6, 0, 6, 0, 6. Siatka P grupuje je kolejno parami, każda nowa komórka obejmuje dwie stare. Siatka Q jest przesunięta o 1 w prawo. W obrębie tego samego paska Q ma pierwszą przyciętą komórkę od 0 do 1, potem pełne od 1 do 3 i od 3 do 5, ostatnią przyciętą od 5 do 6.

Oblicz sumy w nowych komórkach P i Q, ich rzeczywiste pola i średnie na jednostkę pola. Ustal, czy suma dla całego paska zmieniła się. Porównaj wygląd skrajnych komórek Q z wnętrzem. Dlaczego nie wolno podzielić ich liczebności przez 2, skoro nominalnie pełna komórka Q ma pole 2? Wskaż wartość faktycznego mianownika. Zapisz w opisie, gdzie znajduje się granica całego paska i jak potraktowano komórki brzegowe.

Następnie zastąp oryginalny ciąg innym, o tej samej sumie w każdej parze P. Podaj jedną propozycję i sprawdź, czy jej Q ma te same sumy co pierwotna Q. Zastanów się, jak zakres grupowania wpływa na zdolność odróżnienia różnych mozaik. Nie trzeba dowodzić, że taka zależność wystąpi w każdej realnej mapie.

## 🧩 Stacja 4 — kategorie i granica obszaru (20 min)

W siatce 2 na 2 komórki A i D mają kategorię „kropki”, B i C „paski”. Region R ze wstępnego przykładu przecina każdą komórkę na 1/4 pola. Jeżeli każda komórka ma jednolitą kategorię w całej swojej objętej siatką powierzchni, oblicz pole kategorii kropki i paski w R oraz ich udziały. Pokaż, że nie uśredniamy nazw kategorii. W drugiej wersji mapy etykiety wskazują jedynie kategorię dominującą w danej komórce, a nie kategorię jednolitą; nie podano rozkładu ani definicji dominacji. Czy można wtedy zachować taki sam dokładny wynik? Wyjaśnij, które założenie się zmieniło.

Projektant grupuje A,B,C,D w jedną większą komórkę. W pierwszej wersji obie kategorie zajmują jednakowe pole. Zaproponuj zapis, który uczciwie zachowuje remis, zamiast arbitralnego przypisywania jednej kategorii do całej komórki. W drugiej wersji nie znamy rzeczywistego udziału powierzchniowego. Zapisz dwie alternatywy etykiety tak, żeby odróżnić ustalony remis powierzchniowy w pierwszej wersji od braku danych w drugiej. Nie sugeruj, że brak danych oznacza jedną z kategorii.

## 🧩 Stacja 5 — powiększenie, duplikacja, nowa informacja (25 min)

Mapę M tworzy siatka 2 na 2 z czterema wartościami 1,3,5,7. Rysunek powiększa się trzykrotnie w obu osiach. Wersja A zachowuje cztery logiczne komórki i zmienia jedynie wymiary grafiki. W B każdą logiczną komórkę dzieli na dziewięć podkomórek, w każdej zapisuje wartość pierwotnej komórki; legenda nie mówi, czy wartość oznacza sumę, czy średnią. W C redaktor podaje, że podkomórki przejęły udział równy jednej dziewiątej sumy oryginalnej komórki. Zapisz, ile komórek logicznych i jaka suma liczb znajduje się w każdej wersji. Odróżnij przypadek, w którym wartość jest sumą, od przypadku, w którym jest średnią na jednostkę pola. Przy średnich określ, czy liczenie zwykłej sumy ma sens dla całości.

Zaproponuj podpis A, B i C, nie udając nowej obserwacji małych pól. W B zadanie nie daje prawa rozstrzygnięcia interpretacji liczby; opisz obie możliwości. W C wartość wyprowadzono przez podział, a nie pozyskano niezależne dane. Własny przykład końcowy: zaprojektuj układ dziewięciu podkomórek o tej samej sumie co jedna z pierwotnych komórek, ale nierównomiernym rozmieszczeniu. Wyjaśnij, dlaczego wcześniejszy widok nie pozwalał odtworzyć tego układu.

## 📚 Źródła i materiały

Podstawy terminologii: [QGIS Gentle GIS Introduction: Raster Data](https://docs.qgis.org/3.10/en/docs/gentle_gis_introduction/raster_data.html), [QGIS: Exploring Data Formats and Fields](https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/supported_data.html), [ZPE: Analiza danych z użyciem narzędzi GIS](https://zpe.gov.pl/a/przeczytaj/DlCz8V0Af). Nie wykorzystujemy zewnętrznych map, baz geograficznych, danych o narażeniu ani instrukcji analizy realnego terenu.

Multimedia, publiczne metadane sprawdzone 27.12.2026, bez odtwarzania i bez kopiowania grafik lub filmów:
- [Raster data model in GIS (theory)](https://www.youtube.com/watch?v=-7R2NEB8mnc), Hans van der Kwast, IHE Delft, NL/EN, 05.03.2019; licencja niepotwierdzona.
- [Learn GIS – QGIS Full Course for Beginners](https://www.youtube.com/watch?v=SovdBaus7pM), EN, około 2024 r., autor kanału i licencja niepotwierdzone; wyłącznie ogólny kontekst reprezentacji rastra, nie zadanie instalacji programu.
- [ZPE – Analiza mapy GIS, film samouczek](https://zpe.gov.pl/a/sprawdz-sie/DypmRgQwI), PL, data i licencja filmu nieustalone.
- [GIS File Formats and Good Practice](https://www.youtube.com/watch?v=kggwFZHXCl4), Hans van der Kwast, IHE Delft, NL/EN, 08.11.2019, licencja niepotwierdzona; wyłącznie kontekst formatów.

## 🔁 Samosprawdzenie

[Klucz i rubryka samooceny](12_9_praktyka_raster_granica_przeciecie_klucz.md), [12 pytań GIFT z feedbackiem](12_9_praktyka_raster_granica_przeciecie.gift), nieoceniane, bez progu i importu.
