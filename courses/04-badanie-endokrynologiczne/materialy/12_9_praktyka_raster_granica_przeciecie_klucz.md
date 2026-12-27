# 12.9 🔑 Klucz formujący: przecinanie granic i rozdzielczość

Rozwiązania odnoszą się wyłącznie do fikcyjnej siatki geometrycznej z żetonami, nie do badań środowiskowych czy danych medycznych. Samoocena nie służy kwalifikowaniu do praktyki. Najpierw porównaj geometrię, następnie sposób przypisywania liczb. W każdym zadaniu jest ważne, aby odróżnić wielkość fizycznej powierzchni rysunku od jednostki logicznej modelu oraz wartość obliczoną pod założeniem od danych pierwotnych.

## Stacja 1 — geometria

Szerokość U to 2,25−0,25=2 jednostki, wysokość 1,5−0,5=1 jednostka. Pole U=2. Wzdłuż osi x przecięcie z kolumną A ma długość 0,75, z B 1, z C 0,25. W każdym z dwóch rzędów wysokość przecięcia wynosi 0,5. Pola przecięcia są iloczynami tych długości.

| Przecięcie z U | pole |
|---|---:|
| A1 | 0,375 |
| A2 | 0,375 |
| B1 | 0,5 |
| B2 | 0,5 |
| C1 | 0,125 |
| C2 | 0,125 |
| Suma | 2 |

U przecina sześć komórek o dodatnim polu, ale nie zawiera żadnej w całości, ponieważ obie wysokości przecięć wynoszą jedynie połowę jednostki. Liczba sześć nie jest jego polem. Przykładowy V: x od 0 do 2 i y od 0 do 1. Pole V również wynosi 2, zawiera w całości A1 i B1. Przy uwzględnieniu przecięć o dodatnim polu przecina dwie komórki. Granice wspólne z sąsiednimi komórkami mają pole zero, więc w tym zadaniu nie zwiększają liczby komórek przecinanych we wnętrzu. Porównanie sześciu i dwóch nie dowodzi różnej powierzchni U i V. Jest konsekwencją położenia U i V względem siatki.

Jeżeli narysowałeś U jako prostokąt o szerokości 2 i wysokości 1, ale przyjąłeś dla każdej przeciętej komórki całe pole 1, porównałeś powierzchnię sumy komórek przecinanych z powierzchnią regionu. Twoje 6 może być poprawną wielkością dla pierwszego pytania, nie dla drugiego. Popraw nazwę i wykonaj brakujące obliczenie. To ważne szczególnie przy małych obszarach w stosunku do rozdzielczości siatki: liczba przeciętych komórek jest zależna od wybranego początku i granic.

## Stacja 2 — liczby i model proporcjonalny

Suma planszy: 2+4+8+6+10+2=32. Proporcjonalne składniki:

| Komórka | liczba całkowita | udział pola | wartość proporcjonalna |
|---|---:|---:|---:|
| A1 | 6 | 3/8 | 18/8=2,25 |
| A2 | 2 | 3/8 | 6/8=0,75 |
| B1 | 10 | 1/2 | 5 |
| B2 | 4 | 1/2 | 2 |
| C1 | 2 | 1/8 | 0,25 |
| C2 | 8 | 1/8 | 1 |
| Razem | 32 | — | 11,25 |

Wynik 11,25 ma znaczenie przy założeniu proporcjonalnego rozłożenia umownej liczebności na powierzchni. Nie jest liczbą rzeczywistych dyskretnych żetonów, ponieważ pojedynczy żeton nie jest ćwiartką obiektu. Nie próbujemy zaokrąglić wartości do najbliższej liczby całkowitej i nazywać jej pomiarem. Zaokrąglenie zmieniłoby zapis, nie dostarczyłoby nowej informacji o lokalizacji obiektów.

Ponieważ każda z sześciu komórek ma wewnątrz U dodatnie pole oraz dodatnie pole poza nim, a w grze nie określono limitu umieszczania żetonów, można rozmieścić wszystkie 32 w U albo wszystkie poza U. Zakres całkowitych możliwych liczb wynosi od 0 do 32 włącznie. Nie jest to przedział statystyczny ani dopuszczalny zakres realnej ekspozycji. Reguła gry pozwala na dowolny wybór liczby obiektów w tej części komórki, dlatego nie określa prawdopodobieństw poszczególnych wariantów. Dla A1 przykładowo wariant W1 umieszcza wszystkie sześć żetonów poza U, W2 umieszcza wszystkie sześć w U. Oba zachowują sumę A1 i obie wartości mogą być zgodne z tym samym katalogiem komórek. Różnią się rozmieszczeniem drobniejszym niż rozdzielczość pierwotnego widoku.

Jeśli Twój wynik proporcjonalny był większy niż 32, sprawdź, czy przez pomyłkę pomnożyłeś liczbę każdej komórki przez pole całego U. Udział obszaru przecięcia komórki jest tu liczbą od zera do jeden. Zwróć także uwagę, że suma udziałów wynosi 2, a nie 1, ponieważ dzielnikiem każdego udziału jest jednostkowe pole **własnej** komórki. Aby udziały opisywały części U i sumowały się do 1, trzeba użyć mianownika pola U=2. Te dwa sposoby odnoszą się do innych pytań.

## Stacja 3 — wyrównanie i przesunięcie

| Siatka | zakres komórki | suma | rzeczywiste pole | średnia na jednostkę pola |
|---|---|---:|---:|---:|
| P | 0–2 | 6 | 2 | 3 |
| P | 2–4 | 6 | 2 | 3 |
| P | 4–6 | 6 | 2 | 3 |
| Q | 0–1 | 0 | 1 | 0 |
| Q | 1–3 | 6 | 2 | 3 |
| Q | 3–5 | 6 | 2 | 3 |
| Q | 5–6 | 6 | 1 | 6 |

W obu widokach suma paska wynosi 18. Średnia dla całości wynosi 18/6=3. W Q skrajne komórki są przycięte przez granicę paska i nie mają pola 2; jeżeli liczymy średnią dla rzeczywiście przedstawionego obszaru, mianownik to 1. Dzielenie ostatnich 6 przez nominalne pole 2 dałoby 3 i błędnie zrównało skrajną komórkę z wewnętrznymi. Nie jest to dowód, że w jakiejkolwiek realnej mapie należy zawsze używać takiego sposobu liczenia. To wynik naszej definicji obszaru i umownej liczby żetonów.

Alternatywny ciąg V: 3,3,3,3,3,3. Każda para P nadal ma sumę 6. W Q odpowiednie sumy są 3,6,6,3, a zatem różnią się w dwóch komórkach skrajnych od pierwotnego ciągu. Wspólna reprezentacja P nie rozróżnia ciągu pierwotnego i V. Q daje dodatkową możliwość rozróżnienia tej konkretnej pary, lecz nie gwarantuje jednoznacznego odtworzenia każdej pełnej sekwencji w ogólności. To ważne ograniczenie: dodatkowe grupowanie może zwiększyć informację, ale nie musi odzyskać wszystkich utraconych szczegółów.

Proponowany podpis: „P i Q pokrywają ten sam pasek o polu 6 i sumie 18, lecz stosują różne granice grupowania. W Q skrajne komórki są jednostkowe, wewnętrzne mają pola 2. Wszystkie średnie odniesiono do faktycznego pola”. Przy porównywaniu dwóch map nie wystarczy ich wizualne dopasowanie, trzeba znać zasadę grupowania.

## Stacja 4 — kategorie

W pierwszej wersji, przy założeniu jednolitej kategorii w obrębie każdej komórki, A i D wnoszą do R po 1/4 pola kropki, razem 1/2. B i C wnoszą łącznie 1/2 pola paski. Pole R=1, więc każda kategoria ma udział 50%. Nie przypisujemy kategorii liczbowego kodu i nie liczymy średniej kodów; liczymy fizyczne pola w abstrakcyjnym modelu. Jeżeli kropki oznaczymy numerem 1, a paski 2, średnia kodów 1,5 nie jest nazwą kategorii. Zmiana kodowania na 100 i 200 zmieniłaby średnią kodów bez zmiany samego obrazu. Właściwą informacją są udziały rozłącznych kategorii przy podanym założeniu.

W drugiej wersji etykieta przypisana jest komórce jako dominująca, lecz nie wiemy, w jakim zakresie i na jakich zasadach. Nie możemy przyjąć dokładnego pola 1/4 danej kategorii w obszarze przecięcia każdej komórki. Istotna różnica polega na tym, że wcześniej kategoria była własnością każdej części komórki, obecnie jest zbiorczą etykietą całej komórki. Nawet przy znajomości ogólnego udziału w całej komórce moglibyśmy nadal nie znać rozkładu w jej fragmencie.

W większej komórce pierwszej wersji kropki zajmują 2 pola, paski 2, więc zapis „kropki 50%, paski 50%, remis powierzchniowy” zachowuje informację. W drugim wariancie można uczciwie napisać „dwie spośród czterech komórek mają etykietę dominującą kropki, dwie paski; nie ustalono udziałów powierzchniowych”. Liczba etykiet nie jest polem kategorii w drugim wariancie. Jeżeli projektant musi użyć jednej warstwy kategorii do uproszczonego obrazu, powinien zdefiniować symbol mieszany albo odrębny symbol braku rozstrzygnięcia i wyjaśnić ich różne znaczenie.

## Stacja 5 — powiększenie

W A są nadal cztery logiczne komórki, a suma czterech liczb wynosi 16. Pole graficzne rośnie dziewięciokrotnie, lecz nie ma nowych danych. B ma 36 podkomórek, każda pierwotna liczba powtórzona jest dziewięciokrotnie, więc suma etykiet wynosi 144. Jeśli etykiety są sumami żetonów, powtórzenie nie zachowuje pierwotnej sumy i nie jest poprawnym podziałem. Jeśli oznaczają średnią na jednostkę pola, powtórzenie może tworzyć wyidealizowany widok o jednolitej wartości na mniejszych polach. Ważona po polu średnia całej planszy, przy równych powierzchniach, pozostanie 4, ale dodawanie 36 wartości średnich nie oznacza sumy żetonów.

C ma 36 podkomórek i sumę 16, ponieważ każdą sumę dzieli na dziewięć równych części. Takie ułamki są proporcjonalnym modelem, nie niezależnym odczytem i nie liczbą rzeczywistych dyskretnych żetonów. Własny przykład dla komórki o wartości 3: trzy podkomórki zawierają po jednym żetonie, sześć zero, lub jedna podkomórka zawiera trzy i osiem zero. Oba warianty zachowują sumę 3. Z oryginalnego zapisu nie można ustalić, który wariant wystąpił. Podpisy: A „Powiększony rysunek, cztery pierwotne komórki”; B „36 etykiet uzyskanych z powielenia, brak rozstrzygnięcia typu wartości”; C „36 proporcjonalnie wyprowadzonych części, suma zachowana, brak nowych obserwacji”.

## 📋 Rubryka samooceny (informacyjna, bez progu)

- **2 pkt:** pola przecięć U, liczba komórek przeciętych i w całości ujętych, przykład V.
- **2 pkt:** proporcjonalne składniki oraz ich suma w stacji 2.
- **2 pkt:** poprawny zakres możliwych lokalnych liczebności i oddzielenie go od reguły proporcjonalnej.
- **2 pkt:** sumy, pola i średnie P/Q, odrębne traktowanie brzegów, przykład V.
- **2 pkt:** obliczenie udziałów kategorii i rozróżnienie jednolitości od etykiety dominującej.
- **2 pkt:** trzy wersje powiększenia, jawne znaczenie sumy i średniej oraz własny układ nierównomierny.

Przyznaj sobie jeden punkt za poprawne częściowe wykonanie, zero za element pominięty. Suma dwunastu punktów jest informacją do własnej powtórki, bez oceny i konsekwencji dla dalszej nauki. Jeżeli któreś zadanie było niejasne, wróć do definicji pola, jednostki i typu wartości. Napisz własny podpis mozaiki z trzema elementami: zakres przestrzenny, rozdzielczość i pochodzenie wartości. W razie porównania dwóch ilustracji wskaż, czy zmienił się obraz, dane, granice czy wyłącznie sposób grupowania. Nie używaj rzeczywistego położenia ludzi, pomiarów środowiskowych ani informacji o zdrowiu.
