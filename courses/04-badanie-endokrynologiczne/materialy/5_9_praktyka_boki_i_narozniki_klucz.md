# 5.9. Boki i narożniki – klucz formujący

Klucz dotyczy [papierowego ćwiczenia](5_9_praktyka_boki_i_narozniki.md). Nie stosujemy go do analizy obrazów medycznych, osób ani urządzeń. Odpowiedzi można oznaczać literami lub współrzędnymi zgodnymi z treścią zadania. Nie ma punktów, testu kompetencji klinicznych ani progu zaliczenia.

## 1. Przekątna i łamana
Mozaika A zawiera trzy X: (1,1), (2,2), (3,3). W czterosąsiedztwie żadna para nie dzieli boku. Są trzy składowe jednoelementowe. W ośmiosąsiedztwie pierwszy znak dzieli narożnik ze środkowym, środkowy z ostatnim. Wszystkie trzy należą więc do jednej składowej. Nie ma potrzeby bezpośredniego sąsiedztwa między (1,1) i (3,3), aby zachodziła spójność. Istnienie środkowego pola zapewnia łańcuch przy regule ośmiu sąsiadów.

W B występują cztery X: (1,1), (1,2), (2,2), (3,2). W czterosąsiedztwie ciąg (1,1) → (1,2) → (2,2) → (3,2) korzysta wyłącznie ze wspólnych boków kolejnych sąsiadów. Pierwsze i ostatnie pole nie są bezpośrednimi sąsiadami, jednak ciąg wykazuje spójność. W ośmiosąsiedztwie ten sam ciąg nadal obowiązuje, choć pojawiają się dodatkowe dopuszczalne styki. Obie reguły wyznaczają tu jedną składową. Mamy więc trzy pola X w A i cztery w B, lecz przy czterech sąsiadach liczby składowych to odpowiednio trzy i jedna. Większa liczba pól nie musi oznaczać większej liczby składowych.

Przy ośmiu sąsiadach obie mozaiki mają po jednej składowej. Nie oznacza to identycznej struktury: w B istnieje ciąg przez wspólne boki wszystkich pól, a w A żadne dwa X nie dzielą boku. Porównanie pojedynczej liczby składowych nie zachowuje wszystkich informacji o kształcie układu. Uczestnik, który zauważył ten problem i opisał regułę, rozumie różnicę między właściwością składowej i tożsamością wzoru.

## 2. Wzór i tło
| Reguły dla X i kropek | Składowe X | Składowe kropek |
|---|---:|---:|
| 4,4 | 2 | 2 |
| 8,8 | 1 | 1 |
| 4,8 | 2 | 1 |
| 8,4 | 1 | 2 |

W planszy dwa na dwa pola X zajmują (1,1) i (2,2). Kropki zajmują (1,2) i (2,1). Każda para styka się narożnikiem. Przy regule czterech sąsiadów brak połączenia dla obu par, ponieważ żadne dwa pola tego samego rodzaju nie dzielą boku. Przy regule ośmiu sąsiadów możliwość przejścia po skosie istnieje w obu parach. Przy regułach komplementarnych uznaje się spójność narożną jednego rodzaju znaku, ale nie drugiego. To efekt jawnie wybranej konwencji, a nie zmiana mozaiki.

Notatka pierwsza: „Na planszy C wzór ma dwie składowe przy czterosąsiedztwie, natomiast tło ma jedną przy ośmiosąsiedztwie”. Notatka druga: „Przy ośmiosąsiedztwie wzoru i czterosąsiedztwie tła wzór ma jedną składową, zaś tło dwie”. W obu zapisach liczba X to dwa, liczba kropek to dwa i nie zmieniają się ich pozycje. Zmienione jest tylko to, co uznajemy za połączenie. Nie ma potrzeby wprowadzania dodatkowych pól spoza planszy; gdyby określono większą domenę, niektóre wnioski o tle mogłyby się zmienić. W tym zadaniu domenę jawnie ograniczono do czterech pozycji.

## 3. Zmiana reguły
Mozaika D ma osiem X. Przy czterech sąsiadach są to pięć składowych:
- D1: (1,1);
- D2: (1,3), (1,4), (2,4);
- D3: (2,2);
- D4: (4,1), (4,2);
- D5: (4,4).

D1 łączy się narożnikiem z D3 poprzez (1,1) i (2,2), z kolei D3 łączy się z D2 przez (2,2) i (1,3). To wystarcza do połączenia trzech górnych grup w jedną składową przy regule ośmiosąsiedztwa. D4 oraz D5 pozostają dwiema odrębnymi grupami. W czwartym wierszu pola (4,2) i (4,4) nie są sąsiadami żadnego z rozważanych rodzajów. Pomiędzy nimi znajduje się kropka w (4,3), zaś cały trzeci wiersz zawiera tło, więc nie istnieje alternatywny łańcuch X prowadzący do górnych grup.

Wniosek: osiem pól X, pięć składowych w regule czterech sąsiadów i trzy w regule ośmiu. Każda składowa pierwotna pozostaje spójna po rozszerzeniu konwencji, ponieważ każdy jej wcześniej dopuszczalny krok jest dopuszczalny także w szerszej regule. Można dołączyć składowe, ale nie można rozbić istniejącej składowej poprzez samo dodanie dopuszczalnych styków. Stąd liczba składowych nie rośnie dla tej samej planszy. Nie mówi to, jak dużo grup zostanie połączonych w dowolnej mozaice, gdyż zależy to od konkretnych rozmieszczeń. W tym przykładzie występuje także spójność pośrednia między D1 i D2, które nie muszą stykać się bezpośrednio: D3 tworzy między nimi łączący ciąg.

## 4. Pole niewiadome
Jeżeli środkowe pole pierwszego wiersza jest kropką, dwa znaki X w pierwszej i trzeciej kolumnie nie są spójne. Są dwie składowe w obu konwencjach, ponieważ drugi wiersz jest pełen kropek, a pola lewego i prawego X nie stykają się bezpośrednio. Ośmiosąsiedztwo dotyczy narożnika, ale nie zezwala na pomijanie całego pola pośredniego. Jeżeli środkowy znak jest X, cały pierwszy wiersz składa się z trzech X połączonych bokami. Jedna składowa w obu konwencjach.

| Nieznane pole | Liczba X | Składowe 4 | Składowe 8 |
|---|---:|---:|---:|
| X | 3 | 1 | 1 |
| kropka | 2 | 2 | 2 |

Pewne pozostaje, że na planszy są co najmniej dwa X. Liczba X może wynosić dwa lub trzy, a liczba składowych jeden lub dwa. Nie wyznaczamy rozkładu prawdopodobieństwa: nie podano, która możliwość jest bardziej prawdopodobna ani czy są jednakowo ważne. Notatka: „Widzimy dwa ustalone X i jedno pole nieznane. Zarówno przy czterosąsiedztwie, jak i ośmiosąsiedztwie liczba składowych może wynosić jeden lub dwa, zależnie od środkowej etykiety”. Nie wolno ustalić jednego wyniku przez podstawienie kropki za brak informacji. To byłaby dodatkowa hipoteza, a nie odczyt danych. Pytajnik oznacza nieznaną etykietę; nie jest znakiem tła.

## 5. Domena pełna i wycinek
Pełna plansza F ma siedem X: trzy w pierwszym wierszu, jeden w drugim i trzy w trzecim. Istnieje ciąg przez boki od (1,1) do (1,2), dalej (1,3), (2,3), (3,3), (3,2) i (3,1). Wszystkie pola X są więc w jednej składowej przy regule czterech sąsiadów, a także jednej w regule ośmiu. 

Wycinek G:
```text
X X
. .
X X
```
Zawiera cztery X i dwie grupy poziome, przedzielone całym wierszem kropek. Są dwie składowe w obu konwencjach. Pomiędzy wynikami zmieniła się domena, a nie reguła. W wycinku usunięto trzy pola leżące w trzeciej kolumnie, które poprzednio umożliwiały spójny ciąg. Jeżeli obserwator ma tylko G, może udowodnić rozdzielenie górnego i dolnego zbioru w granicach G. Nie może z niego wywnioskować, że nie istnieje połączenie w większej nieznanej planszy. F jest kontrprzykładem do tego mocniejszego twierdzenia, ponieważ ma taki sam wycinek G i zawiera dodatkową możliwość połączenia.

Prawidłowa notatka dla F: „Domena F, trzy na trzy, siedem X, jedna składowa w obu regułach”. Dla G: „Domena G, trzy na dwa, cztery X, dwie składowe w obu regułach; nie rozstrzyga spójności poza wycinkiem”. Nie twierdzimy, że zmieniła się treść pełnego dokumentu w czasie ani że ustalono jakąkolwiek strukturę fizyczną. Oceniono wyłącznie odmiennie zdefiniowaną domenę papierowych pól.

## 6. Niedookreślone raporty
Mozaika A ze stacji pierwszej zgodna jest z oboma opisami: ma trzy składowe w czterosąsiedztwie i jedną w ośmiosąsiedztwie. To przykład dowodzący, że raporty mogą dotyczyć tego samego układu. Nie dowodzi jednak, że rzeczywiście tak było. Można skonstruować dwa inne dokumenty, po jednym dla każdego raportu.
```text
R          S
X . X      X X .
. . .      X . .
. X .      X . .
```
W R trzy X są odrębne przy czterech sąsiadach. W S cztery X są spójne nawet przy czterech, a tym bardziej przy ośmiu. Obie mozaiki mają wymiar trzy na trzy; raporty mogą więc dotyczyć tych różnych układów. Liczby składowych nie identyfikują jednoznacznie treści planszy. Potrzeba identyfikatora wersji, kompletnego rozmieszczenia pól lub innego równoważnego zapisu treści, a także jawnej wspólnej domeny i rodzaju znaku. Sam identyczny wymiar planszy nie wystarcza.

Własność monotoniczności liczby składowych ma sens w porównaniu tej samej ustalonej planszy przy dwóch regułach. Jeśli jedna plansza jest cała wypełniona X, będzie mieć jedną składową w czterosąsiedztwie; inna plansza może zawierać dwa odległe X, mające dwie składowe nawet przy ośmiu sąsiadach. W takim porównaniu liczba składowych wzrosła, ale przyczyną jest zmiana danych wejściowych, więc nie ma sprzeczności z własnością ustalonej domeny. Nie podajemy wyniku poza określonymi warunkami.

## Rubryka samooceny 🌱
Oznacz „samodzielnie”, „z kluczem” lub „do powtórki”. To nie jest ocena ani próg:
- rozróżniam bok i narożnik;
- potrafię wskazać łańcuch pośredniego połączenia;
- oddzielam liczbę znaków od liczby składowych;
- określam reguły wzoru i tła osobno;
- nie przypisuję nieznanej etykiecie automatycznie wartości tła;
- podaję domenę, regułę i granicę wniosku przy porównaniu raportów.

Na koniec ułóż nową planszę z czterema X, na której rozszerzenie sąsiedztwa nie zmienia liczby składowych. Ułóż drugą, na której zmniejsza tę liczbę. W obu wypisz ciąg uzasadniający wniosek lub brak możliwego styku. Jeżeli oba rozwiązania są prawidłowe, potrafisz pokazać zasadę na różnych danych, zamiast polegać na pamięci o jednej planszy. Nie przenoś tej umiejętności na analizę rzeczywistych obrazów lub praktykę kliniczną.