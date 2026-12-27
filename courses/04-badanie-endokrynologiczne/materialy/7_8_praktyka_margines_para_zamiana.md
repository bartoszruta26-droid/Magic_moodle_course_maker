# 7.8 — Dwie cechy jednej kartki: sumy brzegowe, układ par i zamiana etykiet

🧩 **Samodzielny materiał formujący, nieoceniany** do modułu 7 endokrynologii, temat 7.8. Powiązanie programowe wyłącznie w zakresie rozumienia, że informacja o budowie obiektu i informacja o jego odmiennych właściwościach opisowych pozostają różnymi cechami. Nie omawiamy żadnego stanu medycznego, nie przenosimy liczb na człowieka, nie uczymy rozpoznawania ani postępowania w sytuacji pilnej. Nie korzystamy z opisów rzeczywistych przypadków, nie gromadzimy danych, nie wykonujemy pomiarów, badań, procedur ani leczenia. Wszystkie przykłady to wymyślone papierowe znaczki w katalogu plastycznym, nie analogie do parametrów biologicznych. Nie wolno budować na nich żadnych kryteriów klinicznych.

Czas orientacyjny 155 minut, w tym 115 minut pięciu samodzielnych pracowni. Wystarczą ołówek i kartka. Można wykonać zadania tekstowo zamiast kolorować. Nie ma obowiązku pracy w parze, prezentowania wyniku przed grupą ani korzystania z interakcji. Klucz i rubryka służą wyłącznie uczeniu się.

## Cele kształcenia

- Odróżniać rozkład jednej cechy od połączeń dwóch cech na tych samych obiektach.
- Na podstawie sum brzegowych ustalać możliwe zakresy liczebności pól i przedstawiać konstrukcje spełniające zadane warunki.
- Rozpoznawać, czy zamiana etykiet między dwoma obiektami zmienia sumy, ich powiązania, czy oba rodzaje informacji.
- Obliczać proporcje warunkowe z jawnie określonym mianownikiem, unikając zamiany kierunku warunku.
- Zapisywać brak ustalenia wspólnej cechy i równoważne opisy modeli bez twierdzeń o przyczynach lub ukrytym mechanizmie.

## 📐 Teoria: co naprawdę wynika z dwóch sum?

Galeria ma katalog papierowych kartek przedstawiających koło lub trójkąt. Na każdym znaczku znajduje się dodatkowo kod A albo B, niezależny w opisie od kształtu. Nie zakładamy niezależności statystycznej; słowo „niezależny w opisie” znaczy tylko, że znamy dwie odrębne osie klasyfikacji, każda ma własne etykiety. To, czy kształt i kod pojawiają się w określonym związku, wymaga informacji o wspólnych parach. W grze każda kartka ma dokładnie jeden kształt i jeden kod. Rysunki obiektów mogą być uproszczone do liter K, T, A, B; kolor nie jest wymagany. 

Jeżeli wiemy, że sześć kartek ma koło i cztery trójkąt, znamy jeden rozkład brzegowy. Jeżeli dodatkowo wiemy, że pięć ma kod A i pięć B, znamy drugi rozkład brzegowy. Nadal nie wiemy, ile kół ma kod A. Nie wystarczy dodać liczebności obu cech ani pomnożyć ich udziałów, aby uzyskać faktyczną liczbę kartek należących do obu kategorii. Dwa rozkłady mówią, jak często występują poszczególne cechy osobno, nie które karteczki tworzą połączenia.

Tablica dwóch cech ma w tym przypadku cztery komórki. Każda zawiera liczbę kartek spełniających jednocześnie opis wiersza i kolumny. Suma wiersza daje liczbę danego kształtu, suma kolumny liczbę kodu, a suma wszystkich czterech pól liczbę kartek. Rozróżnienie liczebności wspólnych, brzegowych i warunkowych jest standardowym elementem statystyki opisowej; podręczniki OpenStax przedstawiają takie tablice z różnymi sposobami wyboru mianownika. Nasze przykłady są autorskie, skończone i całkowicie fikcyjne. Nie stosujemy testów statystycznych ani wniosków o populacji.

| Informacja | Jaką część zbioru opisuje? | Przykład |
|---|---|---|
| Liczebność brzegowa | wszystkie kartki o danym kształcie | sześć K |
| Liczebność brzegowa kodu | wszystkie kartki z daną etykietą | pięć A |
| Liczebność wspólna | kartki posiadające obie określone cechy | trzy K i A |
| Udział A wśród K | tylko kartki o kształcie K w mianowniku | 3/6 |
| Udział K wśród A | tylko kartki z kodem A w mianowniku | 3/5 |
| Udział pary w całości | wszystkie kartki w mianowniku | 3/10 |

W trzech ostatnich przykładach licznik jest równy trzy, a mianowniki są różne. Przekład zdania „połowa K ma A” na „połowa A ma K” nie musi być prawdziwy. Jeśli akurat obie wartości są identyczne, nie wynika to z równoważności zdań, lecz z określonej struktury zbioru.

Niech p oznacza liczbę K, q liczbę A, N liczbę wszystkich kartek, a x liczbę kartek posiadających jednocześnie K i A. Wtedy liczby pozostałych par wynoszą p−x, q−x oraz N−p−q+x. Żadna nie może być ujemna. Z tego wynika, że x nie może przekraczać żadnej z liczb p i q oraz nie może być mniejsze niż zero ani niż p+q−N. W skończonej grze, przy całkowitych wartościach p,q,N i bez innych warunków, każda całkowita wartość w tak wyznaczonych granicach pozwala utworzyć tabelę. Nie jest to przewidywanie wyniku, przedział ufności ani częstość prawdopodobna. To zbiór wewnętrznie zgodnych konfiguracji modeli.

Różnica między dwiema tablicami może wynikać z zamiany kodów. Jeżeli przekażemy kod A z jednej kartki K w zamian za kod B z drugiej kartki T, liczba A i B nie zmieni się, a liczby K i T także pozostaną te same. Zmieni się natomiast powiązanie cech. To ważne rozróżnienie między zachowaniem sum a zachowaniem tożsamości par. W zabawie interesują nas wyłącznie relacje w katalogu, nie mechanizm medyczny, nie rzeczywiste wydzielanie ani funkcja biologiczna. Dwie identyczne sumy brzegowe nie stanowią dowodu identycznego zbioru par ani identycznej historii ich powstania.

### Nieznane a zmienione

Jeżeli kod na jednej kartce jest nieczytelny, zapisujemy U obok jej identyfikatora. U nie jest kolejnym prawdziwym kodem w modelu binarnym. Wskazuje brak rozstrzygnięcia pomiędzy A i B. Nie używamy etykiety B jako domyślnego uzupełnienia. Gdy otrzymamy odrębny, jawny komunikat o całkowitej liczbie kodów, czasem można odtworzyć część luk logicznie. Istotne jest rozróżnienie „potwierdzonego bezpośrednio” od „wynikającego z podanych założeń”. Jeżeli założenia ulegną zmianie, wniosek warunkowy trzeba ponownie sprawdzić. Nie dopisujemy informacji o przyczynie zmiany, tylko dlatego, że zmieniła się wartość x.

![Cztery warstwy papierowych par: kształt, kod, para, rozkład warunkowy](../assets/7_8_praktyka_margines_para_zamiana.svg)

*Diagram własny. Tekstowo: dziesięć kartek, sześć K, cztery T, pięć A, pięć B. Możliwe x od jednego do pięciu; przykładowy układ x=3 daje pola 3,3,2,2; dwa udziały warunkowe to 3/6 i 3/5.*

```mermaid
flowchart TD
 A[🟠 Kształt: K lub T] --> C[🧩 Konkretna para cech]
 B[🔤 Kod: A lub B] --> C
 C --> D[📊 Cztery pola tablicy]
 D --> E[Sumy brzegowe]
 D --> F[Udziały warunkowe]
 E --> G[📝 Zakres informacji]
 F --> G
```

Alternatywa: najpierw ustal kształt i kod każdej kartki; utwórz z nich parę; umieść jednorazowo w odpowiednim polu; odczytaj sumy brzegowe i udziały warunkowe; nazwij zakres informacji bez dopisywania przyczyn.

## Rozwiązany przykład

Katalog obejmuje dziesięć kartek. K jest sześć, T cztery, A pięć, B pięć. Liczba K i A może być co najmniej 6+5−10=1, maksymalnie pięć. Rozważmy x=3.

| Kształt / kod | A | B | Razem |
|---|---:|---:|---:|
| K | 3 | 3 | 6 |
| T | 2 | 2 | 4 |
| Razem | 5 | 5 | 10 |

Udział A wśród K wynosi 3/6, K wśród A 3/5, a pary K/A w całym zbiorze 3/10. Jeżeli w innym modelu z tymi samymi marginesami x wynosi jeden, otrzymamy wiersz K [1,5], wiersz T [4,0]. Dwa marginesy nadal pozostają takie same. Trzeci model z x=5 ma wiersz K [5,1], T [0,4]. Zatem ani rozkład kształtu, ani kodu nie określa dokładnego x.

Jeśli ktoś zgłasza „K jest częstsze od T, więc kod A jest częstszy wśród K”, sprawdź przykład x=1. A występuje w jednej z sześciu K, w czterech z czterech T. K nadal ma większą ogólną liczebność, lecz udział A jest mniejszy w K niż w T. Po zmianie na x=5 zależność opisowa jest odwrotna. Nie wyciągamy przyczynowego wniosku z żadnej tablicy. 

## 🛠️ Pracownia 1. Wszystkie możliwe konfiguracje (20 minut)

Galeria ma dwanaście kartek; osiem K oraz cztery T, siedem A oraz pięć B. Narysuj tabelę dwóch cech z czterema pustymi komórkami. Wpisz sumy wierszy i kolumn; następnie wyznacz minimalną i maksymalną możliwą wartość pola K/A. Nie stosuj żadnych statystycznych założeń, tylko wymaganie nieujemności i całkowitości liczebności. 

Dla każdej dopuszczalnej wartości K/A przygotuj kompletną tablicę. Po każdym uzupełnieniu sprawdź wszystkie cztery sumy, nie tylko łączną dwunastkę. Wybierz dwie skrajne konfiguracje i wypisz pary w postaci listy karteczek. Każda musi mieć jedną etykietę kształtu oraz jeden kod. Możesz używać liter zamiast kół i trójkątów.

Oblicz udział A w K w obu skrajnych wariantach, udział A w T oraz udział K w A. Czy z tych samych sum brzegowych można uzyskać skrajnie różnych proporcji? Wytłumacz, dlaczego dopuszczalny zakres x nie wyznacza prawdopodobieństwa konkretnej konfiguracji. Zaproponuj krótkie zdanie, które będzie prawdziwe dla wszystkich dopuszczalnych tablic, i drugie, które zależy od wybranej tablicy. 

## Pracownia 2. Zamiana dwóch etykiet (25 minut)

Początkowy katalog ma dziesięć oznaczonych kartek:

| Id | Kształt | Kod |
|---|---|---|
| 1 | K | A |
| 2 | K | A |
| 3 | K | A |
| 4 | K | B |
| 5 | K | B |
| 6 | T | A |
| 7 | T | A |
| 8 | T | B |
| 9 | T | B |
| 10 | T | B |

Oblicz tablicę początkową. Następnie zamień wyłącznie kody kart 2 i 8, pozostawiając kształty i identyfikatory. Sporządź tablicę nową oraz tabelę różnic nowa minus poprzednia. Wykaż, że w każdym wierszu sumaryczna różnica wynosi zero, także w każdej kolumnie. Wyjaśnij, dlaczego co najmniej jedna komórka zmienia wartość pomimo niezmienionych marginesów. 

W innym wariancie, niezależnie od pierwszej zamiany, przestaw kody na kartach 4 oraz 5. Czy zmieniła się tablica? Obie karty mają ten sam kształt, a ich kody są takie same. Następnie wróć do pierwotnego katalogu i zamień kody kart 1 oraz 4. Tablica może pozostać taka sama, chociaż zmieniły się identyfikatory kart przypisanych do kodów. Porównaj te trzy operacje: co zmieniają na poziomie listy, co na poziomie par, co na poziomie marginesów? Wniosek zapisz z dokładnym wskazaniem poziomu opisu.

## Pracownia 3. Udziały i kierunek warunku (25 minut)

| Kształt / kod | A | B | Razem |
|---|---:|---:|---:|
| K | 5 | 3 | 8 |
| T | 1 | 3 | 4 |
| Razem | 6 | 6 | 12 |

Oblicz udział A wśród K, udział A wśród T, udział K wśród A, udział K wśród B, udział A w całości i udział K/A w całości. Każdy ułamek podpisz pełnym pytaniem, któremu odpowiada. Następnie porównaj zdania: „większa część A należy do K” oraz „większa część K posiada A”. Czy oba są prawdziwe dla tej tablicy? Czy mają identyczne wartości? Zmodyfikuj tablicę tak, by zmienić tylko połączenia cech, pozostawiając marginesy. Znajdź konfigurację, w której A wśród K stanowi dokładnie połowę, ale K wśród A nie.

W osobnej konfiguracji masz cztery K i osiem T; sześć A oraz sześć B. Spróbuj stworzyć układ, w którym większość K ma A, lecz większość A nie jest K. Podaj konkretne wartości. Zaznacz, że większość oznacza tu matematycznie więcej niż połowę kartek, nie kryterium kliniczne. Jeśli układ jest niemożliwy, wykaż dlaczego, zamiast wymuszać przykład. Następnie zamień słowo „większość” na „co najmniej połowa” w obu zdaniach i sprawdź, czy zmieniła się wykonalność.

## Pracownia 4. Brak kodu i informacja dodatkowa (25 minut)

W katalogu jest dziewięć kartek, z których wszystkie kształty są ustalone. Dane znane: K/A trzy, K/B jedna, K/U dwie; T/A jedna, T/B jedna, T/U jedna. Dwa U wśród K mają osobne identyfikatory K5 i K6, a jedno wśród T identyfikator T3.

Narysuj tablicę trzecią kolumną U jako zapisem braku. Podaj liczbę potwierdzonych A i B oraz liczbę nieustalonych. Policz możliwy zakres liczby A w całym zbiorze bez informacji dodatkowej. 

Teraz otrzymujesz oddzielną kartę, która wiarygodnie podaje całkowitą liczbę A równą sześć w tej samej wersji katalogu. Załóż, że informacja jest poprawna, wszystkie kartki występują dokładnie raz i U oznacza tylko A lub B. Ustal wszystkie dopuszczalne kombinacje kodów K5,K6,T3. Dla każdej z nich oblicz liczbę K/A, T/A i udział K wśród A. Wskaż, czy można ustalić kod konkretnego identyfikatora. 

W kolejnym wariancie dodatkowa karta mówi, że T3 ma B. Zaktualizuj kombinacje, zachowując tę samą całkowitą liczbę A. Sprawdź, czy ustaliłeś kody obu K, i uzasadnij. W komunikacie odróżnij bezpośredni zapis (T3/B) od wyniku logicznego (pozostałe dwa U). W osobnym przykładzie dodatkowa karta podaje osiem A w całym katalogu. Czy to zgodne z zakresem wcześniejszych braków? Oznacz konflikt, nie zgaduj nowej liczby B.

## Pracownia 5. Równa proporcja, odmienna liczebność (20 minut)

Katalog P: K/A=2, K/B=2, T/A=3, T/B=3. Katalog Q: K/A=6, K/B=6, T/A=3, T/B=3. Oblicz udziały A wśród K i T osobno dla obu katalogów; potem udział K wśród A. Porównaj proporcje oraz liczebności. Czy równość udziału A w K dowodzi, że katalogi mają tyle samo kartek K/A? Czy dowodzi zgodności wszystkich proporcji warunkowych? 

Zbuduj katalog R, w którym udziały wszystkich czterech pól względem całej sumy są identyczne jak w P, a liczebność całości jest dwukrotnie większa. Porównaj R z Q. Zapisz, które właściwości pozostają niezmiennikami po proporcjonalnym przemnożeniu wszystkich pól, a które po zmianie tylko jednego wiersza mogą ulec zmianie.

Napisz krótką notatkę edukacyjną (60–90 słów), wyjaśniającą różnicę między liczbą, proporcją i rozkładem par. Zakończ zdaniem, że obserwacja połączeń cech nie dowodzi ich mechanizmu przyczynowego i nie daje podstaw do klinicznej oceny żadnej osoby. 

## 🎬 Materiały uzupełniające

- [OpenStax Statistics: Data, Sampling and Variation](https://openstax.org/books/statistics/pages/1-2-data-sampling-and-variation-in-data-and-sampling), EN, Rice University, opis rozkładów brzegowych i warunkowych.
- [OpenStax Statistics: Contingency Tables](https://openstax.org/books/statistics/pages/3-4-contingency-tables), EN, pojęcie dwóch zmiennych; w ćwiczeniu nie wykonujemy testów probabilistycznych.
- [Khan Academy: Conditional relative frequency](https://www.youtube.com/watch?v=y9gDOv79thc), EN, USA, 18.11.2026.
- [Universitat Politècnica de València: Tablas de Contingencia](https://www.youtube.com/watch?v=M6jGGN0eDG8), ES, Hiszpania, Montesinos Guillot, 30.10.2019.
- [estudiia: Estadística bidimensional – tabla de doble entrada](https://www.youtube.com/watch?v=PamZSMnusXs), ES, 28.09.2014, materiał matematyczny.

Publiczne metadane sprawdzono 27.12.2026. Nie odtwarzano materiałów, licencje filmów niepotwierdzone, tylko linki i żadnego kopiowania. Nie są to materiały medyczne.

[Klucz i samoocena](7_8_praktyka_margines_para_zamiana_klucz.md) • [12 pytań samosprawdzenia](7_8_praktyka_margines_para_zamiana.gift) • [H5P cztery warstwy par](../h5p/7_8_praktyka_cztery_warstwy_pary.h5p).
Cztery hotspoty, cztery fazy przewijane, opcjonalna krótka jednokrotna animacja GIF, trzy pytania i sprzężenia zwrotne. Przykład i klucz są pełną alternatywą bez grafiki ani myszy. Weryfikacja statyczna pakietu, bez importu do Moodle i bez potwierdzenia renderu. Materiał do recenzji dydaktycznej.
