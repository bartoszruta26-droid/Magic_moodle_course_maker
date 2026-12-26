# 1.2 — Klucz prowadzącego: dwa drzewa, jedna mapa przestrzenna

## Zakres i kryteria

Oceniamy modelowanie i odczytywanie abstrakcyjnych reprezentacji anatomicznych na papierze. Klucz nie jest atlasem diagnostycznym, schematem prawdziwej anatomii indywidualnej ani instrukcją badań. Uczestnicy nie powinni dopasowywać abstrakcyjnych liter do rzeczywistych segmentów płuc ani próbować interpretacji obrazów pacjentów. Celem jest odróżnienie relacji topologicznych, obszarów przestrzennych, geometrycznej jednostki i ograniczeń dokumentu. Należy nagradzać odpowiedzi tekstowe, które zachowują relacje, nawet jeżeli nie zawierają rysunków. W zadaniach nie ma jednej obowiązkowej orientacji graficznej.

Przed omówieniem pozwól uczestnikowi odtworzyć własną legendę w dwóch zdaniach. Poproś o wskazanie znaczenia strzałki i linii pomocniczej w każdym modelu. Jeśli uczestnik użył koloru bez opisania znaczenia, zaproponuj dopisanie litery albo rodzaju linii, zamiast uznawać rysunek za błędny. Dzięki temu będzie można porównać pracę z odpowiedzią tekstową również w wersji monochromatycznej. Zwróć uwagę, czy odpowiedź zawiera zarówno poprawny wniosek, jak i warunek jego obowiązywania. Odróżnienie „w tym modelu” od „w każdej anatomii” jest kluczowe.

## ✅ Rozwiązanie 1. Drzewo D

Jedynym korzeniem jest D0. Osiem węzłów to D0, D1, D2, D3, D4, D5, D6, D7. Krawędzi jest siedem: D0–D1, D0–D2, D1–D3, D1–D4, D2–D5, D4–D6, D4–D7. Końce widoczne na modelu to D3, D5, D6 i D7, czyli cztery. Węzły o wspólnym bezpośrednim rodzicu występują w trzech parach: D1/D2, D3/D4, D6/D7. D5 jest jedynym przedstawionym potomkiem D2, więc na tym rysunku nie ma siostrzanego węzła. D3 oraz D6 mają wspólnego przodka D1, ale różnych bezpośrednich rodziców D1 i D4.

Ścieżki od korzenia do końców:
- D0, D1, D3;
- D0, D1, D4, D6;
- D0, D1, D4, D7;
- D0, D2, D5.

Dodatkowa litera D8 bez krawędzi nie należy do przedstawionego spójnego drzewa na mocy samego położenia. Można ją opisać jako odrębny znacznik o nieustalonej relacji. Nie można podać jej rodzica, choć autor modelu mógł zamierzać dodać kreskę w następnej wersji. Należy odróżniać dowód połączenia od przypuszczenia, które wynika ze wspólnej konwencji literowej.

Dwa przykładowe ograniczenia: graf nie koduje średnicy przewodu i długości odcinków, nie pokazuje też orientacji przestrzennej ani budowy ścian. Z jego końcowych węzłów nie wynika, czy przedstawiają jednostkę rzeczywiście końcową, czy granicę modelu. Uczestnik otrzymuje pełny punkt za każde inne prawdziwe ograniczenie, np. brak skali i brak informacji o sąsiadujących naczyniach. Nie należy jednak akceptować odpowiedzi, która próbuje oszacować opór lub wydolność na podstawie samych liter.

## ✅ Rozwiązanie 2. Dwie sieci i trzy obszary

| Obszar | P | N | Granice |
|---|---|---|---|
| A | P1 | N3 | G1 |
| B | P2 | N1 | G1, G2 |
| C | P3 | N2 | G2 |

Granica G1 występuje przy A i B, a G2 przy B i C. Ponieważ legenda wprost określa unikalną tożsamość każdego identyfikatora, istnieją dwa odrębne znaczniki granic, a nie cztery. Dwukrotne wystąpienie G1 w tabeli opisuje relację jednego znacznika z dwoma obszarami. Jeżeli autor nie określiłby, czy identyfikatory są globalne czy lokalne, sama powtarzalność nazwy nie wystarczyłaby do takiego wniosku. Dobre rozwiązanie może przeorganizować tabelę: osobne wiersze G1 i G2, kolumna „powiązane obszary”. Nie należy dodawać G1 do listy końcowych elementów sieci P albo N, ponieważ pełni inną funkcję reprezentacyjną.

P1 i N3 należą do obszaru A, jednak każdy element należy do własnej sieci. Nie podano żadnej krawędzi między nimi. Uczestnik nie powinien uważać, że symbol strzałki z diagramu lekcji automatycznie oznacza przepływ z jednej sieci do drugiej. W modelu istnieje relacja przynależności, która może być przedstawiona osobną linią kropkowaną, innym typem strzałki albo polem tabeli. Są to trzy sposoby zapisu tej samej informacji, o ile legenda nadaje im jednakowe znaczenie.

Dobre zdanie: „Wspólny obszar oznacza wspólną lokalizację w opisie przestrzennym, natomiast wspólny bezpośredni rodzic jest zależnością wewnątrz jednego drzewa wyrażoną listą krawędzi”. Nie wymagamy słowa „topologia”, lecz uczestnik ma rozumieć różnicę. Gdy w odpowiedzi pojawia się sugestia, że G1 jest osobnym przewodem, poproś o wskazanie zapisu, który by to potwierdzał. W tabeli go nie ma.

## ✅ Rozwiązanie 3. Geometria modelu

| Model | Poziom | Pole jednego koła, u² | Suma pól, u² |
|---|---|---:|---:|
| X | 0 | 16 pi | 16 pi |
| X | 1 | 9 pi | 18 pi |
| X | 2 | 4 pi | 16 pi |
| Y | 0 | 16 pi | 16 pi |
| Y | 1 | 4 pi | 12 pi |
| Y | 2 | 1 pi | 6 pi |

W modelu X między poziomem 0 i 1 pole jednego koła maleje z 16 pi do 9 pi, ale przy dwóch kołach suma rośnie z 16 pi do 18 pi. To dwa różne pytania o dwa różne zbiory: pojedynczy element i cały poziom. Na poziomie 2 X ma cztery koła o sumie 16 pi, Y sześć kół o sumie 6 pi. Większa liczba elementów nie zapewnia większej sumy, jeśli powierzchnia każdego elementu znacząco się różni. W żadnym z tych obliczeń nie występuje odniesienie do rzeczywistej anatomii, wartość referencyjna czy granica kliniczna.

Przykład dwóch różnych zestawów o tej samej sumie: jedno koło o promieniu 2 u ma pole 4 pi u²; cztery koła o promieniu 1 u mają również łączną powierzchnię 4 pi u². Zestawy mają różne liczby kół, różne pojedyncze pola, ale identyczną sumę. W innym poprawnym przykładzie uczestnik może wskazać poziom 0 i 2 modelu X. Nie musi wymyślać nowego zestawu, jeśli wyjaśni oba dostępne przykłady.

Pole przekroju modelu ma jednostkę u² i dotyczy płaskiego koła. Objętość miałaby trzeci wymiar i wymagałaby dodatkowej informacji geometrycznej. Powierzchnia wymiany gazowej odnosi się do innej, przestrzennej powierzchni granicznej; nie jest sumą przekrojów narysowanych kół. Nawet przy znajomości jednostek i liczby kół nie można wyznaczyć tych wielkości. Uczestnik, który mnoży sumę przez niepodaną długość, dopisuje założenie o geometrii. Jeśli chce przedstawić to jako hipotetyczny inny model, może to zrobić po wyraźnym oznaczeniu założenia, ale nie jest to rozwiązanie aktualnego zadania.

## ✅ Rozwiązanie 4. Widok a tożsamość

A jest po lewej stronie W1 i po prawej W2; C znajduje się po prawej stronie W1 i po lewej W2. B pozostaje w środku. W tym modelu oba widoki przedstawiają te same obszary. Zmieniło się położenie względem kartki, nie tożsamość obiektu. Nie wolno przenosić tej reguły automatycznie na nieopisany rysunek W3. W szczególności nie wiadomo, czy X odpowiada A, C, innemu obiektowi lub jest częścią innego modelu. Nie ma orientacji i tabeli odwzorowania identyfikatorów.

Neutralne pytanie: „Z jakiego punktu obserwacji przedstawiono W3 i którym obszarom A–C odpowiadają identyfikatory X–Z?”. Myląca legenda: „po lewej stronie znajduje się A” bez wskazania obrazu. Precyzyjniejsza: „A jest po lewej stronie kartki w widoku W1; w W2 to ten sam obszar po prawej”. To nadal dotyczy fikcyjnej mapy. Rzeczywista orientacja atlasów posiada własne konwencje, które należy odczytać z podpisów. Uczestnik może zamiast pojęcia „strona kartki” użyć terminu „współrzędna obrazu”, jeśli zaznaczy, że nie oznacza on automatycznie strony ciała.

## ✅ Rozwiązanie 5. Zakres kadru

M2 pokazuje trzy z czterech znanych obszarów, czyli 3/4 = 75% względem pełnego zbioru opisanego w M1. Wśród trzech obszarów objętych deklarowanym zakresem M2 pokazuje wszystkie trzy, czyli 100%. To dwa różne mianowniki. Wskaźnik 100% opisuje kompletność wewnątrz wybranego zakresu, a nie kompletność pełnej mapy. Dwa wyniki nie są sprzeczne. Z uwagi na znany powód braku D nie ma też podstaw do uznania go za nieistniejący. Brak w kadrze różni się od obserwacji w kadrze, w której autor modelu wyraźnie wskazałby pusty obszar.

Wzorcowe zdanie: „Drugi obraz obejmuje wyłącznie trzy z czterech znanych obszarów, dlatego jego pełna kompletność względem własnego kadru nie potwierdza pełnego odwzorowania modelu”. W razie pomyłki przygotuj cztery kartoniki A–D i przykryj ostatni kartką. Zapytaj, ile kartoników istnieje, ile widać i ile miało być widocznych w zadeklarowanym kadrze. Demonstracja nie ma żadnego zastosowania klinicznego poza pomocą w logicznym rozumieniu zakresu dokumentu.

## ✅ Rozwiązanie 6. Raport

P ma cztery węzły, trzy krawędzie, dwa końce P2 i P3. N również ma cztery węzły, trzy krawędzie, dwa końce N1 oraz N3. Ścieżka P0–P1–P3 składa się z dwóch krawędzi, a ścieżka N0–N2–N3 również z dwóch. Istnienie ścieżek wewnątrz sieci nie oznacza wspólnego rodzica elementów obu sieci. Obszar A zawiera P3 i N2, lecz brak zapisu krawędzi pomiędzy nimi. Obszar B zawiera P2 i N3. G jest jednym znanym znacznikiem granicy występującym przy obu obszarach w tabeli, a nie dwiema granicami. Drugi widok obejmuje jeden z dwóch znanych obszarów (50%). Nie wiadomo, jakie rzeczywiste struktury miałby reprezentować układ ani czy niepokazane elementy istnieją w pełniejszej wersji grafu.

Przykładowy raport: „W fikcyjnym modelu przedstawiono dwie odrębne sieci z czterema węzłami i trzema krawędziami każda. W obszarze A współwystępują P3 i N2, bez wykazanej krawędzi, natomiast w B P2 i N3. Wersja druga obejmuje jeden z dwóch obszarów znanych z pierwszej wersji. Nie potwierdzono żadnego połączenia między sieciami, ich skali, rzeczywistej geometrii, średnicy ani przepływu”. Dopuszczalny jest raport tabelaryczny, jeśli zachowuje wszystkie cztery pola.

## 📐 Rubryka, maksymalnie 12 punktów

| Stacja | 2 pkt | 1 pkt | 0 pkt |
|---|---|---|---|
| 1 | wszystkie liczby i ścieżki, granica modelu | jeden błąd, właściwe pojęcia | dopisuje brakujące krawędzie |
| 2 | rozróżnia sieci, obszar i unikalne granice | jeden niepełny zapis | traktuje wspólny obszar jako połączenie |
| 3 | wszystkie pola i jednostki, ograniczenia | poprawne pojęcia, błąd rachunku | przyjmuje liczbę kół za pole |
| 4 | obydwa widoki i nieustalone W3 | poprawna orientacja, niepełne pytanie | dopasowuje W3 według strony kartki |
| 5 | 75%, 100%, dwa mianowniki | jeden błąd, właściwa granica | brak kadru oznacza nieistnienie |
| 6 | poprawne ścieżki/liczby, ograniczenia | poprawny rdzeń z jednym brakiem | wymyśla relacje lub zastosowanie kliniczne |

Po porównaniu uczestnik może poprawić wynik w drugim arkuszu. Ocena dotyczy wyłącznie tej pracowni. Nie jest potwierdzeniem uprawnień, kompetencji klinicznych ani znajomości pełnej anatomii człowieka. Bank 12 pytań jest niezależnym komponentem utrwalającym.

## 🌍 Źródła i materiały uzupełniające

- OpenStax, Rice University, *Anatomy and Physiology*, [22.1 Organs and Structures of the Respiratory System](https://openstax.org/books/anatomy-and-physiology/pages/22-1-organs-and-structures-of-the-respiratory-system) — źródło opisów stref i budowy dróg.
- OpenStax, Rice University, [22.2 The Lungs](https://openstax.org/books/anatomy-and-physiology/pages/22-2-the-lungs) — odrębne pojęcia opłucnej, krążenia i struktur płucnych. Ilustracji nie kopiowano; wszystkie modele w ćwiczeniu są oryginalne.

Publiczne multimedia do omówienia wyłącznie zależności anatomii, bez odtwarzania procedur:

1. [Respiratory System. Histology](https://www.youtube.com/watch?v=upKaIGKJpDw), dr Nataliya Mar'enko i prof. Oleksandr Stepanenko, Kharkiv National Medical University, Ukraina, 21.04.2020; opis angielski, język audio niezweryfikowany. Porównaj, dlaczego hierarchia oskrzeli na przekroju histologicznym wymaga innej skali niż prosta mapa rozgałęzień.
2. [Respiratory - Bronchial Tree](https://www.youtube.com/watch?v=QguaVqOKHek), BlueLink Anatomy, dr Glenn Fox, University of Michigan, USA, 23.07.2020, opis angielski. Pytanie: jaki rodzaj relacji przedstawia mapa drzewa?
3. [Respiratory - Pleurae and Lungs](https://www.youtube.com/watch?v=Xse1GIS6S34), BlueLink Anatomy, dr Glenn Fox, University of Michigan, USA, 23.07.2020, opis angielski. Pytanie: czym różni się powierzchnia graniczna od odcinka rozgałęzienia?

Metadane odsyłaczy zweryfikowano 26.12.2026. Pełnego odtwarzania, dostępności napisów, licencji redystrybucji i dostępności regionalnej nie potwierdzano. Korzystanie ogranicza się do odsyłaczy u wydawców; nie kopiujemy filmów, muzyki, transkryptów czy obrazów.

## 🎬 H5P

[Pakiet czterech pól](../../h5p/1_2_ocena_dwa_drzewa.h5p) zawiera mapę z punktami opisującymi sieć P, sieć N, wspólny obszar i granicę widoku; cztery stopniowo odsłaniane plansze, oryginalną animację bez dźwięku oraz trzy pytania z informacją zwrotną. Wariant tekstowy w materiale uczestnika jest równoważny dla oceny. Pakiet deklaruje biblioteki kompatybilnego szablonu lokalnego, nie zawiera instalacji tych bibliotek. Nie przeprowadzono importu, testu renderowania ani obsługi klawiaturą w Moodle; pozostają do pilotażu.
