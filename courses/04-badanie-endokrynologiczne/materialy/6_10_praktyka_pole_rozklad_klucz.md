# 6.10 🔑 Klucz formujący: pole, rozkład, średnia

Materiał wyłącznie do samodzielnej pracy papierowej, bez oceniania i bez progu. Rozwiązania dotyczą wyłącznie umownej mozaiki, bez odniesień do danych medycznych. Czytaj feedback również wtedy, gdy własny wynik okazał się poprawny: może być poprawny przypadkiem, lecz opis jego mianownika nadal wymaga dopracowania.

## Stacja 1 — zmiany licznika i mianownika

| Karta | rachunek | g | relacja względem R |
|---|---|---:|---:|
| R | 24/6 | 4 | 1 |
| S | 24/12 | 2 | 1/2 |
| T | 36/9 | 4 | 1 |
| W | 48/6 | 8 | 2 |

Porządek N rosnący: R=S, T, W. Porządek g rosnący: S, R=T, W. W tej tabeli nie ma pary o ściśle odwróconej kolejności, co wymaga zauważenia różnicy między ścisłą inwersją a remisem: są natomiast pary, które zmieniają relację równości na nierówność lub odwrotnie. Dla R i S identyczne N nie oznacza identycznego g. Dla R i T większe N nie powoduje większego g. Aby pokazać ścisłe odwrócenie, można dodać U o N=30, A=15 i g=2: U ma większe N od R, lecz mniejsze g. Nie wystarczy podać samego przykładu spoza tabeli, trzeba zaznaczyć, że w pierwotnej tabeli ścisłej inwersji nie było. Refleksja tego rodzaju stanowi ważny element czytania poleceń: uczestnik ma prawo zakwestionować sugerowane przez polecenie założenie.

Przekształcenia z R: podwojenie A daje S, półtorakrotne zwiększenie obu daje T, podwojenie N daje W. Własny przykład: V ma 12 żetonów i 3 pola, czyli 4 żetony na pole. V, R i T mogą być równoważne dla celu porównania średniej, ale mają różne rozmiary i liczby obiektów. Nawet przy równych N i A szczegółowy rozkład mógłby być różny.

**Feedback:** jeśli Twoja kolejność zaczyna się od największego N i jest podpisana jako kolejność g, wróć do dwóch kolumn tabeli. Jeśli wynik T został uznany za połowę R, sprawdź, czy obie wielkości zostały przeskalowane tym samym mnożnikiem. Narysowanie V nie wymaga odtwarzania żadnego rzeczywistego obiektu; wystarczy karta z opisem.

## Stacja 2 — wybór pola albo części

W M mamy 6/2=3, w N 10/5=2, w O 4/1=4. Suma wynosi 20, suma pól 8, więc średnia dla całej planszy to 20/8=5/2=2,5. Średnia etykiet to (3+2+4)/3=3. Nie jest ona bezsensowna, odpowiada jednak wyborowi najpierw jednej z trzech części z równą szansą. Przy wyborze jednego spośród ośmiu pól prawdopodobieństwa trafienia do części są odpowiednio 2/8, 5/8 i 1/8. Ich ważona suma daje 2,5. To dwie różne definicje wyboru.

Po połączeniu M i O, X ma N=10, A=3, g=10/3. Część N pozostaje z dziesięcioma żetonami i pięcioma polami. Połączenie daje (10+10)/(3+5)=2,5. Jeżeli wstawimy przybliżone 3,33 zamiast dokładnego 10/3 i pomnożymy przez 3, powstanie mała niezgodność, ponieważ zaokrągliliśmy wartość pośrednią. Nie jest to dowód, że przegrupowanie zmieniło dane. Zanim porównasz wyniki z różnych zapisów, sprawdź dokładność i zasady zaokrąglenia.

Proponowane kolumny mają szerokości 2, 5 i 1 umownych pól, oznaczenia wewnątrz 3, 2 i 4 i etykiety licznika 6, 10 i 4. Alternatywa tekstowa: „M obejmuje dwie ósme pola ekspozycji i sześć żetonów, N pięć ósmych i dziesięć, O jedną ósmą i cztery”. Można użyć innej formy podania tych samych liczb. W każdym przypadku suma wynika z liczników, a nie z liczby prostokątów na rysunku. Zauważ, że celem nie jest rozpoznanie najatrakcyjniejszej części, lecz zachowanie ilościowych znaczeń przy zmianie sposobu prezentacji.

## Stacja 3 — różne rozmieszczenie, wspólne sumy

| Szkic | suma | średnia | minimum | maksimum | puste | niepuste |
|---|---:|---:|---:|---:|---:|---:|
| A | 12 | 2 | 2 | 2 | 0 | 6 |
| B | 12 | 2 | 0 | 4 | 3 | 3 |
| C | 12 | 2 | 0 | 4 | 3 | 3 |

Wszystkie mają tę samą globalną średnią; A jest równomierny, B i C mają te same liczebności lokalne, lecz przestawione względem oznaczeń pól. Permutacja zachowuje sumę, średnią, minimum, maksimum i liczbę pól pustych. Nie zachowuje mapy etykietowanej położeniem. B i C różnią się na wszystkich sześciu polach, jeśli identyfikatory są ustalone. Sama zamiana nazw pól nie stanowiłaby zmiany liczebności, dlatego należy opowiedzieć, czy etykiety są częścią porównania.

Po połączeniu kolejnych dwóch pól każda plansza daje ciąg sum (4,4,4). Nowy czwarty szkic może być (1,3,3,1,1,3). Ta sama globalna i pogrupowana informacja nie pozwala go odróżnić od pierwszych trzech. To nie błąd arytmetyczny, lecz utrata rozdzielczości opisu wynikająca z celowego uproszczenia. Możemy zachować informację potrzebną do jednego celu, a utracić informację potrzebną do innego. Nie należy traktować ogólnej zgodności tabeli jako dowodu zgodności szczegółu.

A od B odróżni liczba pól pustych, B od C liczebność pola pierwszego. W tej rodzinie dwie etykiety wystarczą, lecz czwarty przykład pokazuje, że nie muszą wystarczyć poza rodziną. Dla większej planszy trzeba zdefiniować, jakie układy są możliwe, jakie relacje stanowią o ich tożsamości i czy rozróżnienie jest wymagane dla wszystkich układów. To pytanie o reprezentację informacji.

## Stacja 4 — brak i zakres

Dla widocznych pól N=12, A=4, g=3. Całość ma A=5. Możliwe N to 12,13,14,15,16,17,18; odpowiadające g to 2,4; 2,6; 2,8; 3,0; 3,2; 3,4; 3,6. Przedział skrajnych wartości jest [2,4;3,6], ale model dyskretny dopuszcza tylko wymienione siedem wartości. Zakres nie określa ich prawdopodobieństw. Bez dodatkowych informacji nie można twierdzić, że środek zakresu jest najbardziej prawdopodobny.

Źródłem liczb 3,5,1,3 są cztery widoczne etykiety. Zakres 0–6 jest regułą gry, nie odczytem brakującej etykiety. Wynik obliczenia jest warunkowy względem tej reguły. Symbol „?” opisuje brak informacji. Jeśli zastosowano kolor dla tego symbolu, należy również powtórzyć go w tekście. Jeżeli cała plansza nie ma żadnego pola, stosunek 0/0 nie jest zdefiniowany. Dla pięciu pól i zera żetonów stosunek wynosi 0/5=0. Zapis „brak mianownika” nie jest stylistyczną odmianą zera, lecz inną informacją.

Po uzupełnieniu piątego pola wartością 4 suma wynosi 16, średnia 16/5=3,2. Wcześniejsze twierdzenie o zakresie było poprawne dla ówczesnego stanu wiedzy. Wersja końcowa nie zmienia faktu, że cztery widoczne pola miały średnią 3. Proponowany podpis: „Wersja przed uzupełnieniem: widoczne 4 z 5 pól, średnia dla widocznych 3; możliwa średnia całej planszy 2,4–3,6 zgodnie z regułą gry. Po uzupełnieniu: średnia wszystkich pięciu pól 3,2”. W razie pomyłki zachowaj oba obliczenia i ich znaczenie.

## Stacja 5 — dwie jednostki

W1 i W2 mają A logiczne=6, N=12, g=2. W1 ma powierzchnię graficzną 6 jednostek kwadratowych, W2 54, ponieważ każdy bok zwiększono trzy razy, a każde pole dziewięć razy. Zatem ilorazy względem papieru to 12/6=2 i 12/54=2/9 żetonu na jednostkę kwadratową rysunku. Pierwsze 2 oznacza inną jednostkę niż 2 żetony na pole logiczne, mimo równości liczb.

W3 zgodnie z poleceniem ma 54 pola logiczne, 54 żetony i g=1. Jego powierzchnia graficzna może nadal wynosić 54 jednostki kwadratowe, jeśli każde nowe pole graficzne ma powierzchnię jednej jednostki. To już zmiana samego modelu, a nie powiększenie wydruku. W2 i W3 mogą zajmować identyczną przestrzeń na papierze, lecz mają różne N, A logiczne i g. Wspólny wymiar graficzny nie jest dowodem wspólnej treści.

Poprawny podpis: „W2: 6 pól modelu, 12 żetonów, g=2 na pole modelu. Rysunek powiększono w osiach trzykrotnie. Powierzchnia rysunku 54 jednostki kwadratowe; średnia względem papieru 2/9”. Alternatywa dla czytnika: analogiczne zdanie bez wzrokowego odwołania do długości czy barwy. Jeśli dwa obrazy mają przedstawiać tę samą planszę, zachowujemy identyfikatory, rozmieszczenie i liczby żetonów według pól modelu. Zmienna jest tylko reprezentacja graficzna, zgodnie ze zdefiniowanym przekształceniem.

## 📋 Rubryka samooceny (informacyjna, nie oceniana)

- **2 pkt:** poprawny rachunek czterech wariantów ze stacji 1, oraz rozpoznanie braku ścisłej inwersji wewnątrz podanej tabeli.
- **2 pkt:** poprawne rozróżnienie dwóch średnich w stacji 2, z odniesieniem do obu sposobów wyboru.
- **2 pkt:** zachowanie globalnej sumy i średniej przy przegrupowaniu, z użyciem prawidłowych wag i bez zaokrągleń pośrednich.
- **2 pkt:** prawidłowy opis różnic lokalnych przy wspólnych sumach i własny czwarty przykład ze stacji 3.
- **2 pkt:** wszystkie siedem możliwości w stacji 4, prawidłowe rozróżnienie braku i zera oraz aktualizacja po uzupełnieniu.
- **2 pkt:** jasne oddzielenie dwóch mianowników oraz obliczenie W3 w stacji 5.

Dla każdego elementu możesz przyznać sobie jeden punkt za poprawne częściowe wykonanie albo zero, jeśli wymaga powrotu do wyjaśnienia. Suma 12 jest informacją o wykonaniu ćwiczeń, nie miarą zdolności, nie oceną akademicką i nie warunkiem przejścia dalej. Powróć do stacji, w której zabrakło określenia zakresu, nawet jeżeli wynik był rachunkowo prawidłowy.

### Dalsza refleksja

Do przygotowania kolejnej własnej planszy użyj innych liczb niż w przykładzie, ale zachowaj te same definicje. Najpierw stwórz dwie części o różnym A i sprawdź obie średnie. Następnie zapisz pełny i pogrupowany widok, ustal co ginie w uproszczeniu. Przedstaw swoje wyniki osobie, która nie widzi oryginalnego rysunku, używając wyłącznie nazw i liczb. Poproś ją, aby odtworzyła tabelę z opisu. Porównanie ma dotyczyć wyłącznie umownych kart. Pamiętaj, że udane rozwiązanie nie daje kompetencji do interpretacji rzeczywistych pomiarów.
