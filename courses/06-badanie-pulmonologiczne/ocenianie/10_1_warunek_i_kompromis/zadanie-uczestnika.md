# 10.1 — Zadanie oceniane: cel, ograniczenie i kompromis w projekcie edukacyjnym

> 🎓 Materiał pisemny do recenzji prowadzącego, związany z celami, indywidualizacją i współpracą zespołową wymienionymi w temacie 10.1. Oceniane są wyłącznie fikcyjne warianty papierowych wystaw edukacyjnych. Nie planujemy rehabilitacji, kwalifikacji pacjentów, przydziału terapii, zasobów medycznych, badań, dawek ani obciążeń. Umowne punkty od 0 do 10 odnoszą się do cech makiet kart pracy, nie do zdrowia albo sprawności człowieka. Nie są progami klinicznymi, pomiarami ani rzeczywistym rankingiem osób.

## 🎯 Efekt kształcenia

Uczestnik rozróżnia nieprzekraczalny warunek projektu od kryteriów, między którymi dopuszcza się kompromis. Potrafi wyznaczyć zbiór niezdominowanych wariantów, obliczyć wynik z dwóch lub trzech jawnie ustalonych wag, przeanalizować wrażliwość rankingu na zmianę wag, uczciwie opisać brak oceny i rozpoznać podwójne uwzględnienie tej samej cechy. Umie przedstawić warunkową rekomendację bez podszywania się pod zgodną decyzję wszystkich członków fikcyjnego zespołu. Jest to papierowa praktyka struktury decyzji wielokryterialnej, nie algorytm decyzji medycznej.

## 📋 Instrukcja

Rozwiąż pięć stacji. Każda zawiera cztery polecenia. Za każde do zdobycia są dwa punkty, razem czterdzieści. Zapisuj obok obliczeń nazwy kryteriów, sposób interpretacji, źródło przyjętych założeń oraz granice wniosku. Osobny bank 12 pytań GIFT służy prowadzącemu, a H5P jest pomocą formującą, nie systemem oceniania. Nie przypisujemy progu zaliczenia zawodowego ani klinicznego. Do pracy wystarczą kartka i prosty rachunek; nie trzeba korzystać z urządzenia lub układać programu aktywności.

## 🧩 Teoria: trzy poziomy wyboru

W fikcyjnej wystawie kartonowych modeli zespół ocenia dostępne **projekty**, nie ludzi. Poziom pierwszy to warunek dopuszczalności F. W tej praktyce F oznacza, czy istnieje pełny samodzielny odpowiednik tekstowy karty w wersji do wydruku. Tak lub nie. Projekt bez takiego odpowiednika nie zostaje dopuszczony do dalszego porównania w tej konkretnej umownej rundzie. Nie próbujemy obliczyć, że jego wysoka atrakcyjność „wynagradza” brak określonej formy dostępu. Warunek został ustalony dla fikcyjnej wystawy. Nie jest uniwersalną definicją dostępności ani deklaracją zgodności prawnej.

Poziom drugi to tabela kryteriów dla dopuszczonych projektów. Ustalamy czytelność objaśnień C oraz różnorodność ćwiczeń papierowych E. Obie mają umowną skalę 0–10, przy czym wyższa liczba oznacza lepszą ocenę projektu według tego kryterium. Zakładamy na potrzeby rachunku, że kryteria są odrębne i użyto porównywalnych skal preferencji. Dominacja Pareto: projekt A dominuje B, jeżeli jest co najmniej tak dobry we wszystkich rozpatrywanych kryteriach i lepszy w co najmniej jednym. Gdy A jest lepszy w C, a B w E, żaden nie dominuje drugiego. Jeżeli oba mają identyczne wartości, nie ma ścisłej przewagi. Zbiór niezdominowanych oznacza warianty, dla których nie znaleziono dominującego konkurenta w rozpatrywanym zbiorze. Nie jest z góry jednym najlepszym wariantem.

Poziom trzeci to umowny wynik ważony W=wC·C+wE·E. Wagi są nieujemne i sumują się do jednego; dla trzeciego kryterium dochodzi odrębny składnik. Wagi nie są prawdopodobieństwami, nie są pomiarami wartości ludzi ani powszechnie obowiązującymi preferencjami. Są jawnie podanym wyborem dydaktycznym. Przyznanie C wagi 0,7 oznacza w tym modelu, że różnica jednego umownego punktu C ma wkład 0,7 do W, przy danej definicji obu skal. Rzeczywista analiza wielokryterialna wymaga dodatkowego sprawdzenia znaczenia skal, zależności kryteriów, sposobu pozyskania preferencji i niepewności. Nie nazywamy tego uproszczonego rachunku pełnym projektem decyzyjnym.

Jeżeli waga jednego kryterium rośnie, wynik może zmienić kolejność, choć nie zmieniły się oceny wariantów. Taka zmiana odzwierciedla zmianę założeń, a nie automatyczną poprawę projektu. Kryterium, którego tylko inną nazwę wpisano do tabeli, nie staje się dodatkową niezależną wartością.

| Poziom | Co zapisujemy? | Co pozwala ustalić? |
|---|---|---|
| F | spełnia/nie spełnia/nieustalone | dopuszczalność w modelu |
| C,E | oceny poszczególnych właściwości | porównanie cech i dominacja |
| wC,wE | jawne wagi | wynik warunkowy tablicy |
| Niepewność | zakres dopuszczalnych wartości | scenariusze możliwych wyników |
| decyzja zespołu | odpowiedzialność i akceptacja | czego sama liczba nie rozstrzyga |

## 🗺️ Infografika

![A ma C=8,E=4; B ma C=4,E=9; C ma C=6,E=6; D posiada wyższe wartości, lecz nie spełnia F. Najpierw warunek, dalej kryteria i wagi.](../../materialy/10_1_warunek_i_kompromis.svg)

```mermaid
flowchart TD
 A["📄 Projekty A–D"] --> B["Sprawdź F"]
 B -->|nie spełnia| C["Poza tą rundą"]
 B -->|spełnia| D["Porównaj C i E"]
 D --> E["Zbiór niezdominowanych"]
 E --> F["Wynik przy jawnych wagach"]
 F --> G["📝 Sprawdź zmianę wag i opisz kompromis"]
```

Alternatywa: najpierw sprawdź warunek F. Projekty spełniające F porównaj według C i E. Rozpoznaj dominujących oraz niezdominowanych. Dopiero następnie oblicz wynik przy jawnych wagach i zobacz, jak zmienia się zależnie od przyjętych preferencji.

## ✍️ Przykład rozwiązany (poza punktacją)

| Projekt | F | C | E | W przy 0,5:0,5 | W przy 0,8:0,2 |
|---|---|---:|---:|---:|---:|
| A | tak | 8 | 4 | 6 | 7,2 |
| B | tak | 4 | 9 | 6,5 | 5 |
| C | tak | 6 | 6 | 6 | 6 |
| D | nie | 9 | 10 | nie porównujemy | nie porównujemy |

1. D zostaje poza rundą zgodnie z jej jawnie ustalonym warunkiem. Nie oznacza to, że jego projekt w ogóle nie ma wartości lub że jego autor nie może poprawić karty.
2. A jest lepszy od B w C, B od A w E. C znajduje się między nimi i także nie jest przez nie dominowany. Wszystkie trzy są niezdominowane.
3. Przy równych wagach B ma wynik 6,5, A i C po 6. Przy nacisku na C wynik A wynosi 0,8·8+0,2·4=7,2; B ma 5, C ma 6.
4. Zdanie do protokołu: „Ranking warunkowy przy równych wagach daje B, przy preferencji czytelności daje A. Trzeba jawnie uzgodnić wagę, zanim przedstawimy ostateczny wybór fikcyjnego projektu. D wymaga uzupełnienia warunku F”. Nie ma dowodu, że jedna z ocen wpływa na stan zdrowia ludzi.

## 🛠️ Stacja 1. Warunek przed punktami

Zespół porównuje cztery projekty P, Q, R, S. Wszystkie oceny dotyczą opisów kart, nie uczestników.

| Projekt | F | C | E |
|---|---|---:|---:|
| P | tak | 9 | 3 |
| Q | tak | 6 | 7 |
| R | tak | 5 | 5 |
| S | nie | 8 | 8 |

1. Wskaż dopuszczone projekty. Oblicz w celach porównawczych arytmetyczny wynik S przy równych wagach, ale wyraźnie oznacz, dlaczego nie uczestniczy on w rankingu dopuszczonych.
2. Wyznacz zależności dominacji wśród P,Q,R. Podaj zbiór niezdominowanych i argument dla każdej rozpatrzonej pary.
3. Oblicz wyniki P,Q,R dla wag (0,5; 0,5) oraz (0,8; 0,2). Wskaż najwyższy wynik każdego wariantu i ewentualne zmiany kolejności.
4. Przygotuj krótką notatkę dla fikcyjnego zespołu: co jest warunkiem, co kompromisem, a czego nie rozstrzygamy bez uzgodnienia preferencji.

## 🧮 Stacja 2. Granica zmiany preferencji

Wszystkie projekty A,B,C,D spełniają F. Mają wartości A=(9,3), B=(3,9), C=(6,6), D=(5,5). Niech t oznacza wagę C (czytelności), 1−t wagę E. Litera C w symbolu projektu oznacza jego identyfikator; w nazwie kryterium oznacza czytelność.

1. Wyznacz zbiór niezdominowanych. Wskaż projekt, który dominuje D.
2. Zapisz wzory W dla A,B,C,D jako funkcje t. Oblicz wartości przy t=0,25 oraz t=0,75.
3. Znajdź t, dla którego W(A)=W(B). Sprawdź wartości C i D w tym punkcie. Następnie ustal, jak zmienia się najwyższy wynik dla t mniejszego i większego od tego punktu.
4. Wyjaśnij różnicę między brakiem dominacji a remisem wyniku ważonego. Czy wyniki przy wybranej jednej wadze dowodzą, że projekt jest najkorzystniejszy przy każdej dopuszczalnej wadze?

## 🔍 Stacja 3. Brak jednej oceny

Dodajemy kryterium N: łatwość przygotowania papierowych napisów. Obowiązują wagi C=0,5, E=0,25, N=0,25. Wszystkie projekty spełniają F. Projekt A ma oceny (7,6,8), projekt B (8,5,?), projekt C (6,7,9). Wartość N dla B jest nieustalona, może przyjąć dowolną liczbę całkowitą od 0 do 10 w modelu.

1. Policz dokładny wynik A i C oraz jego rozpiętość dla B. Podaj minimalną i maksymalną wartość B, nie traktując braku jako zera.
2. Znajdź najmniejszą całkowitą wartość N dla B, przy której dorównuje A lub go przewyższa. Uzasadnij nierówność.
3. Czy można bez dodatkowej informacji uznać B za najlepszy projekt? Wykaż na dwóch możliwych wartościach N konsekwencje przeciwne.
4. Przygotuj wpis do protokołu: czego brakuje, jaką część rankingu możemy policzyć, co trzeba ustalić w źródłowym opisie. Nie wpisuj średniej od innych projektów jako faktu.

## 🔄 Stacja 4. Podwójne liczenie cechy i zmiana wyniku

Dwa warianty mają O=(8,4) i T=(5,8), oba spełniają F. Początkowe wagi dla C,E wynoszą 0,5 oraz 0,5. Następnie do tabeli ktoś dopisał C2, które jest dokładnym powtórzeniem C, tylko nazwanym „jasność zdań”. Nadał wszystkim trzem kolumnom równe wagi. Nie zmieniono cech projektów.

1. Oblicz W(O) i W(T) w pierwszej wersji. Podaj najwyższy wynik.
2. Oblicz wyniki w drugiej wersji z trzema jednakowymi wagami. Pokaż, który projekt ma teraz najwyższy wynik.
3. Przelicz drugą wersję na łączną wagę C oraz wagę E. Wyjaśnij, dlaczego pojawienie się nowej nazwy nie zwiększa liczby niezależnych informacji.
4. Zaproponuj korektę: usuń powtórzoną kolumnę albo podziel wcześniejszą wagę C pomiędzy obie kolumny. Sprawdź liczbowo, czy przywrócono wynik pierwszej wersji. Zapisz, które działania wymagają uzgodnienia w fikcyjnym zespole.

## 🧾 Stacja 5. Własny kontrprzykład

Zaprojektuj cztery fikcyjne wersje kart wystawy. Każda ma wartości całkowite C,E od 0 do 10. Trzy mają spełniać F, jedna nie. Wśród dopuszczonych powinien występować projekt zdominowany i przynajmniej dwa niezdominowane. Nie opisuj rzeczywistych osób.

1. Zapisz tabelę F,C,E i udowodnij wskazane zależności dominacji. Projekt niedopuszczony może mieć nawet najwyższe oceny, pod warunkiem jawnego oznaczenia.
2. Wybierz dwie różne pary wag sumujących się do 1. Oblicz rankingi dopuszczonych tak, aby w każdym wariancie najwyższy wynik miał inny projekt. Jeśli w Twoim przykładzie nie jest to możliwe, zmodyfikuj oceny.
3. Zdejmij jedną ocenę z jednego niezdominowanego projektu i przedstaw jej wpływ na niepewność wyniku przy pierwszej parze wag. Pokaż zakres możliwych wartości, nie zastępując braku pojedynczą liczbą.
4. Napisz końcowe warunkowe uzasadnienie wyboru projektu, które odróżni dane, reguły dopuszczenia, przyjęte preferencje i rzeczywistą zgodę zespołu. Nie nazywaj matematycznego rankingu rozstrzygnięciem klinicznym.

## 🎮 Pomoc formująca i źródła

[H5P: warunek i kompromis](../../h5p/10_1_warunek_i_kompromis.h5p) zawiera mapę czterech projektów, cztery fazy odkrywania, autorski GIF oraz trzy pytania z feedbackiem. Wersja tekstowa znajduje się w przykładzie. Pakiet sprawdzono statycznie, nie zaimportowano go ani nie testowano renderu w Moodle.

- [GOV.UK, Multi-criteria analysis: a manual](https://www.gov.uk/government/publications/multi-criteria-analysis-manual-for-making-government-policy) — EN, 2009, ogólna teoria wag i dominacji. Nie stosujemy go jako normy prawnej ani aktualnej reguły polityki publicznej.
- [Government Analysis Function, Introductory Guide to MCDA](https://analysisfunction.civilservice.gov.uk/policy-store/an-introductory-guide-to-mcda/) — EN, około 2024, kontekst wyrażania preferencji i wrażliwości.
- [Robert Townsend, MIT OCW — Pareto Optimality](https://www.ocw.mit.edu/courses/14-04-intermediate-microeconomic-theory-fall-2020/resources/ocw_1404_lecture07_2020sep22/) — EN, 2020, wykład; źródło pojęcia dominacji, nie zastosowań klinicznych.
- [IEE/CSE 598 — Multicriteria Decision Making and Pareto Optimality](https://www.youtube.com/watch?v=M--Nabxmp18) — EN, 05.02.2020, wykład o zbiorach rozwiązań; licencja konkretnego nagrania niepotwierdzona.
- [Maciej Komosiński — optymalizacja wielokryterialna i dominacja](https://www.youtube.com/watch?v=0IJIONU7nGM) — PL, 11.05.2018, wykład, licencja niepotwierdzona.
- [MoodleDocs: GIFT format](https://docs.moodle.org/503/en/GIFT) — dokumentacja osobnego banku pytań.

Metadane sprawdzono 27.12.2026, nagrań nie odtwarzano. Publiczny link nie oznacza prawa kopiowania. Nie kopiowano treści ani multimediów. Oryginalny schemat i zadania są autorstwa niniejszego opracowania; liczb nie zaczerpnięto z badań. Dalszych języków nie dodawano kosztem trafności.
