# 6.4. Klucz samodzielny – M/G/P/L

Do [pracowni formującej](6_4_praktyka_miejsce_granice.md). Zestaw nie podlega ocenie, nie zawiera danych o zdrowiu ani wskazówek postępowania przeciwzakaźnego. Klucz jest po to, aby rozpoznać błędy w logice opisu tabeli i mapy papierowej. Wszystkie liczby odnoszą się do fikcyjnych żetonów. W razie pomyłki wróć do definicji osi, granicy lub klasy, nie dopasowuj danych po fakcie. W każdym zadaniu akceptujemy równoważną tabelę tekstową zamiast rysunku oraz wyjaśnienie słowne zamiast uruchamiania animacji.

## 1. Dwie osie miejsca

| Pole | Żetony według miejsca na planszy | Opisy według przegródek |
|---|---|---|
| A | J1,J2 = 2 | J4,J5 = 2 |
| B | J3 = 1 | J1,J2,J3 = 3 |
| C | J4 = 1 | żadna = 0 |
| D | J5,J6 = 2 | J6 = 1 |
| Suma | 6 | 6 |

Pole B na pierwszej mapie przedstawia jeden żeton J3, na drugiej trzy papierowe opisy J1,J2,J3. Są to odrębne osie miejsca. Pole A ma po dwa w każdym zestawieniu, ale zestawy identyfikatorów są rozłączne. Nie oznacza to, że dwa żetony zostały zastąpione innymi. Jednostki dotyczą dwóch różnych przypisań tego samego identyfikatora. Na obu osiach równe pola mają J3 (B→B) i J6 (D→D). Pozostałe są przypisane odmiennie. Strzałki modelowe to A→B dla J1/J2, C→A dla J4, D→A dla J5 oraz pętle B→B i D→D. Nie stanowią tras podróży ani kierunku transmisji czegokolwiek. Pokazują relacje między polami dwóch tabel.

Dwa pytania do autora „w B są trzy”: „czy B oznacza pole położenia żetonu, czy przegródkę odbioru opisu?” oraz „jaka jednostka jest liczona i jaki jest zakres planszy?”. Kiedy odpowiedź precyzuje, że chodzi o opisy odebrane w B, raport można poprawić na „trzy opisy w przegródce B, dotyczące żetonów J1,J2,J3; na planszy B znajduje się jeden żeton J3”. Nie trzeba narysować strzałek w formie graficznej: podana lista par jest wystarczająca. Warto również zauważyć, że „zero w C” ma tu znaczenie wyłącznie w osi opisów, a nie braku żetonu w C.

## 2. Granice dwóch podziałów

Dane pierwotne: 2+5+1+4+2+6=20 żetonów. Wersja G1: U=2+4=6; V=5+2=7; W=1+6=7. Wersja G2: X=2+5+1=8, Y=4+2+6=12. Wersja G3: J=2+5+4+2=13, K=1+6=7. W każdym podziale suma wynosi 20, ponieważ kwadraty w obrębie danego podziału się nie powtarzają i pokrywają całą planszę. Zapis U i X nie oznacza tego samego obszaru. Część wspólna to A; tylko U obejmuje D, tylko X obejmuje B,C. Można narysować oba obrysy na jednej kratkowanej kartce, oznaczając granice tekstowo. K i W rzeczywiście obejmują C+F, więc porównanie ich liczb 7 i 7 jest zgodne pod względem zakresu przestrzennego przy pozostałych wspólnych warunkach. J stanowi sumę U i V, a zatem jeżeli znasz obie ich liczby w G1, możesz obliczyć 13. Żaden pojedynczy obszar G1 nie jest J. W G2 nie znamy samych liczb A, B i C, jeżeli otrzymaliśmy wyłącznie X=8. Nie można odzyskać każdej wartości przez podzielenie 8 na trzy i założenie równości, bo z danych źródłowych wiemy, że A=2, B=5 i C=1.

Wzorcowe sformułowanie: „Suma planszy pozostała 20; podziały G1–G3 różnią się grupowaniem. Bez wspólnej granicy nie interpretujemy różnic między liczbami grup jako ruchu żetonów. W i K są identycznym zakresem C+F”. Ten opis zachowuje przyczynę zmiany widoczną w modelu. Nie mówi o zmianach populacyjnych.

## 3. Legenda zamiast domysłów

| Kwadrat | Liczba | L1 | L2 |
|---|---:|---|---|
| A | 2 | I | II |
| B | 5 | III | III |
| C | 1 | I | I |
| D | 4 | II | III |
| E | 2 | I | II |
| F | 6 | III | III |

Klasa zmienia się dla A,D,E; nie zmienia się dla B,C,F. Nie przesunęliśmy żadnego żetonu. W drugim przykładzie liczba pięć oraz sześć są w L1 w tej samej klasie III, ale nie są tą samą liczbą. Dana klasa jest przedziałem zdefiniowanym przez legendę, a nie bezpośrednio odczytaną wartością liczbową. Przy nieznanej legendzie informacja o wybranym kolorze może nie pozwalać na interpretację klasy. Wzorcowy podpis: „L1: I od 0 do 2, II od 3 do 4, III od 5 do 6 papierowych żetonów; L2 przypisuje te same liczby do innych przedziałów. Zmiana oznaczenia w A,D,E nie jest zmianą liczby żetonów”. Osoba niekorzystająca z grafiki powinna otrzymać identyczną tabelę tekstową. Nie przedstawiaj tych klas jako zdrowotnych kategorii ryzyka ani nie dodawaj jednostek medycznych. To wyłącznie legenda stworzona na potrzeby zadania.

## 4. Poziom prezentacji i niedostępne dane

W Z1 znane G=0, I=3, J=5, suma znanych wartości to 8. H nie ma odczytanej wartości. Nie wolno opisać pełnej sumy Z1 jako 8 bez dopisku „suma dostępnych pól”. W Z2 U+V=4+8=12. Gdy Z2 opisuje te same żetony, te same granice, ten sam okres i definicję oraz nie ma innego braku w U, można obliczyć H=U–G=4–0=4. Pochodzenie tej wartości jest jednak arytmetyczne, nie bezpośrednie. Wzorcowy zapis:
| Pole | Źródło Z1 | Odrębny wniosek modelowy |
|---|---|---|
| G | 0 potwierdzone | 0 |
| H | brak | 4 wyprowadzone z zgodnego U=4 i G=0 |
| I | 3 | 3 |
| J | 5 | 5 |

Analogicznie V=I+J=8, zgodnie ze zbiorczym Z2. Przy różnicy okresu H nadal ma brak informacji w Z1. Nie zastępuj nieznanego zapisu starszej wersji liczbą uzyskaną z innego okresu. W praktyce rzeczywistych danych mogą także występować zasady ochrony prywatności, ograniczenia prezentacji lub zaokrąglenia, dlatego nie stosujemy takiego odejmowania do odtwarzania ukrytych informacji o ludziach. Istotna jest tutaj wyłącznie zależność arytmetyczna przy jawnych, fikcyjnych warunkach.

## 5. Metadane w podpisie

| Plakat | M | G | P | L |
|---|---|---|---|---|
| R | odbiór opisu | G1 | nieustalone w danych | nieustalona |
| S | miejsce żetonu | G2 | pola zagregowane | L2 |

Liczba 10 w podpisie R i S nie precyzuje jednostki ani dokładnego okresu. Należy ją opisać jako zapis podany na plakacie, a nie potwierdzoną pełną sumę określonej miary. Wzorcowe podpisy: „R: mapa miejsca odbioru opisów, granice G1; poziom i legenda nieustalone, zapis 10 bez określonej jednostki/okresu” oraz „S: mapa miejsca żetonów, pola zagregowane według G2, legenda L2; zapis 10 bez określonej jednostki/okresu”. Nie można bezpośrednio porównywać rozkładów, skoro M i G są różne, a P i L nie są w pełni zdefiniowane. W hipotetycznym zestawie porównywalnym należałoby znać wspólną oś, jednostkę, zakres i okres, wspólną granicę oraz wartości w małych polach pozwalające odtworzyć podział. To opis warunków rozumienia mapy, nie instrukcja zbierania danych. Żadna liczba żetonów nie jest informacją o chorobach.

## Rubryka samooceny 🌱

| Kompetencja | Gotowe | Wróć do |
|---|---|---|
| Oś miejsca | potrafisz przypisać J1–J6 osobno według obu kolumn | zadania 1 |
| Granice | określasz wspólną część i nie utożsamiasz U z X | zadania 2 |
| Legenda | odróżniasz zmianę klasy od liczby | zadania 3 |
| Braki | zachowujesz źródłowy znak braku i opisujesz warunki wyliczenia | zadania 4 |
| Raport | jawnie określasz brakujące metadane bez wniosków zdrowotnych | zadania 5 |

Nie przyznawaj sobie stopnia ani punktów. Powiedz własnymi słowami, dlaczego jeden z błędnych wniosków był kuszący, co go obala i jaką tabelę przygotujesz inaczej. Jeżeli nie rozumiesz pojęcia, wróć do wersji tekstowej albo zapisz pytanie do nauczyciela. Nie wymagamy pracy na prawdziwych mapach ani zbiorach. Pakiet pozostaje materiałem do recenzji, bez żywego importu Moodle i bez zastosowania klinicznego.
