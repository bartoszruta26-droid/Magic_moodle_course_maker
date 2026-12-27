# 58.1. Klucz: nachylenie, maksimum i pole

🔑 Samodzielna praktyka bez punktów i ocen. Wszystkie karty stanowią fikcyjne geometryczne łamane, nie wykresy rzeczywistych materiałów lub tkanek. Odpowiedź może być sformułowana inaczej pod warunkiem, że zachowuje definicje S/M/P, pełny zakres i rozdzielenie obserwacji od wniosków. Nie posługujemy się jednostkami fizycznymi ani nie wykonujemy żadnych manewrów.

## Stacja 1. Porządek zależy od cechy

| Model | S | M | P |
|---|---:|---:|---:|
| K | 6 | 6 | 6 |
| L | 3 | 6 | 12 |
| M | 4 | 4 | 12 |
| N | 4 | 8 | 12 |

K: pierwszy odcinek przy x od 0 do 1 zwiększa y o 6; jego pole wynosi 3. Drugi odcinek o szerokości 1 opada od 6 do 0, więc pole wynosi również 3. Całość 6. L: pierwszy odcinek ma szerokość 2 i wysokość 6, pole 6, drugi również 6, razem 12. Początkowe nachylenie 6/2=3. W M pierwsza część z (0,0) do (1,4) tworzy trójkąt o polu 2. Druga część od x=1 do x=3 ma stałą wysokość 4 i szerokość 2; to prostokąt o polu 8. Odcinek od x=3 do 4 opada od 4 do zera, pole 2. Razem 12. N: odcinek o szerokości 2 i wysokości 8 daje 8, a opadający o szerokości 1 daje 4; razem 12. Początkowe nachylenie wynosi 8/2=4.

Rankingi malejące: S: K > M=N > L; M: N > K=L > M; P: L=M=N > K. Użycie litery M jako nazwy karty oraz jako symbolu maksimum może prowadzić do niepotrzebnego nieporozumienia. W tekstowym rankingu warto więc napisać „według maksimum: karta N, następnie karty K i L, następnie karta M”. Porządek pól ujawnia remis trzech rozmaitych kształtów. W modelu L całe pole tworzą dwa trójkąty o takiej samej wysokości i jednakowej szerokości podstawy. Karta M zawiera odcinek poziomy, N ma najwyższy punkt i nierówne szerokości obu trójkątów. To trzy różne historie przy identycznym P=12.

Przykład komentarza K i L: „K ma dwukrotnie większe nachylenie od L, a L ma dwukrotnie większe pole od K. Maksima są równe”. Nie wystarcza to do ogólnej przewagi którejkolwiek karty. Pojęcie „najmocniejszy” można by zachować jedynie po jawnej definicji, co w katalogu miałoby oznaczać. Gdy porównywana własność nie jest ustalona, bezpieczniejszy język to trzy osobne konkretne różnice. To ćwiczenie świadomego nazewnictwa, nie wskazanie materiału do realnego użycia.

## Stacja 2. Wspólny początek i koniec, inna całość

A1, odcinkami: 2,5 + 6 + 5,5 + 3 = 17. Środkowa część od x=1 do 2 ma rzędne 5 i 7, co daje średnią wysokość 6; od x=2 do 3 rzędne 7 i 4 dają 5,5; ostatni odcinek 4 i 2 daje 3. S=5, M=7, y(4)=2. 

A2: 2,5 + 5 + 5 + 3,5 = 16. Dwa środkowe odcinki są poziome na wysokości 5. Ostatni odcinek od 5 do 2 ma średnią wysokość 3,5 i szerokość 1. S=5, M=5, y(4)=2. Wspólne pierwsze nachylenie oraz wspólny punkt końcowy nie przesądzają o maksymalnej wartości ani o polu. Różnice da się wskazać również bez rachunku całego pola, bo łamane różnią się w środkowej części: A1 ma wyższy punkt przy x=2, A2 wyższy przy x=3. Porównanie całych przebiegów nie jest jedynie porównaniem pojedynczego maksymalnego punktu.

Pełny opis: „A1 i A2 zaczynają się tym samym odcinkiem, kończą w tym samym punkcie, lecz mają różne M (7 i 5) oraz P (17 i 16)”. Opis z niepełnej notatki: „Obie karty mają te same podane skrajne punkty, (0,0) i (4,2). Brak informacji o nachyleniu początkowym, maksimum i całkowitym polu, ponieważ nie ma pośrednich węzłów ani definicji przebiegu”. Nie wolno obliczyć pola trójkąta 4·2/2=4 jako całkowitego pola bez jawnej reguły, że całość jest prostą od (0,0) do (4,2). Taki trójkąt byłby kolejną hipotezą zgodną z dwoma skrajnymi punktami, a nie odtworzeniem faktycznie zapisanych łamanych. Informacja o pośrednich węzłach oraz zdefiniowaniu segmentów pozwala odróżnić hipotezę i opis. 

## Stacja 3. Co można porównać, kiedy urwano opis?

| Model | S | maksimum 0–2 | P do x=2 | pełne M | pełne P |
|---|---:|---:|---:|---:|---:|
| R | 4 | 6 | 7 | 6 | 11 |
| Q | 4 | 6 | 7 | nieznane, co najmniej 6 | nieznane, co najmniej 7 |
| W | 3 | 5 | 5,5 | 5 | 9 |

R: pierwszy odcinek daje 2, drugi (4+6)/2=5, trzeci (6+2)/2=4; razem 11. Q ma identyczny zakres 0–2, więc na tym fragmencie pole również 7. Dalsza część jest nieznana. Jeśli przyjęta jest podstawowa reguła zadania o nieujemnych y, całe pole nie może być mniejsze niż udokumentowane 7; może być jednak większe. Pełne maksimum może równać się 6 lub być większe, zależnie od dalszej części modelu. Nie wybieramy ani konkretnej wartości dodatkowego pola, ani górnej granicy. W: pierwszy odcinek daje 1,5, drugi (3+5)/2=4, trzeci (5+2)/2=3,5; razem 9. Porównanie wspólnego fragmentu 0–2: R=Q=7 > W=5,5. Porównanie dwóch potwierdzonych pełnych zapisów do x=3: R=11 > W=9. 

Zatem nie ma uzasadnienia, by Q nazwać najniższym pełnym P. Opis Q do x=2 nie kończy się potwierdzonym końcem modelu. Jest urwanym zapisem. Nie wolno wpisać zera jako pełnego pola, ponieważ dodatni fragment ma pole 7. Nie ma także podstaw, by wpisać 7 jako dokładne pełne pole; to udokumentowane pole częściowe, a dalsza długość i wartości są nieznane. Jasny opis może zachować kolumnę P0–2 oraz osobną kolumnę P pełne, z wyraźnym oznaczeniem braku. Sytuacja, gdy wszystkie modele mają wspólny początkowy fragment, nie usuwa niepewności co do reszty. W tym celu nie musimy wymyślać danych ani symulować żadnych badań.

## Stacja 4. Powroty jako ścieżki geometryczne

W V oraz Z pierwszy odcinek ma S=6/2=3 oraz pole 2·6/2=6. W modelu V powrót przebiega po tej samej prostej od (2,6) do (0,0). Jego pole geometryczne wynosi 6. W modelu Z powrót od (2,6) do (1,0) ma szerokość tylko 1, pole 1·6/2=3. W obu przypadkach liczymy dodatnie pola figur od lewej do prawej niezależnie od kierunku przemieszczania się po łamanej. Nie uznajemy ich za wyniki rzeczywistej pracy czy energii. W szczególności nie obliczamy tu strat energii w materiale, mimo że analogia z osobnymi ścieżkami może mieć znaczenie dydaktyczne dla pojęć teoretycznych.

Początek obu plansz jest identyczny, lecz historia powrotów różni się. Punkt końcowy V to (0,0), Z to (1,0). Różnica polega na tym, że x po drugim odcinku Z nie wraca do początkowej wartości x=0, podczas gdy V tak. To informacja o zdefiniowanych współrzędnych końcowych w fikcyjnym modelu, nie rozpoznanie uszkodzenia ani test sprawności. Gdyby osobna ścieżka powrotna nie była opisana, wiadomo byłoby tylko, że modele mają identyczny pierwszy odcinek. Nie wynikałoby, w którym miejscu cała historia się kończy ani jaki ma charakter. Pierwsze nachylenie jest odrębną własnością, która nie opisuje automatycznie całego późniejszego przebiegu. Uczeń może zapisać osobno początek, zakończenie pierwszej drogi i zakończenie powrotu. Taka tabela zwiększa jasność, nie dodając informacji, których nie zawiera tekst.

## Stacja 5. Uczciwa recenzja

- „K ma największe S w stacji pierwszej, lecz nie największe M ani P”. Nie używamy etykiety najwytrzymalszy bez określenia właściwej kategorii.
- „Q ma P=7 w zakresie x od 0 do 2, pełne pole nieznane”. Nie można go porządkować względem wszystkich pełnych zapisów.
- „V i Z zaczynają się identycznie, ale mają inne punkty zakończenia powrotu i inne pola geometryczne drugiego odcinka”. Obserwacja wspólnego fragmentu nie gwarantuje identycznej historii.
- „N ma największe M w stacji pierwszej, lecz P=12 jest równe polom L i M”. Nie przypisujemy temu energii mechanicznej, gdy osie nie mają odpowiednich jednostek ani interpretacji fizycznej. 

Można sporządzić metrykę R: S4, M6, P11, pełny zakres 0–3, powrót nieopisany; dla Q: S4, maksimum udokumentowanego zakresu 6, P0–2=7, pełny zakres nieznany, powrót nieopisany. Nieopisany powrót nie oznacza potwierdzonego braku powrotu. Czytelny diagram powinien kończyć potwierdzony fragment Q oznaczeniem „?” lub przerwą przy dalszej nieznanej części, zamiast sztucznie domykać krzywą. Nigdy nie zastępuj rzeczywistego braku danymi wygenerowanymi dla wygody. Cel to rozpoznanie, która cecha geometryczna opisuje określony zapis.

## Rubryka samooceny

| Pojęcie | Jeszcze ćwiczę | Potrafię samodzielnie |
|---|---|---|
| S | używam maksymalnego y jako nachylenia | liczę lokalny pierwszy odcinek |
| M | przyjmuję ostatnią wartość | szukam maksimum pełnego opisu |
| P | mnożę maksimum przez dowolną szerokość | sumuję pola trapezów z podanej łamanej |
| G | mylę widoczny i pełny zakres | zachowuję nieznany przebieg |
| Powrót | zakładam wynik z pierwszej drogi | rozdzielam ścieżki i ich punkty |

Nie sumuj punktów ani nie nadajesz sobie oceny. W razie trudności wróć do odpowiedniego ćwiczenia. Materiał nie jest przykładem faktycznej oceny mechanicznej ani klinicznej, pozostaje wyłącznie modelem papierowym.
