# 1.5 | 🔎 Porządek dwóch klas kart: zgodność par, remisy i wpływ składu zbioru

**Ćwiczenie formujące, bez oceniania**, powiązane z [tematem 1.5](../1_5_metody_diagnostyczne_w_endokrynologii_wprowadzenie.md). Uczymy się języka matematycznego oceny porządkowania abstrakcyjnych kart. Nie są to dane medyczne, przypadki kliniczne, wyniki oznaczeń ani ustalanie progów rozpoznania. Symbole X i Y są wyłącznie dwoma klasami papierowej gry sortowania. Liczby mówią o punktach nadanych kartom w tej grze. Nie mają jednostek fizycznych i nie opisują niczyjego stanu zdrowia. Nie wykonujemy żadnych badań ani zaleceń klinicznych.

## Cel i sposób pracy

Po rozwiązaniu czterech stacji potrafisz zbudować macierz wszystkich porównań pomiędzy kartami należącymi do dwóch różnych klas. Rozróżniasz parę zgodną, niezgodną i remis, obliczasz ich udział przy jawnej regule pół punktu za remis oraz wyjaśniasz, dlaczego monotoniczna zmiana skali może zachować porządek, lecz nie zachowuje liczb. Rozpoznajesz wpływ składu zestawu kart, powtórzeń i braków na porównanie. Potrafisz też odróżnić miarę rankingu od właściwości pojedynczego obiektu lub reguły wyboru.

Potrzebujesz kartki w kratkę, ołówka oraz dwóch rodzajów symboli, np. kółek i trójkątów. Przyjmij ustaloną rolę: w naszym modelu zgodność zachodzi wtedy, gdy karta X ma ściśle większą liczbę niż karta Y. To arbitralny kierunek konwencji gry, nie odniesienie do rzeczywistej diagnostyki. Rozwiąż przykład krok po kroku, następnie wykonaj własne stacje. [Klucz](1_5_praktyka_ranking_i_remisy_klucz.md) otwórz po ukończeniu pracy. [Samosprawdzenie](1_5_praktyka_ranking_i_remisy_samosprawdzenie.gift) stanowi odrębny zestaw, nie bank oceniania.

## Teoria: porównanie wszystkich różnych par

W katalogu kart mamy znane etykiety źródłowe X albo Y i niezależnie od nich liczbę przypisaną każdej karcie. Moglibyśmy uporządkować wszystkie karty od największej do najmniejszej wartości, a potem zapytać, jak często karta X wyprzedza kartę Y. Zamiast zaczynać od ustalania decyzji dla pojedynczej karty, bierzemy każdą kartę X i zestawiamy z każdą Y.

Jeśli wśród X są trzy karty, a wśród Y cztery, istnieje 3·4=12 par różnoklasowych. Nie liczymy par X/X ani Y/Y. Każda para jest uporządkowana według ustalonej konwencji: najpierw X, potem Y. Nie liczymy drugi raz pary odwróconej, ponieważ to ta sama informacja pod inną konwencją. 

Przyjmijmy punktację techniczną w grze:
- 1, gdy liczba X jest większa niż liczba Y;
- 0, gdy jest mniejsza;
- 1/2, gdy liczby są równe.

Średnia punktów po wszystkich parach jest równa (liczba par zgodnych + połowa liczby remisów) / liczba wszystkich par. To ilustracja probabilistycznej interpretacji pola pod krzywą ROC (AUC), przedstawionej metodologicznie między innymi w klasycznej pracy Hanleya i McNeila (1982). W naszym zadaniu nie rysujemy krzywej na realnych danych, nie ustalamy punktów odcięcia, nie wyciągamy zaleceń diagnostycznych ani terapeutycznych. Zajmujemy się wyłącznie porządkiem znanych kart.

Warto zauważyć, że ta sama karta X występuje w tylu parach, ile jest kart Y. Poszczególne pary współdzielą elementy, a więc liczba par nie jest liczbą niezależnych obserwacji. Średnia rankingowa opisuje konkretne zestawienie par; nie wolno z samego ich mnożenia wyprowadzać liczebności eksperymentu, precyzji czy pewności mierzonego efektu. W zadaniach nie obliczamy przedziałów ufności.

Jeśli każdej karcie nadamy nową liczbę według tej samej ściśle rosnącej reguły, np. pomnożymy wynik przez dwa i dodamy trzy, zachowujemy wszystkie relacje większe, mniejsze i równe. Zatem punktacja par nie zmienia się. Nie oznacza to, że nowa liczba jest równa starej ani że skala została skalibrowana względem jakiejś rzeczywistej właściwości. Z drugiej strony grupowanie liczb do szerszych przedziałów może tworzyć nowe remisy. Wtedy wynik rankingowy może się zmienić, mimo zachowania ogólnego kierunku uporządkowania.

Wynik rankingu zależy też od tego, jakie karty umieszczono w poszczególnych klasach. Jeśli wybierzemy tylko łatwo odróżnialne przypadki, wynik może być większy niż dla pełnej kolekcji przy tej samej regule punktowania. Tego nie należy mylić z poprawą reguły. Analogicznie, powielenie wybranej karty tworzy dodatkowe pary w tabeli, ale nie nowe samodzielne źródło informacji. 

| Pojęcie | Pytanie do gry | Czego nie ustala |
|---|---|---|
| Ranking | Ile par zachowuje określony porządek? | Dokładności liczby przypisanej karcie |
| Remis | Czy dwie liczby są takie same? | Równości etykiet źródłowych |
| Skala | Jak zmieniły się wszystkie wartości? | Czy nowa wartość jest równoważna liczbowo |
| Zestaw | Jakie obiekty i klasy policzono? | Wyniku w niewidzianej kolekcji |
| Pary | Ile porównań wszystkich X z Y można wykonać? | Liczby niezależnych obserwacji |

![Macierz karcianych porównań, w której zgodność ma 1, remis pół, niezgodność 0](1_5_praktyka_ranking_i_remisy.svg)

```mermaid
flowchart LR
 A["Karty X"] --> C["Wszystkie pary X/Y"]
 B["Karty Y"] --> C
 C --> D["Większa: 1"]
 C --> E["Remis: pół"]
 C --> F["Mniejsza: 0"]
 D --> G["Średnia punktów par"]
 E --> G
 F --> G
```

Alternatywa tekstowa: wybieramy każdą parę jednej karty X i jednej Y, przyznajemy zgodności jeden, remisowi pół, niezgodności zero. Obliczamy średnią dla dokładnie określonej kolekcji; żadna z tych relacji nie przypisuje cechy biologicznej, rozpoznania ani decyzji.

## ✅ Rozwiązany przykład

Katalog M zawiera X1 o liczbie 4, X2 o liczbie 6 oraz Y1 o liczbie 2, Y2 o liczbie 4, Y3 o liczbie 7. Macierz:

| | Y1:2 | Y2:4 | Y3:7 |
|---|---:|---:|---:|
| X1:4 | 1 | 1/2 | 0 |
| X2:6 | 1 | 1 | 0 |

Jest sześć par, w tym trzy zgodne, jeden remis i dwie niezgodne. Suma punktów to 3,5, średnia 3,5/6 = 7/12. Po pomnożeniu wszystkich liczb przez 2: X ma 8 i 12, Y ma 4,8,14; macierz pozostaje identyczna. Nie mamy jednak identycznych wartości, tylko identyczny porządek. Jeśli zrezygnujemy z karty Y3, pozostaną cztery pary: trzy zgodne i jeden remis, średnia 3,5/4=7/8. Nie zmieniliśmy ani jednej liczby pozostałych kart. Zmieniliśmy zakres zestawu, dlatego wyniku nie można przedstawić jako prostego dowodu poprawy przypisywania liczb.

## Stacja A — policz zgodność i remisy

W zbiorze P mamy cztery karty X: 2,4,4,8 oraz trzy karty Y: 1,4,6.

1. Nadaj kartom odrębne identyfikatory X1–X4, Y1–Y3; dwa X o liczbie 4 to różne obiekty. Zbuduj macierz czterech wierszy i trzech kolumn. Nie usuwaj jednej karty dlatego, że ma tę samą liczbę.
2. Uzupełnij każdą komórkę 1, 1/2 lub 0 i policz liczbę każdego rodzaju. Sprawdź, czy trzy liczebności sumują się do liczby par.
3. Oblicz średnią punktów. Gdy ktoś dzieli sumę punktów przez liczbę siedmiu kart, jaki błąd popełnia? Podaj poprawny mianownik oraz jego znaczenie.
4. Odwróć konwencję na „większa Y niż X”, bez zmiany zbioru. Oblicz nową średnią. Sprawdź, jak zmieniają się liczby zgodnych, niezgodnych i remisów.
5. Wyobraź sobie, że dwóch uczniów inaczej sortuje karty X2, X3 i Y2 mające tę samą liczbę. Czy sama kolejność nadana identycznym wartościom powinna zmienić wynik? Uzasadnij przy punktacji za remis.
6. Zapisz opis zbioru w trzech zdaniach: liczba kart w obu klasach, liczba par i ich wynik, ograniczenie dotyczące niezależności oraz zakresu wniosku. Nie przeliczaj wyniku na liczbę poprawnie rozpoznanych osób.

## Stacja B — skala rosnąca i grupowanie

Zbiór Q zawiera trzy karty X: 3,5,8 oraz trzy Y: 2,5,7. Dwie osoby proponują zmianę skali. U stosuje regułę nowa liczba = 2·stara+1, V grupuje liczby: 2,3→A; 5→B; 7,8→C, gdzie A<B<C.

1. Utwórz macierz porównań przed zmianą skali, policz trzy rodzaje par i średnią punktów.
2. Zastosuj U do obu klas, zapisz nowe liczby. Utwórz drugą macierz, sprawdź każdą komórkę i porównaj ją z pierwotną. Czy jakakolwiek liczba poza etykietami pozostała niezmieniona?
3. Oblicz różnicę między X1 i Y1 w starej i nowej skali. Porównaj ją z wynikiem punktacji par. Wyjaśnij, dlaczego taka zmiana nie jest dowodem zachowania jednostek i różnic liczbowych.
4. Zastosuj V. Zbuduj macierz kategorii, porządkując A,B,C. Wskaż pierwotne pary zgodne, które stały się remisami. Czy pojawiła się para sprzeczna, której wcześniej nie było?
5. Oblicz nową średnią po V. Zastanów się, jak zachowałby się wynik, gdyby grupowanie połączyło wcześniej niezgodną parę w remis. Nie twierdź, że każde grupowanie musi zmniejszyć średnią.
6. Napisz odpowiedź na stwierdzenie „Najwyższy wynik rankingowy dowodzi najlepszego pomiaru liczbowego”. Wskaż dwie informacje, których brak, aby porównać właściwości wartości liczbowych, i wyjaśnij, że wynik dotyczy modelu kart.

## Stacja C — zakres ocenianego zbioru i jego skład

Katalog R:

| Klasa | Liczby kart z grupy U | Liczby kart z grupy V |
|---|---|---|
| X | 8,9 | 3,4 |
| Y | 1,2 | 5,6 |

Grupy U i V są tylko fikcyjnymi rodzinami kart, nie grupami osób.

1. Oblicz wynik porównań X/Y oddzielnie w U oraz V. Zapisz liczbę par w każdym porównaniu. 
2. Połącz wszystkie karty z U i V. Zbuduj macierz czterech X z czterema Y. Zaznacz cztery bloki: U/U, U/V, V/U, V/V. Oblicz średnią w każdym i w całej macierzy.
3. Porównaj zwykłą średnią dwóch wyników wewnątrz grup U i V z wynikiem po połączeniu. Wyjaśnij, jakie dodatkowe pary znajdują się w połączonym kontrastowym zestawieniu.
4. Stwórz katalog R2, w którym pozostawiono całe U, ale usunięto obie karty X z V, zachowując obie Y z V. Oblicz wynik. Czy zmiana dowodzi, że reguła przypisywania liczb poprawiła się?
5. Zapisz w dwóch kolumnach wyniki i liczebności trzech analiz: tylko U, tylko V, zbiór połączony. Dopisz informację o usuniętych kartach przy R2. Jakich danych nie wolno przemilczeć, prezentując wyniki porównawcze?
6. Ułóż kontrprzykład dla twierdzenia „średnia dwóch wyników podgrup zawsze jest średnią całego zbioru”. Możesz skorzystać z wyników własnego R. Zaznacz, że są to różne definicje zestawu par.

## Stacja D — powielenie i brakujące wartości

Fikcyjny katalog S zawiera trzy karty X: X1=7, X2=3, X3=?, oraz dwie Y: Y1=2, Y2=5. Reguła gry ogranicza wszystkie liczby do całkowitych od 1 do 8. Znak ? oznacza nieznaną punktację istniejącej karty.

1. Wyznacz macierz dla par, w których obie liczby są znane. Ile różnych kart X oraz Y uwzględniono w tym obliczeniu? Jaka jest liczba wszystkich planowanych par, gdy uwzględnimy X3?
2. Oblicz średnią znanych par. Zapisz, dlaczego nie wolno przedstawiać jej jako pełnej średniej S bez uwagi o brakującym wierszu.
3. Podaj najmniejszą i największą możliwą sumę punktów par X3 z Y1/Y2 w ramach reguły gry. Wyznacz zakres pełnej średniej sześciu par. Zbuduj warianty, które realizują te granice.
4. Gdy ktoś dopisuje X3 wartość 5 jako hipotetyczne założenie, policz pełną średnią. Zaznacz jej odmienny status wobec obserwowanych danych.
5. Osoba przygotowująca slajd kopiuje X1 w tabeli złożonej tylko ze znanych kart. Oblicz naiwną nową średnią przy uwzględnieniu powielonego wiersza jako odrębnego. Ile jest rzeczywiście różnych znanych X? Co zmieniło się w zestawieniu?
6. Przygotuj trzyzdaniowy opis dla odbiorcy slajdu: liczba planowanych i znanych par, zakres pełnego wyniku w modelu, rozróżnienie kopii i niezależnej karty. Nie nazywaj granic prawdopodobieństwem rzeczywistego stanu.

## 🎬 Literatura i H5P

[Interaktywna mapa par](../h5p/1_5_praktyka_ranking_i_remisy.h5p) — cztery hotspoty, cztery nawigowane plansze, autorska czteroklatkowa animacja, trzy pytania i alternatywa tekstowa. Pakiet jest szkicem GitHub, bez potwierdzonego renderu w Moodle. 

* Hanley J.A., McNeil B.J., [The meaning and use of the area under a receiver operating characteristic (ROC) curve](https://pubmed.ncbi.nlm.nih.gov/7063747/), *Radiology* 1982;143:29–36, angielski, praca metodologiczna źródłowa. Wykorzystano ogólną interpretację porządku par; nie przenosimy klinicznych przykładów.
* NPTEL, [The ROC Curve](https://www.nptel.ac.in/courses/106106139/lesson/371665), Indie, angielski, data niepotwierdzona; wykład z metodologii uczenia maszynowego.
* NPTEL, [Tutorial 6: Example of NP Classifier, ROC Curve](https://www.nptel.ac.in/courses/106108841/lesson/270789), Indie, angielski, data niepotwierdzona. Materiał do pogłębienia pojęć matematycznych.
* StatQuest with Josh Starmer, [ROC and AUC, Clearly Explained!](https://www.youtube.com/watch?v=4jRBRDbJemM), angielski, USA, 11.07.2019. Wideo objaśniające różnicę między krzywą a polem pod nią.
* Microsoft Learn, [Medición y optimización del rendimiento del modelo con ROC y AUC — Episodio 9](https://learn.microsoft.com/es-es/shows/learn-live/measure-optimize-model-performance-roc-auc), 2021, hiszpańskojęzyczny opis serii. Link pomocniczy do ogólnej metodologii, nie wymagamy programowania ani stosowania metod klinicznych.

Zweryfikowano publiczne opisy i metadane; nie oglądano ani nie kopiowano materiałów. Licencje poszczególnych zasobów należy potwierdzić przed ich ponownym wykorzystaniem. Grafika i animacja w pakiecie są autorskie. Nie przenoś wyliczeń modelu na medyczne decyzje ani progi.
