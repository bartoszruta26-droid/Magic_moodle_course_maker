# ✅ Klucz i rubryka: 3.5 uproszczone rzuty

Wszystkie liczby są umownymi wysokościami stosów papierowych sześcianów. F to maksima kolumn, S maksima wierszy, T binarny obrys, N całkowita liczba kostek. Nie są to dane medyczne.

## Stacja 1

**a.** F=(3,2,1): pierwsza kolumna ma 1 i 3, druga 2 i 1, trzecia 0 i 1. Największe w nich to odpowiednio 3,2,1. Suma kolumny nie jest jej maksymalną wysokością. Na uproszczonym widoku stos niższy może być niewidoczny jako oddzielna wysokość.

**b.** S=(2,3). W y1 największa wartość to 2, w y2 to 3. F ma trzy składowe, bo są trzy kolumny; S ma dwie, bo są dwa wiersze. Wektory opisują różne kierunki tej samej siatki. W przypadku prostokątnej planszy nie należy oczekiwać od nich jednakowej długości.

**c.** T=(1,1,0)/(1,1,1), pięć zajętych pól. N=1+2+0+3+1+1=8. Stos wysokości 2 w y1,x2 dodaje jedną kostkę poza liczbą zajętych pól, stos wysokości 3 w y2,x1 dodaje dwie. Pięć pól plus trzy dodatkowe kostki to osiem.

**d.** Suma F=3+2+1=6, N=8. W każdej kolumnie maksimum nie sumuje wszystkich stosów, więc część ich zawartości pomija. Przykładowy podpis: „F: maksymalne wysokości kolumn x1–x3 na planszy C, nie liczba wszystkich kostek”. Czytelnik może odtworzyć przyjętą definicję.

## Stacja 2

**a.** D1: F=(3,2), S=(3,2), T=(1,1)/(0,1), N=6. D2: F=(3,2), S=(3,2), T=(1,0)/(1,1), N=6. Są jednakowe w F, S, N oraz mają trzy zajęte pola T; różni się położenie tych pól.

**b.** F i S są takie same, więc w obrębie zdefiniowanych zarysów nie odróżniają D1 i D2. Dodatkowy T rozróżnia ich zajęte pola, a H podaje pełne wysokości. Nie jest to dowód, że wszystkie pary widoków są nierozstrzygające; pokazaliśmy dwie konkretne bryły nierozróżnialne na podstawie podanych informacji.

**c.** Oba N=6. W D1 pole o wysokości 1 to y1,x2; w D2 y2,x1. Liczba kostek nie zawiera adresu pola. Nawet przy równych sumach i równym łącznym obrysze liczonym jako liczba zajętych pól ich układ może być inny. Dlatego nie wolno utożsamiać sumy lub liczby pól z pełną geometrią.

**d.** „D1 i D2 mają jednakowe maksima F=(3,2), S=(3,2) i N=6. Różnią się rozmieszczeniem zajętych pól w binarnym T, który zachowuje tylko obecność co najmniej jednej kostki”. Zdanie zawiera zarówno wspólną własność, jak i konkretną różnicę, bez wnioskowania o przyczynach.

## Stacja 3

**a.** E1: F=(2,2), S=(2,2). E2: tak samo. W każdej kolumnie i każdym wierszu jest co najmniej jeden stos wysokości 2, stąd jednakowe maksima. Nie oznacza to, że każdy stos ma wysokość 2.

**b.** T dla obu=(1,1)/(1,1), bo wszystkie pola są zajęte. E1 N=7, E2 N=6. T nie rozróżnia stosów wysokości jeden i dwa; F/S zachowują wyłącznie maksima. Te cztery liczności H sumują się do różnych N mimo równych uproszczonych widoków.

**c.** E3=(2,2)/(2,2). F=(2,2), S=(2,2), T=(1,1)/(1,1), N=8. Jest to trzeci model zgodny z trzema opisami, ale o innej liczbie kostek. Mamy zatem jawny zbiór trzech odmiennych H dających identyczne uproszczone widoki.

**d.** „E1, E2 i E3 mają identyczne F,S,T, ale N odpowiednio 7,6,8 i różne mapy H. Z samych naszych obrysów nie można jednoznacznie odtworzyć H”. Ograniczenie dotyczy zadanej reprezentacji bez linii ukrytych, wymiarów i innych cech. Nie dowodzi, że profesjonalny kompletny rysunek techniczny nie może dostarczyć potrzebnych informacji.

## Stacja 4

**a.** Znane wysokości 2,1,1, suma 4. Pełne N nieznane. F pierwsza składowa max(2,1)=2; druga zależy od max(?,1). S pierwsza składowa max(2,?)=2 dla wszystkich trzech dozwolonych wartości, druga max(1,1)=1. Zatem S jest jednoznaczne w tym zamkniętym zbiorze możliwości. Znajomość możliwego zakresu ? jest istotnym założeniem.

**b.**

| Wariant | F | S | T | N |
|---|---|---|---|---:|
| U-0 | (2,1) | (2,1) | (1,0)/(1,1) | 4 |
| U-1 | (2,1) | (2,1) | (1,1)/(1,1) | 5 |
| U-2 | (2,2) | (2,1) | (1,1)/(1,1) | 6 |

Wspólne: F pierwsza składowa oraz całe S. Różne: druga składowa F w U-2, T pole y1,x2 w U-0, N w każdym wariancie. Nie sumujemy wariantów; odnoszą się do tego samego nieznanego pola.

**c.** F=(2,2) wskazuje U-2, jeśli podpis prawdziwie dotyczy U, obowiązuje nasza definicja maksimum i rozważamy jedynie trzy dozwolone wartości. F=(2,1) nie odróżnia U-0 od U-1. Przykład pokazuje zarówno możliwość wnioskowania z dodatkowej informacji, jak i granicę tej inferencji. Gdy brak podpisu F, nie wybieramy wysokości tylko dlatego, że jeden z wariantów wydaje się naturalny.

**d.** „Mapa U zawiera trzy odczytane wysokości, suma znanej części cztery; pole y1,x2 pozostaje nieodczytane. Przy zadanych wartościach 0,1,2 N może wynieść 4–6, a S=(2,1); druga składowa F i zajętość T tego pola zależą od nieznanej wysokości. Trzy warianty są hipotetyczne”. To zakres zagadki, nie rzeczywista obserwacja człowieka.

## Stacja 5

**a.** F=(2,2,1), S=(2,2). Odwrócone F=(1,2,2), S=(2,2). Przepisanie S nie ujawnia różnicy ze względu na symetrię wartości; nie oznacza to, że orientacja jest nieważna. W F kolejność zmienia wygląd wektora.

**b.** T=(1,1,0)/(1,0,1). Odbicie kolumn daje (0,1,1)/(1,0,1). Jeśli zachowamy podpis x1–x3, jest to inny opis położeń. Jeżeli chcemy przedstawić ten sam model od przeciwnej strony, trzeba zaznaczyć, że kolumny czyta się odpowiednio x3,x2,x1. Nie dopisujemy wniosku o zmianie fizycznej.

**c.** N=1+2+0+2+0+1=6. Lustrzana H=(0,2,1)/(1,0,2) ma również N=6, ponieważ zmieniono kolejność pól bez zmiany ich wartości. Sekwencja F jest zależna od uporządkowania kolumn, suma N nie jest. W naszych przykładach operacja dotyczy papierowych tabel, nie człowieka.

**d.** „V: F oznacza maksimum kolumn x1–x3, S maksimum wierszy y1–y2, T zajętość 0/1, układ osi zgodnie z podpisem. F=(2,2,1), S=(2,2), T=(1,1,0)/(1,0,1). Całkowita liczba kostek N=6 według H. Z uproszczonych widoków nie wynika automatycznie pełna mapa H ani historia obiektu”. To precyzyjny opis bez nieuzasadnionej interpretacji.

## 🪞 Rubryka samorefleksji

| Kompetencja | Potrafię sam | Wracam do |
|---|---|---|
| Maksima i suma | Rozróżniam F/S od N | Stacja 1 |
| Obrys | Zachowuję położenia pól T | Stacja 2 |
| Niejednoznaczność | Daję konkretny kontrprzykład różnych H | Stacja 3 |
| Brak danych | Jawnie rozdzielam ?, zero i hipotezę | Stacja 4 |
| Orientacja | Podpisuję kolejność osi i jej odwrócenie | Stacja 5 |

Powtórka: samodzielnie ułóż nową prostokątną tabelę H z dwoma wierszami i trzema kolumnami o wysokościach od 0 do 2. Oblicz trzy uproszczone widoki, oddzielną N i przepisz F w odwróconej kolejności. Zaproponuj podpis, który rozróżnia nowe położenie osi od rzeczywistego przemieszczenia kostek. Jeśli chcesz, poproś kolegę o odtworzenie przykładu z Twoich zapisów; używaj tylko sztucznych siatek, nie obrazów ciała. Kryterium poprawy to precyzyjne opisanie konwencji i jej ograniczeń, nie tempo wykonania ani kwalifikacje zawodowe.

Źródła: [ZPE, rzut prostokątny](https://zpe.gov.pl/a/przeczytaj/DnZIY2FkT), [NRICH, Building With Cubes](https://nrich.maths.org/problems/building-cubes). Materiały multimedialne opisano w instrukcji. Klucz nie jest bankiem ocen.
